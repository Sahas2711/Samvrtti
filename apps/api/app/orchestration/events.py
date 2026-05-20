from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from app.schemas.domain import EventEnvelope


def build_event(event_type: str, correlation_id: str, producer: str, entity_id: str, payload: dict) -> EventEnvelope:
    return EventEnvelope(
        event_id=f"evt_{uuid4().hex[:12]}",
        event_type=event_type,
        correlation_id=correlation_id,
        producer=producer,
        entity_id=entity_id,
        payload=payload,
        timestamp=datetime.now(timezone.utc),
    )

