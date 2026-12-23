import unittest
from unittest.mock import patch
from engine.ledger import Ledger
from engine.npc_progression import resolve_period

class NPCProgressionTests(unittest.TestCase):
    def setUp(self):
        self.ledger = Ledger()
        self.ops = {}
        self.args = dict(npc_id="test", skill="skill", period="p1", closed=True,
                         evidence=[{"success":True,"source":"test","date":"1983-01-01"}],
                         score=40,intelligence=15,cap=45,ledger=self.ledger,operations=self.ops)
    def test_replay_and_cap(self):
        with patch("engine.ledger.roll", side_effect=[80,6]):
            key,result=resolve_period(**self.args)
        self.assertEqual(result["score"],45)
        self.args["ledger"]=Ledger.load(self.ledger.serialize())
        with patch("engine.ledger.roll", side_effect=AssertionError("reroll")):
            self.assertEqual(resolve_period(**self.args),(key,result))
        self.assertEqual(self.ledger.public(),())
        with self.assertRaises(ValueError):
            resolve_period(**{**self.args,"score":41})
    def test_missing_evidence_or_closure(self):
        for changes in ({"closed":False},{"evidence":[]},{"evidence":[{"success":False,"source":"test","date":"1983-01-01"}]}):
            with self.assertRaises(ValueError):
                resolve_period(**{**self.args,**changes})
        self.assertEqual(self.ops,{})

    def test_verified_skill_update(self):
        from engine.npc import NPC
        from engine.npc_progression import updated_npc_skill
        npc = NPC("test", "Synthetic", "A")
        npc.establish("skill:skill", 40, as_of="1983-01-01", source="fixture")
        with patch("engine.ledger.roll", side_effect=[80, 6]):
            key, result = resolve_period(**self.args)
        def update(score=40, outcome=result):
            return updated_npc_skill(npc, "skill", "p1", score, outcome,
                                     self.ops, as_of="1983-01-02")
        updated = update()
        self.assertEqual(updated.current("skill:skill"), 45)
        self.assertEqual(npc.current("skill:skill"), 40)
        self.assertEqual(updated.active["skill:skill"]["source"], key)
        with self.assertRaises(ValueError):
            update(outcome={**result, "score": 99})
        with self.assertRaises(ValueError):
            update(score=41)
        self.ops[key]["applied"] = True
        with self.assertRaises(ValueError):
            update()

    def test_atomic_skill_application(self):
        import json
        from engine.npc import NPC
        from engine.npc_progression import prepare_skill_application
        from engine.persistence import PATHS
        from engine.complete_save import OPERATIONS_PATH
        from engine.save import LEDGER_PATH
        npc = NPC("test", "Synthetic", "A")
        npc.establish("skill:skill", 40, as_of="1983-01-01", source="fixture")
        with patch("engine.ledger.roll", side_effect=[80, 6]):
            key, result = resolve_period(**self.args)
        kwargs = dict(as_of="1983-01-02", expected_head="a"*40,
                      documents=dict.fromkeys(PATHS, "synthetic"),
                      old_ledger=self.ledger.serialize(), old_operations=self.ops)
        tx = prepare_skill_application(npc, "skill", "p1", 40, result, **kwargs)
        record_path = "campaign/private/npc_records/test.json"
        self.assertEqual(set(tx.files), set(PATHS) | {OPERATIONS_PATH, LEDGER_PATH, record_path})
        record = json.loads(tx.files[record_path])
        self.assertEqual(record["active"]["skill:skill"]["value"], 45)
        self.assertEqual(record["active"]["skill:skill"]["source"], key)
        self.assertEqual(npc.current("skill:skill"), 40)
        self.assertFalse(self.ops[key]["applied"])
        persisted = json.loads(tx.files[OPERATIONS_PATH])
        self.assertTrue(persisted[key]["applied"])
        self.assertEqual(tx.files[LEDGER_PATH], kwargs["old_ledger"])
        with self.assertRaises(ValueError):
            prepare_skill_application(npc, "skill", "p1", 40, result,
                                      **{**kwargs, "old_operations": persisted})
