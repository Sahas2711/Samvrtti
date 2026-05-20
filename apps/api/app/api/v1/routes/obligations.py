from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException

from app.api.v1.routes.runtime import get_runtime_store
from app.repositories.runtime_store import RuntimeStore


router = APIRouter(prefix="/obligations", tags=["obligations"])


@router.get("/")
def list_obligations(runtime: RuntimeStore = Depends(get_runtime_store)) -> dict:
    if not runtime.last_run:
        return {"items": []}
    return {"items": runtime.last_run.obligations}


@router.get("/{obligation_id}")
def get_obligation(obligation_id: str, runtime: RuntimeStore = Depends(get_runtime_store)) -> dict:
    if not runtime.last_run:
        raise HTTPException(status_code=404, detail="No workflow run available")
    for obligation in runtime.last_run.obligations:
        if obligation.id == obligation_id:
            return obligation.model_dump()
    raise HTTPException(status_code=404, detail="Obligation not found")

