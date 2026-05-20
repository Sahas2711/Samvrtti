from __future__ import annotations

from app.orchestration.bus import InMemoryEventBus
from app.orchestration.graph_workflow import DemoWorkflow


def main() -> None:
    result = DemoWorkflow(InMemoryEventBus()).run("doc_rbi_2026_67_fmrd_45")
    print("Audit package:", result.audit_package.id)
    print("Merkle root:", result.audit_package.merkle_root)
    print("Chain hash:", result.audit_package.chain_hash)
    print("HTML report:", result.audit_package.html_path)


if __name__ == "__main__":
    main()

