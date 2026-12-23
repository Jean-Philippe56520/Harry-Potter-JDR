import unittest
from unittest.mock import patch
from engine.ledger import Ledger

class LedgerTests(unittest.TestCase):
    def test_replay(self):
        with patch("engine.ledger.roll",return_value=42) as die:
            l=Ledger()
            e=l.resolve("scene-1")
            self.assertEqual(l.resolve("scene-1"),e)
            self.assertEqual(Ledger.load(l.serialize()).resolve("scene-1"),e)
            die.assert_called_once_with(100)
            with self.assertRaises(ValueError):
                l.resolve("scene-1",6)
    def test_secret(self):
        l=Ledger()
        l.resolve("private",secret=True)
        self.assertEqual(l.public(),())
        self.assertEqual(Ledger.load(l.serialize()).public(),())
