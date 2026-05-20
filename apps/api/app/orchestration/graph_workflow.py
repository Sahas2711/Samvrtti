from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from app.agents.base import agent_run
from app.orchestration.bus import InMemoryEventBus
from app.orchestration.events import build_event
from app.orchestration.state import WorkflowState
from app.schemas.api import DemoFlowResponse
from app.services.audit.service import build_audit_package
from app.services.extraction.service import extract_obligations
from app.services.graph.service import build_dependency_view
from app.services.ingestion.service import load_document
from app.services.review.service import build_review_queue
from app.services.validation.service import run_validation
from app.services.workflow.service import build_action_items


class DemoWorkflow:
    def __init__(self, event_bus: InMemoryEventBus) -> None:
        self.event_bus = event_bus

    def run(self, document_id: str, use_cached_extraction: bool = False) -> DemoFlowResponse:
        correlation_id = f"corr_{uuid4().hex[:10]}"
        state = WorkflowState(correlation_id=correlation_id, document_id=document_id)

        document, paragraphs = load_document(document_id)
        state.document_text = document.document_text
        state.agent_runs.append(agent_run("ingestion_agent", correlation_id, "completed", "Document validated and loaded.", {"document_id": document_id}))
        self.event_bus.publish(build_event("document.ingested.v1", correlation_id, "ingestion_agent", document_id, {"title": document.title}))

        state.obligations = extract_obligations(paragraphs, use_cached_extraction=use_cached_extraction)
        state.status = "extracted"
        state.agent_runs.append(agent_run("extraction_agent", correlation_id, "completed", f"Extracted {len(state.obligations)} obligations.", {"fallback_mode": use_cached_extraction}))
        self.event_bus.publish(build_event("obligations.extracted.v1", correlation_id, "extraction_agent", document_id, {"count": len(state.obligations)}))

        state.review_items = [item.obligation for item in build_review_queue(state.obligations)]
        if state.review_items:
            state.agent_runs.append(agent_run("review_service", correlation_id, "completed", f"Queued {len(state.review_items)} low-confidence obligation for review."))
            self.event_bus.publish(build_event("review.required.v1", correlation_id, "review_service", document_id, {"count": len(state.review_items)}))

        state.dependency_links, state.impact_reports = build_dependency_view(state.obligations)
        state.status = "reasoned"
        state.agent_runs.append(agent_run("reasoning_agent", correlation_id, "completed", f"Built {len(state.dependency_links)} dependency links.", {"impact_reports": len(state.impact_reports)}))
        self.event_bus.publish(build_event("dependencies.resolved.v1", correlation_id, "reasoning_agent", document_id, {"link_count": len(state.dependency_links)}))

        state.action_items = build_action_items(state.impact_reports)
        state.status = "tasks_generated"
        state.agent_runs.append(agent_run("workflow_agent", correlation_id, "completed", f"Generated {len(state.action_items)} action items."))
        self.event_bus.publish(build_event("tasks.generated.v1", correlation_id, "workflow_agent", document_id, {"task_count": len(state.action_items)}))

        state.validation_results = run_validation(state.obligations)
        state.status = "validated"
        state.agent_runs.append(agent_run("validation_agent", correlation_id, "completed", f"Produced {len(state.validation_results)} validation results."))
        self.event_bus.publish(build_event("validation.completed.v1", correlation_id, "validation_agent", document_id, {"check_count": len(state.validation_results)}))

        state.audit_package = build_audit_package(document, state.obligations, state.validation_results)
        state.status = "audit_ready"
        state.agent_runs.append(agent_run("audit_agent", correlation_id, "completed", "Generated audit package and integrity proof.", {"audit_package_id": state.audit_package.id}))
        self.event_bus.publish(build_event("audit.generated.v1", correlation_id, "audit_agent", document_id, {"audit_package_id": state.audit_package.id}))

        return DemoFlowResponse(
            correlation_id=correlation_id,
            status=state.status,
            document=document,
            obligations=state.obligations,
            dependency_links=state.dependency_links,
            impact_reports=state.impact_reports,
            action_items=state.action_items,
            validation_results=state.validation_results,
            audit_package=state.audit_package,
            agent_runs=state.agent_runs,
            fallback_mode=use_cached_extraction,
            generated_at=datetime.now(timezone.utc),
        )

