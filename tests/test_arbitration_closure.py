import json
import unittest
from pathlib import Path

class ArbitrationClosureTest(unittest.TestCase):
    def test_decision_coverage(self):
        root = Path(__file__).resolve().parents[1] / "campaign"
        decisions = json.loads((root / "arbitration_decisions.json").read_text())
        questions = json.loads((root / "arbitration_final.json").read_text())["questions"]
        self.assertEqual(decisions["deferred"], [])
        self.assertEqual(decisions["counts"], {"confirmed": 42, "deferred": 0})
        self.assertEqual(len(decisions["decisions"]), 42)
        self.assertEqual({d["id"] for d in decisions["decisions"]}, {q["id"] for q in questions})
        self.assertTrue(all(d["status"] == "confirmed_not_applied" for d in decisions["decisions"]))
