import json
import unittest
from unittest.mock import patch
from engine.npc_progression import prepare_period_resolution, prepare_period_application
from engine.persistence import PATHS
from engine.complete_save import OPERATIONS_PATH
from engine.save import LEDGER_PATH


class NPCProgressionIntegrationTests(unittest.TestCase):
    def test_persist_apply_and_reject_duplicate(self):
        docs = dict.fromkeys(PATHS, "synthetic")
        args = dict(npc_id="test", skill="skill", period="p1", closed=True,
                    evidence=[{"success": True, "source": "test", "date": "1983-01-01"}],
                    score=40, intelligence=15, cap=45)
        with patch("engine.ledger.roll", side_effect=[80, 6]) as die:
            key, result, tx = prepare_period_resolution("a"*40, docs, "[]", {}, **args)
            self.assertEqual(die.call_count, 2)
        ops = json.loads(tx.files[OPERATIONS_PATH])
        ledger = tx.files[LEDGER_PATH]
        self.assertFalse(ops[key]["applied"])
        self.assertEqual(result["score"], 45)
        with patch("engine.ledger.roll", side_effect=AssertionError("reroll")):
            again, replay, _ = prepare_period_resolution("b"*40, docs, ledger, ops, **args)
            self.assertEqual((again, replay), (key, result))
        updated = {**docs, PATHS[0]: "synthetic score=45", PATHS[1]: "synthetic\nXP applied"}
        applied = prepare_period_application(key, "b"*40, docs, updated, ledger, ops)
        self.assertEqual(applied.files[PATHS[0]], updated[PATHS[0]])
        self.assertEqual(applied.files[LEDGER_PATH], ledger)
        new_ops = json.loads(applied.files[OPERATIONS_PATH])
        self.assertTrue(new_ops[key]["applied"])
        with self.assertRaises(ValueError):
            prepare_period_application(key, "c"*40, updated, updated, ledger, new_ops)
        with patch("engine.ledger.roll", side_effect=AssertionError("reroll")):
            with self.assertRaises(ValueError):
                prepare_period_resolution("c"*40, updated, ledger, new_ops, **{**args, "score": 45})
            with self.assertRaises(ValueError):
                prepare_period_resolution("c"*40, updated, ledger, new_ops, **{**args, "period": "p2", "closed": False})
        with patch("engine.ledger.roll", side_effect=[80, 6]):
            next_key, _, next_tx = prepare_period_resolution("c"*40, updated, ledger, new_ops, **{**args, "period": "p2"})
        self.assertNotEqual(next_key, key)
        self.assertTrue(json.loads(next_tx.files[OPERATIONS_PATH])[key]["applied"])
