from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.v1.routes.runtime import get_runtime_store
from app.repositories.runtime_store import RuntimeStore


router = APIRouter(prefix="/validation", tags=["validation"])


@router.get("/")
def list_validation_results(runtime: RuntimeStore = Depends(get_runtime_store)) -> dict:
    if not runtime.last_run:
        return {"items": []}
    return {"items": runtime.last_run.validation_results}

