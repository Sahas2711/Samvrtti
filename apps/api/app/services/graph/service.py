from __future__ import annotations

from app.schemas.domain import DependencyLink, ImpactReport, ImpactTarget, Obligation
from app.services.fixture_loader import load_fixture


def build_dependency_view(obligations: list[Obligation]) -> tuple[list[DependencyLink], list[ImpactReport]]:
    policies = load_fixture("policies", "fraud_policy_state.json")
    org = load_fixture("org", "org_chart.json")

    links: list[DependencyLink] = []
    reports: list[ImpactReport] = []

    owner_lookup = {dept["name"]: dept["owner"] for dept in org["departments"]}

    for obligation in obligations:
        targets: list[ImpactTarget] = []
        if obligation.id in {"obl_policy_update", "obl_amendment"}:
            targets.append(
                ImpactTarget(
                    type="policy",
                    id=policies["policies"][0]["id"],
                    name=policies["policies"][0]["name"],
                    owner=owner_lookup["Risk Management"],
                    action_hint="Update the threshold from INR 5 crore to INR 1 crore."
                )
            )
            links.append(
                DependencyLink(
                    source_id=obligation.id,
                    target_id=policies["policies"][0]["id"],
                    relation="REQUIRES_POLICY_UPDATE",
                    rationale="The circular directly changes the fraud reporting threshold encoded in the policy.",
                )
            )
        if obligation.id in {"obl_alignment", "obl_amendment"}:
            for system in policies["systems"]:
                targets.append(
                    ImpactTarget(
                        type="system",
                        id=system["id"],
                        name=system["name"],
                        owner=system["owner_department"],
                        action_hint="Align threshold and routing logic to RBI 4-hour reporting workflow."
                    )
                )
                links.append(
                    DependencyLink(
                        source_id=obligation.id,
                        target_id=system["id"],
                        relation="REQUIRES_SYSTEM_CHANGE",
                        rationale="Operational systems must reflect the new reporting threshold and workflow.",
                    )
                )
        if obligation.id == "obl_training":
            targets.append(
                ImpactTarget(
                    type="department",
                    id="dept_retail",
                    name="Retail Banking Operations",
                    owner=owner_lookup["Retail Banking Operations"],
                    action_hint="Roll out targeted branch training on the new threshold and escalation sequence.",
                )
            )
            links.append(
                DependencyLink(
                    source_id=obligation.id,
                    target_id="dept_retail",
                    relation="IMPACTS",
                    rationale="The obligation explicitly requires regional and branch staff training.",
                )
            )
        if obligation.id == "obl_amendment":
            links.append(
                DependencyLink(
                    source_id=obligation.id,
                    target_id="doc_rbi_2024_25_fmrd_12",
                    relation="AMENDS",
                    rationale="The paragraph states the earlier circular stands amended with immediate effect.",
                )
            )
        if not targets and obligation.id in {"obl_report_threshold", "obl_evidence_retention", "obl_controls"}:
            targets.append(
                ImpactTarget(
                    type="department",
                    id="dept_compliance",
                    name="Compliance",
                    owner=owner_lookup["Compliance"],
                    action_hint="Track execution, evidence retention, and escalations for this obligation.",
                )
            )
            links.append(
                DependencyLink(
                    source_id=obligation.id,
                    target_id="dept_compliance",
                    relation="IMPACTS",
                    rationale="The compliance function remains accountable for execution and evidence tracking.",
                )
            )

        reports.append(
            ImpactReport(
                obligation_id=obligation.id,
                summary=f"{obligation.title} affects {', '.join(target.name for target in targets)}.",
                targets=targets,
            )
        )

    return links, reports

