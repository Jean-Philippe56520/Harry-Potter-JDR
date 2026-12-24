import unittest
from engine.ledger import Ledger
from engine.operations import resolve_once
from engine.cli import public_result

class ArbitratedGatewayTests(unittest.TestCase):
    def test_private_effect_replay(self):
        ledger = Ledger.load("[]")
        operations = {}
        request = {"id":"arbitration-test","action":"arbitrated_effect","secret":True,
                   "effect":"glue","options":{"strength":12,"extreme":True}}
        result = resolve_once(request, ledger, operations)
        self.assertEqual(result, {"effect":"glue","value":48})
        self.assertEqual(resolve_once(request, ledger, operations), result)
        self.assertIsNone(public_result(request,result,ledger))
        self.assertEqual(ledger.serialize(),"[]")
    def test_unknown_effect(self):
        with self.assertRaises(ValueError):
            resolve_once({"id":"unknown","action":"arbitrated_effect","secret":True,
                          "effect":"unknown"}, Ledger.load("[]"), {})
