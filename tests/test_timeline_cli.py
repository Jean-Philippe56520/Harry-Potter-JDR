import unittest
from engine.cli import execute
from engine.ledger import Ledger

class TimelineCliTests(unittest.TestCase):
    def test_read_only_plan(self):
        ledger = Ledger()
        before = ledger.serialize()
        state = {"lucius":{"fougue":0},"schedule":{"recurring":[],"deadlines":[]}}
        result = execute({"action":"plan_window","state":state,
                          "start":"1983-10-04T12:00","end":"1983-10-04T18:00",
                          "events":[{"id":"appointment","at":"1983-10-04T15:00",
                                     "kind":"deadline","requires_player":True}]},ledger)
        self.assertEqual(result["stop"]["id"],"appointment")
        self.assertEqual(result["planned"],[])
        self.assertEqual(ledger.serialize(),before)
