import json
import unittest
from pathlib import Path
from engine.arbitration import pending, record

class ArbitrationTest(unittest.TestCase):
    def test_coverage(self):
        root = Path(__file__).resolve().parents[1] / "campaign"
        doc = json.loads((root / "arbitration_cards.json").read_text())
        queue = json.loads((root / "arbitration_queue.json").read_text())
        expected = set(queue["bestiary"]["ids"]) | {c["id"] for c in queue["cases"]}
        linked = [i for c in doc["cards"] for i in c["linked_ids"]]
        self.assertEqual(set(linked), expected)
        self.assertEqual(len(linked), len(expected))
        self.assertEqual(len(linked), doc["original_count"])
    def test_confirmation(self):
        cards = [{"id": "A"}]
        with self.assertRaises(ValueError):
            record(cards, [], "A", "choice", "source")
        decisions = record(cards, [], "A", "choice", "source", confirmed=True)
        self.assertEqual(pending(cards, decisions), [])
        with self.assertRaises(ValueError):
            record(cards, decisions, "A", "other", "source", confirmed=True)
