from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.v1.routes.runtime import get_runtime_store, get_workflow
from app.schemas.api import DemoFlowRequest, DemoFlowResponse
from app.services.review.service import build_review_queue


router = APIRouter(prefix="/orchestrate", tags=["orchestration"])


@router.post("/demo-run", response_model=DemoFlowResponse)
def run_demo_flow(
    payload: DemoFlowRequest,
    workflow=Depends(get_workflow),
    runtime=Depends(get_runtime_store),
) -> DemoFlowResponse:
    response = workflow.run(payload.document_id, payload.use_cached_extraction)
    runtime.save_run(response, build_review_queue(response.obligations))
    return response

