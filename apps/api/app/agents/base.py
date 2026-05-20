from __future__ import annotations

from uuid import uuid4

from app.schemas.domain import AgentRun


def agent_run(agent: str, correlation_id: str, status: str, message: str, metadata: dict | None = None) -> AgentRun:
    return AgentRun(
        id=f"run_{uuid4().hex[:10]}",
        agent=agent,
        correlation_id=correlation_id,
        status=status,
        message=message,
        metadata=metadata or {},
    )

