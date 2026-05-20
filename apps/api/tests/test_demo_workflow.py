from __future__ import annotations

import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.orchestration.bus import InMemoryEventBus
from app.orchestration.graph_workflow import DemoWorkflow


class DemoWorkflowTest(unittest.TestCase):
    def test_demo_workflow_happy_path(self) -> None:
        result = DemoWorkflow(InMemoryEventBus()).run("doc_rbi_2026_67_fmrd_45")

        self.assertEqual(result.status, "audit_ready")
        self.assertEqual(len(result.obligations), 7)
        self.assertGreaterEqual(len(result.action_items), 4)
        self.assertTrue(any(item.status == "review_required" for item in result.obligations))
        self.assertTrue(any(item.status == "non_compliant" for item in result.validation_results))
        self.assertTrue(result.audit_package.merkle_root)


if __name__ == "__main__":
    unittest.main()

