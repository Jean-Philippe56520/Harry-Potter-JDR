import hashlib
import json
import unittest
from pathlib import Path
from engine.npc_candidate import validate_candidate

ROOT = Path(__file__).resolve().parents[1]

class CandidateTests(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads((ROOT / "campaign/private/npc_active_candidate.json").read_text(encoding="utf-8"))
        raw = (ROOT / "campaign/05_ETAT_ACTUEL.md").read_bytes()
        self.blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

    def validate(self):
        return validate_candidate(self.doc, source_blob=self.blob)

    def test_import(self):
        records = self.validate()
        self.assertEqual(len(records), 52)
        self.assertEqual(sum("rank" in r["facts"] for r in records.values()), 11)
        self.assertEqual(sum("quidditch_role" in r["facts"] for r in records.values()), 40)
        self.assertTrue(all(r["depth"] is None for r in records.values()))

    def test_duplicate(self):
        self.doc["records"].append(self.doc["records"][0])
        with self.assertRaises(ValueError):
            self.validate()

    def test_source_mismatch(self):
        self.doc["source"]["blob"] = "invalid"
        with self.assertRaises(ValueError):
            self.validate()

    def test_copy(self):
        records = self.validate()
        records.clear()
        self.assertEqual(len(self.doc["records"]), 52)

    def test_registry_isolation(self):
        from engine.npc_registry import NPCRegistry
        registry = NPCRegistry()
        registry.load_candidates(self.doc, source_blob=self.blob)
        self.assertEqual(len(registry.candidate_names()), 52)
        self.assertEqual(registry.public_identities(), [])
        name = registry.candidate_names()[0]
        record = registry.candidate(name)
        record["facts"].clear()
        self.assertTrue(registry.candidate(name)["facts"])
        with self.assertRaises(ValueError):
            registry.load_candidates(self.doc, source_blob=self.blob)
        self.assertEqual(len(registry.candidate_names()), 52)
