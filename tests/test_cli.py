import unittest
from unittest.mock import patch
from engine.cli import execute
from engine.ledger import Ledger

class CliTests(unittest.TestCase):
    def test_check(self):
        ledger=Ledger()
        with patch("engine.ledger.roll",return_value=42) as die:
            request={"action":"check","id":"test","threshold":50}
            self.assertEqual(execute(request,ledger)["outcome"],"success")
            self.assertEqual(execute(request,ledger)["roll"],42)
            die.assert_called_once_with(100)
    def test_spell(self):
        with patch("engine.ledger.roll",return_value=20):
            result=execute({"action":"spell","id":"spell","spell":{"skill":60,"penalty":30}},Ledger())
            self.assertEqual(result["threshold"],30)

    def test_registered_actions(self):
        ledger=Ledger()
        with patch("engine.ledger.roll",return_value=3) as die:
            self.assertTrue(execute({"action":"resistance","active":10,"passive":10,"id":"r"},ledger)["success"])
            self.assertTrue(execute({"action":"resistance","active":20,"passive":10,"id":"auto"},ledger)["success"])
            req={"action":"initiative","id":"i","initiative":{"dexterity":12,"kind":"silent"}}
            self.assertEqual(execute(req,ledger)["score"],18)
            self.assertEqual(execute(req,ledger)["die"],3)
            self.assertEqual(execute({"action":"learning","id":"l","learning":{"intelligence":16,"penalty":20}},ledger)["threshold"],60)
            self.assertEqual(die.call_count,3)
