from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException

from app.api.v1.routes.runtime import get_runtime_store
from app.repositories.runtime_store import RuntimeStore


router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("/latest")
def get_latest_audit(runtime: RuntimeStore = Depends(get_runtime_store)) -> dict:
    if not runtime.last_run:
        raise HTTPException(status_code=404, detail="No audit package available")
    return runtime.last_run.audit_package.model_dump()

