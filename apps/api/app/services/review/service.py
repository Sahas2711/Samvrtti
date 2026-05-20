from __future__ import annotations

from app.schemas.api import ReviewQueueItem
from app.schemas.domain import Obligation


def build_review_queue(obligations: list[Obligation]) -> list[ReviewQueueItem]:
    items: list[ReviewQueueItem] = []
    for obligation in obligations:
        if obligation.status == "review_required":
            items.append(
                ReviewQueueItem(
                    obligation=obligation,
                    recommendation="Clarify whether the control should primarily be technical, process-based, or both before auto-assigning implementation tasks.",
                )
            )
    return items

