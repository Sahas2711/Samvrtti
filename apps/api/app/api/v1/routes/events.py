from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.v1.routes.runtime import get_event_bus
from app.orchestration.bus import InMemoryEventBus


router = APIRouter(prefix="/events", tags=["events"])


@router.get("/")
def list_events(bus: InMemoryEventBus = Depends(get_event_bus)) -> dict:
    return {"items": [event.model_dump(mode="json") for event in bus.list_events()]}

