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
