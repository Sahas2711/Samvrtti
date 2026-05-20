from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.v1.routes.runtime import get_runtime_store
from app.repositories.runtime_store import RuntimeStore


router = APIRouter(prefix="/graph", tags=["graph"])


@router.get("/")
def get_graph(runtime: RuntimeStore = Depends(get_runtime_store)) -> dict:
    if not runtime.last_run:
        return {"nodes": [], "edges": [], "impact_reports": []}

    nodes: dict[str, dict] = {}
    for obligation in runtime.last_run.obligations:
        nodes[obligation.id] = {"id": obligation.id, "label": obligation.title, "type": "obligation"}
    for report in runtime.last_run.impact_reports:
        for target in report.targets:
            nodes[target.id] = {"id": target.id, "label": target.name, "type": target.type}

    edges = [
        {
            "source": link.source_id,
            "target": link.target_id,
            "relation": link.relation,
            "rationale": link.rationale,
        }
        for link in runtime.last_run.dependency_links
    ]
    return {"nodes": list(nodes.values()), "edges": edges, "impact_reports": runtime.last_run.impact_reports}

