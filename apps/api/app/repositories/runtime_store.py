from __future__ import annotations

from app.schemas.api import DemoFlowResponse, ReviewDecisionRequest, ReviewQueueItem


class RuntimeStore:
    def __init__(self) -> None:
        self.last_run: DemoFlowResponse | None = None
        self.review_queue: list[ReviewQueueItem] = []
        self.review_history: list[dict] = []

    def save_run(self, run: DemoFlowResponse, review_queue: list[ReviewQueueItem]) -> None:
        self.last_run = run
        self.review_queue = review_queue

    def apply_review(self, obligation_id: str, decision: ReviewDecisionRequest) -> dict:
        record = {"obligation_id": obligation_id, **decision.model_dump()}
        self.review_history.append(record)
        self.review_queue = [item for item in self.review_queue if item.obligation.id != obligation_id]
        return record

