from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel

from app.schemas.domain import (
    ActionItem,
    AgentRun,
    AuditPackage,
    ComplianceCheck,
    DependencyLink,
    ImpactReport,
    Obligation,
    RegulatoryDocument,
)


class DemoFlowRequest(BaseModel):
    document_id: str = "doc_rbi_2026_67_fmrd_45"
    use_cached_extraction: bool = False


class DemoFlowResponse(BaseModel):
    correlation_id: str
    status: str
    document: RegulatoryDocument
    obligations: list[Obligation]
    dependency_links: list[DependencyLink]
    impact_reports: list[ImpactReport]
    action_items: list[ActionItem]
    validation_results: list[ComplianceCheck]
    audit_package: AuditPackage
    agent_runs: list[AgentRun]
    fallback_mode: bool = False
    generated_at: datetime


class ReviewQueueItem(BaseModel):
    obligation: Obligation
    recommendation: str


class ReviewDecisionRequest(BaseModel):
    resolution: Literal["approved", "modified", "rejected"]
    reviewer: str
    note: str

