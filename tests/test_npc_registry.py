import json
import unittest
from pathlib import Path
from engine.npc_registry import NPCRegistry

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.registry = NPCRegistry()
        self.document = json.loads((Path(__file__).resolve().parents[1] / "campaign/npc_reference_candidate.json").read_text(encoding="utf-8"))
        self.registry.load_references(self.document)

    def test_reference_not_presence(self):
        self.assertEqual(len(self.registry.reference_names()), 29)
        self.assertEqual(self.registry.public_identities(), [])

    def test_explicit_binding(self):
        npc = self.registry.register("edmund", "Edmund Selwyn", "A", reference_name="Edmund Selwyn")
        self.assertEqual(npc.reference["reference_year"], 1)
        with self.assertRaises(LookupError):
            npc.current("year")
        with self.assertRaises(ValueError):
            self.registry.register("edmund", "Other", "B")

    def test_duplicate_reference(self):
        with self.assertRaises(ValueError):
            self.registry.load_references(self.document)

    def test_same_name_distinct_ids(self):
        self.registry.register("one", "Test", "B")
        self.registry.register("two", "Test", "C")
        self.assertEqual(len(self.registry.find_name("test")), 2)
