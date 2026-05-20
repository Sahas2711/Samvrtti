from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.domain import ActionItem, AgentRun, AuditPackage, ComplianceCheck, DependencyLink, ImpactReport, Obligation


class WorkflowState(BaseModel):
    correlation_id: str
    document_id: str
    document_text: str | None = None
    obligations: list[Obligation] = Field(default_factory=list)
    dependency_links: list[DependencyLink] = Field(default_factory=list)
    impact_reports: list[ImpactReport] = Field(default_factory=list)
    action_items: list[ActionItem] = Field(default_factory=list)
    validation_results: list[ComplianceCheck] = Field(default_factory=list)
    review_items: list[Obligation] = Field(default_factory=list)
    audit_package: AuditPackage | None = None
    agent_runs: list[AgentRun] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)
    status: Literal[
        "ingested",
        "extracted",
        "review_required",
        "reasoned",
        "tasks_generated",
        "validated",
        "audit_ready",
        "failed"
    ] = "ingested"

