from __future__ import annotations

from uuid import uuid4

from app.schemas.domain import ActionItem, ImpactReport


def build_action_items(reports: list[ImpactReport]) -> list[ActionItem]:
    items: list[ActionItem] = []
    for report in reports:
        for target in report.targets[:2]:
            items.append(
                ActionItem(
                    id=f"task_{uuid4().hex[:10]}",
                    obligation_id=report.obligation_id,
                    title=f"{target.name}: {target.action_hint or 'Complete required remediation'}",
                    assignee=target.owner or "Unassigned",
                    department=target.name if target.type == "department" else (target.owner or "Unassigned"),
                    deadline="2026-05-27" if "policy" in target.type else "2026-05-30",
                    draft_artifact=f"Draft prepared for {target.name}: {target.action_hint or 'See compliance runbook.'}",
                )
            )
    return items[:6]

