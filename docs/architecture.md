# Saṁvṛtti Architecture

- Frontend: Next.js single-page hackathon dashboard.
- Backend: FastAPI with deterministic demo workflow orchestration.
- Fixtures: Seeded RBI circular, policy state, org chart, and evidence artifacts.
- Core flow: ingestion -> extraction -> dependency reasoning -> task generation -> validation -> audit package.
- Reliability: cached extraction toggle, generated HTML audit fallback, in-memory event bus, deterministic anomaly trigger.

