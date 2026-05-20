from __future__ import annotations

from app.schemas.domain import ComplianceCheck, Obligation
from app.services.fixture_loader import load_fixture


def run_validation(obligations: list[Obligation]) -> list[ComplianceCheck]:
    policy_state = load_fixture("policies", "fraud_policy_state.json")
    evidence_state = load_fixture("evidence", "fraud_reporting_evidence.json")
    checks: list[ComplianceCheck] = []

    threshold_policy = policy_state["policies"][0]
    swift_system = policy_state["systems"][0]
    evidence_ids = [item["id"] for item in evidence_state["evidence"]]

    for obligation in obligations:
        if obligation.id == "obl_amendment":
            mismatch = threshold_policy["current_threshold_inr_crore"] != 1 or swift_system["current_threshold_inr_crore"] != 1
            checks.append(
                ComplianceCheck(
                    id="check_threshold_alignment",
                    obligation_id=obligation.id,
                    status="non_compliant" if mismatch else "compliant",
                    severity="high",
                    summary="Fraud Monitoring Policy v3 and SWIFT Operations still reference the old INR 5 crore threshold.",
                    evidence_ids=evidence_ids[:2],
                    remediation=[
                        "Expedite Fraud Monitoring Policy update.",
                        "Apply temporary manual override for SWIFT alerts.",
                        "Approve remediation and log evidence in audit trail.",
                    ],
                )
            )
        elif obligation.id == "obl_training":
            checks.append(
                ComplianceCheck(
                    id="check_training_preparedness",
                    obligation_id=obligation.id,
                    status="unknown",
                    severity="medium",
                    summary="Training outline exists but final attendance records are not yet available.",
                    evidence_ids=["ev_training_outline_001"],
                    remediation=["Schedule regional sessions and upload attendance records."],
                )
            )
    return checks

