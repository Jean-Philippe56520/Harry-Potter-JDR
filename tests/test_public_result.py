import unittest
from engine.cli import public_result, execute
from engine.ledger import Ledger

class PublicResultTests(unittest.TestCase):
    def test_secret_and_public(self):
        ledger = Ledger()
        for secret in (True, False):
            req = {"id":str(secret),"action":"check","threshold":50,"secret":secret}
            result = execute(req, ledger)
            self.assertEqual(public_result(req,result,ledger),None if secret else result)
        self.assertIsNone(public_result({"id":"True","action":"check"}, {}, ledger))
        self.assertIsNone(public_result({"action":"plan_window"}, {"pending":["private"]}, ledger))

    def test_cli_replay_separates_public_result(self):
        import subprocess
        import sys
        import json
        def invoke(request, ledger, operations):
            return json.loads(subprocess.check_output(
                [sys.executable, "-m", "engine.cli"],
                input=json.dumps(dict(request=request, ledger=ledger,
                                      operations=operations)).encode()))
        secret = {"id":"private-test","action":"check","threshold":50,"secret":True}
        first = invoke(secret, [], {})
        self.assertIsNone(first["public_result"])
        replay = invoke(secret, first["ledger"], first["operations"])
        self.assertEqual(first, replay)
        public = invoke({"id":"public-test","action":"check","threshold":40},
                        replay["ledger"], replay["operations"])
        self.assertEqual(public["public_result"], public["result"])
        self.assertNotIn("private-test", json.dumps(public["public_result"]))
