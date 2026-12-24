import json
import unittest
from pathlib import Path
from engine.economy import to_noises, from_noises, catalogue_price, purchase_balance


class EconomyTests(unittest.TestCase):
    def test_conversion(self):
        self.assertEqual(to_noises(gallion=1, mornille=2, noise=3), 554)
        for n in (0, 28, 29, 492, 493, 554, 100000):
            self.assertEqual(to_noises(**from_noises(n)), n)

    def test_catalogue(self):
        entries = json.loads((Path(__file__).resolve().parents[1] /
                              "campaign/prices_reference.json").read_text(encoding="utf-8"))["entries"]
        for entry in entries:
            with self.subTest(name=entry["name"]):
                if "printed_amount_range" in entry:
                    with self.assertRaises(ValueError):
                        catalogue_price(entry)
                    self.assertGreater(catalogue_price(entry, selected_amount=15), 0)
                else:
                    self.assertGreater(catalogue_price(entry), 0)
        juice = next(e for e in entries if e["name"] == "Jus de citrouille")
        self.assertEqual(catalogue_price(juice, quantity=2), 82)

    def test_balance(self):
        self.assertEqual(purchase_balance(493, 493), 0)
        for balance, price in ((10, 11), (-1, 0), (10, -1), (True, 0), (10, 1.5)):
            with self.assertRaises(ValueError):
                purchase_balance(balance, price)

    def test_registered_quote(self):
        from engine.operations import resolve_once, mark_applied
        from engine.ledger import Ledger
        ledger, operations = Ledger(), {}
        request = {"id": "test-purchase", "action": "purchase_quote",
                   "wallet": {"G": 1, "M": 0, "N": 0},
                   "confirmed_price_noises": 30}
        result = resolve_once(request, ledger, operations)
        self.assertEqual(result["wallet"], {"G": 0, "M": 15, "N": 28})
        self.assertEqual(resolve_once(request, ledger, operations), result)
        self.assertEqual(ledger.serialize(), "[]")
        mark_applied(request["id"], operations)
        with self.assertRaises(ValueError):
            mark_applied(request["id"], operations)
        with self.assertRaises(ValueError):
            resolve_once({**request, "confirmed_price_noises": 31}, ledger, operations)
