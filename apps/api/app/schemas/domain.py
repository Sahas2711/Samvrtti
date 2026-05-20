from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


class RegulatoryDocument(BaseModel):
    id: str
    title: str
    doc_type: str
    issued_at: datetime
    source: str
    summary: str
    document_text: str


class DocumentParagraph(BaseModel):
    id: str
    heading: str
    text: str


class ObligationProvenance(BaseModel):
    paragraph_id: str
    source_quote: str
    explanation: str


class Obligation(BaseModel):
    id: str
    title: str
    actor: str
    action: str
    deadline: str
    condition: str | None = None
    confidence: float = Field(ge=0, le=1)
    status: Literal["ready", "review_required"] = "ready"
    provenance: ObligationProvenance


class DependencyLink(BaseModel):
    source_id: str
    target_id: str
    relation: str
    rationale: str


class ImpactTarget(BaseModel):
    type: Literal["policy", "department", "system", "control"]
    id: str
    name: str
    owner: str | None = None
    action_hint: str | None = None


class ImpactReport(BaseModel):
    obligation_id: str
    summary: str
    targets: list[ImpactTarget]


class ActionItem(BaseModel):
    id: str
    obligation_id: str
    title: str
    assignee: str
    department: str
    deadline: str
    draft_artifact: str
    status: Literal["open", "in_progress", "completed"] = "open"


class ComplianceCheck(BaseModel):
    id: str
    obligation_id: str
    status: Literal["compliant", "non_compliant", "unknown"]
    severity: Literal["low", "medium", "high"]
    summary: str
    evidence_ids: list[str] = []
    remediation: list[str] = []


class EvidenceArtifact(BaseModel):
    id: str
    type: str
    title: str
    created_at: datetime
    content: str
    linked_obligation_ids: list[str]


class AuditPackage(BaseModel):
    id: str
    document_id: str
    generated_at: datetime
    narrative: str
    evidence_ids: list[str]
    merkle_root: str
    chain_hash: str
    html_path: str


class ReviewDecision(BaseModel):
    obligation_id: str
    resolution: Literal["approved", "modified", "rejected"]
    reviewer: str
    note: str


class AgentRun(BaseModel):
    id: str
    agent: str
    correlation_id: str
    status: Literal["started", "completed", "failed"]
    message: str
    metadata: dict[str, Any] = {}


class EventEnvelope(BaseModel):
    event_id: str
    event_type: str
    correlation_id: str
    producer: str
    entity_id: str
    payload: dict[str, Any]
    timestamp: datetime

