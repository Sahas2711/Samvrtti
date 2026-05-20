from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.routes import audit, events, graph, obligations, orchestrate, regulations, review, runtime, tasks, validation


app = FastAPI(title="Saṁvṛtti API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(runtime.router, prefix="/api/v1")
app.include_router(regulations.router, prefix="/api/v1")
app.include_router(orchestrate.router, prefix="/api/v1")
app.include_router(obligations.router, prefix="/api/v1")
app.include_router(graph.router, prefix="/api/v1")
app.include_router(tasks.router, prefix="/api/v1")
app.include_router(validation.router, prefix="/api/v1")
app.include_router(audit.router, prefix="/api/v1")
app.include_router(review.router, prefix="/api/v1")
app.include_router(events.router, prefix="/api/v1")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}

