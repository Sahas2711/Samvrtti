from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.v1.routes.runtime import get_runtime_store
from app.repositories.runtime_store import RuntimeStore


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/")
def list_tasks(runtime: RuntimeStore = Depends(get_runtime_store)) -> dict:
    if not runtime.last_run:
        return {"items": []}
    return {"items": runtime.last_run.action_items}

