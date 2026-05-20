from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.v1.routes.runtime import get_runtime_store
from app.repositories.runtime_store import RuntimeStore


router = APIRouter(prefix="/review", tags=["review"])


@router.get("/")
def list_review_items(runtime: RuntimeStore = Depends(get_runtime_store)) -> dict:
    return {"items": runtime.review_queue, "history": runtime.review_history}

