import json
import unittest
from unittest.mock import patch
from engine.campaign_initiative import prepare_initiative_fougue, apply_initiative_fougue
from engine.session import prepare_resolution
from engine.persistence import PATHS
from engine.save import LEDGER_PATH
from engine.complete_save import OPERATIONS_PATH

class InitiativeFougueTests(unittest.TestCase):
    def test_roundtrip(self):
        docs = dict.fromkeys(PATHS, "fixture")
        docs[PATHS[0]] = "Fougue 2/5"
        original = dict(id="initiative-fixture", action="initiative", secret=False,
                        initiative=dict(dexterity=12, kind="classic"))
        ref = "a"*40
        with patch("engine.ledger.roll", side_effect=[3,5]) as die:
            previous, tx = prepare_resolution(original, ref, docs, "[]", {})
            ledger = tx.files[LEDGER_PATH]
            ops = json.loads(tx.files[OPERATIONS_PATH])
            req = dict(id=original["id"]+"-fougue", action="initiative_fougue",
                       secret=False, previous=previous, points=2, spend=True, authority="player")
            with self.assertRaises(ValueError):
                prepare_initiative_fougue(original, dict(req, spend=False), ref, docs, ledger, ops)
            result, tx = prepare_initiative_fougue(original, req, ref, docs, ledger, ops)
            self.assertEqual(result["initiative"]["score"], 19)
            ledger = tx.files[LEDGER_PATH]
            ops = json.loads(tx.files[OPERATIONS_PATH])
            again, _ = prepare_initiative_fougue(original, req, ref, docs, ledger, ops)
            self.assertEqual(result, again)
            options = dict(state_before="Fougue 2/5", state_after="Fougue 1/5",
                           consequences="fixture", private_consequences="private-marker")
            with self.assertRaises(ValueError):
                apply_initiative_fougue(original, req, ref, docs, ledger, ops,
                                       **dict(options, state_after="Fougue 0/5"))
            result2, saved = apply_initiative_fougue(original, req, ref, docs, ledger, ops, **options)
            self.assertEqual(result, result2)
            self.assertEqual(saved.files[LEDGER_PATH], ledger)
            self.assertNotIn("private-marker", saved.files[PATHS[1]])
            self.assertIn("private-marker", saved.files[PATHS[2]])
            applied = json.loads(saved.files[OPERATIONS_PATH])
            self.assertTrue(all(e["applied"] for e in applied.values()))
            with self.assertRaises(ValueError):
                apply_initiative_fougue(original, req, ref, docs, ledger, applied, **options)
            self.assertEqual(die.call_count, 2)
