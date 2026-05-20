from __future__ import annotations

from app.schemas.domain import EventEnvelope


class InMemoryEventBus:
    def __init__(self) -> None:
        self.events: list[EventEnvelope] = []

    def publish(self, event: EventEnvelope) -> None:
        self.events.append(event)

    def list_events(self) -> list[EventEnvelope]:
        return list(self.events)

    def clear(self) -> None:
        self.events.clear()

