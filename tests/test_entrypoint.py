import json
import subprocess
import sys
import unittest

class EntrypointTests(unittest.TestCase):
    def invoke(self,payload):
        p=subprocess.run([sys.executable,"-m","engine.cli"],input=json.dumps(payload),text=True,capture_output=True,check=True)
        return json.loads(p.stdout)
    def test_roundtrip(self):
        req={"id":"integration-1","action":"check","threshold":50}
        first=self.invoke({"request":req,"ledger":[],"operations":{}})
        second=self.invoke({"request":req,"ledger":first["ledger"],"operations":first["operations"]})
        self.assertEqual(first,second)
        self.assertEqual(len(first["ledger"]),1)
        self.assertEqual(len(first["operations"]),1)
        self.assertTrue(1<=first["result"]["roll"]<=100)
