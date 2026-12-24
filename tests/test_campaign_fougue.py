import unittest
from unittest.mock import patch
from engine.campaign_fougue import prepare_fougue, apply_fougue
from engine.persistence import PATHS
from engine.operations import signature

class CampaignFougueTests(unittest.TestCase):
    def setUp(self):
        self.docs = dict(zip(PATHS, ("fougue 1/5", "Journal", "Chronique")))
        self.req = dict(id="test-fougue", action="fougue", secret=False,
                        points=1, important=True, risky=False, decision=True,
                        authority="player", threshold=50)
        self.ops = {"test-fougue": dict(signature=signature(self.req),
                    result=dict(remaining=0, original=72, reversed=27), applied=False)}

    @patch("engine.session.prepare_resolution")
    def test_authorized(self, resolve):
        prepare_fougue(self.req, "head", self.docs, "[]", {})
        resolve.assert_called_once()

    def test_refused(self):
        for changes in (dict(decision=False), dict(authority="mj"),
                        dict(points=2), dict(secret=True)):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                prepare_fougue(dict(self.req, **changes), "head", self.docs, "[]", {})

    @patch("engine.session.prepare_application")
    def test_application(self, apply):
        apply.return_value = object()
        ledger = '[{"id":"test-fougue","sides":100,"result":72,"secret":false}]'
        result, tx = apply_fougue(self.req, "head", self.docs, ledger, self.ops,
            invert=True, state_before="fougue 1/5", state_after="fougue 0/5",
            consequences="Test fictif")
        self.assertEqual(result.roll, 27)
        self.assertEqual(apply.call_args.args[3][PATHS[0]], "fougue 0/5")
        self.assertEqual(apply.call_args.args[4], ledger)

    def test_duplicate(self):
        self.ops["test-fougue"]["applied"] = True
        with self.assertRaises(ValueError):
            apply_fougue(self.req, "head", self.docs, "[]", self.ops,
                invert=False, state_before="fougue 1/5", state_after="fougue 0/5",
                consequences="Test fictif")
