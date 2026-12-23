import unittest
from unittest.mock import patch
from engine.operations import resolve_once,mark_applied
from engine.ledger import Ledger

class OperationTests(unittest.TestCase):
    def test_once(self):
        ops={}
        ledger=Ledger()
        req={"id":"one","action":"check","threshold":50}
        with patch("engine.ledger.roll",return_value=42) as die:
            first=resolve_once(req,ledger,ops)
            self.assertEqual(resolve_once(req,ledger,ops),first)
            die.assert_called_once_with(100)
            with self.assertRaises(ValueError):
                resolve_once({**req,"threshold":60},ledger,ops)
        mark_applied("one",ops)
        with self.assertRaises(ValueError):
            mark_applied("one",ops)

    def test_reserved_separator(self):
        with self.assertRaises(ValueError):
            resolve_once({"id":"one/check","action":"roll"},Ledger(),{})

    def test_invalid_registry_before_roll(self):
        req={"id":"new","action":"roll"}
        for ops in ([], {"bad":{"signature":"x","result":42,"applied":False}}, {"bad":{"signature":"a"*64,"result":42,"applied":1}}, {"bad/key":{"signature":"a"*64,"result":42,"applied":False}}):
            with self.subTest(ops=ops), patch("engine.ledger.roll") as die:
                with self.assertRaises(ValueError):
                    resolve_once(req,Ledger(),ops)
                die.assert_not_called()
