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
