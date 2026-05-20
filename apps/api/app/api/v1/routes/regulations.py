from __future__ import annotations

from fastapi import APIRouter

from app.services.fixture_loader import load_fixture


router = APIRouter(prefix="/regulations", tags=["regulations"])


@router.get("/")
def list_regulations() -> dict:
    document = load_fixture("circulars", "rbi_fraud_reporting_2026.json")
    return {"items": [document]}

