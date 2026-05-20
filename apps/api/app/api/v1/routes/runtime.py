from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException

from app.orchestration.bus import InMemoryEventBus
from app.orchestration.graph_workflow import DemoWorkflow
from app.repositories.runtime_store import RuntimeStore
from app.schemas.api import ReviewDecisionRequest


router = APIRouter(tags=["runtime"])
_runtime_store = RuntimeStore()
_event_bus = InMemoryEventBus()
_workflow = DemoWorkflow(_event_bus)


def get_runtime_store() -> RuntimeStore:
    return _runtime_store


def get_event_bus() -> InMemoryEventBus:
    return _event_bus


def get_workflow() -> DemoWorkflow:
    return _workflow


@router.get("/state")
def get_runtime_state(runtime: RuntimeStore = Depends(get_runtime_store), bus: InMemoryEventBus = Depends(get_event_bus)) -> dict:
    return {
        "last_run": runtime.last_run.model_dump() if runtime.last_run else None,
        "review_queue": [item.model_dump() for item in runtime.review_queue],
        "review_history": runtime.review_history,
        "events": [event.model_dump(mode="json") for event in bus.list_events()],
    }


@router.post("/review/{obligation_id}")
def resolve_review(
    obligation_id: str,
    decision: ReviewDecisionRequest,
    runtime: RuntimeStore = Depends(get_runtime_store),
) -> dict:
    if not any(item.obligation.id == obligation_id for item in runtime.review_queue):
        raise HTTPException(status_code=404, detail="Review item not found")
    return runtime.apply_review(obligation_id, decision)

