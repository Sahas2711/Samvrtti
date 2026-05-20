from __future__ import annotations

import json

from app.orchestration.bus import InMemoryEventBus
from app.orchestration.graph_workflow import DemoWorkflow


def main() -> None:
    workflow = DemoWorkflow(InMemoryEventBus())
    result = workflow.run("doc_rbi_2026_67_fmrd_45")
    print(json.dumps(result.model_dump(mode="json"), indent=2))


if __name__ == "__main__":
    main()

