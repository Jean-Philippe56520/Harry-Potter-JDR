import unittest
from engine.npc import NPC

class NPCTests(unittest.TestCase):
    def setUp(self):
        self.npc = NPC("test-1", "Test", "B", reference={"hp": 8})

    def test_reference_not_active(self):
        with self.assertRaises(LookupError):
            self.npc.current("hp")

    def test_chronology(self):
        self.npc.establish("hp", 7, as_of="1983-10-04", source="test")
        with self.assertRaises(ValueError):
            self.npc.establish("hp", 8, as_of="1983-10-03", source="old")
        with self.assertRaises(ValueError):
            self.npc.establish("hp", 6, as_of="1983-10-04", source="conflict")
        self.assertEqual(self.npc.current("hp"), 7)

    def test_knowledge_isolation(self):
        other = NPC("test-2", "Other", "C")
        self.npc.learn_fact("fact", as_of="1983-10-04", source="witness")
        self.assertTrue(self.npc.knows("fact"))
        self.assertFalse(other.knows("fact"))
        self.assertNotIn("knowledge", self.npc.public_identity())

    def test_invalid_depth(self):
        with self.assertRaises(ValueError):
            NPC("test", "Test", "D")
