import unittest
from engine.complete_save import prepare_complete,OPERATIONS_PATH
from engine.persistence import PATHS
from engine.ledger import Ledger
from engine.operations import resolve_once,mark_applied
from copy import deepcopy

class CompleteSaveTests(unittest.TestCase):
    def test_complete(self):
        docs=dict.fromkeys(PATHS,"old")
        ledger=Ledger()
        ops={}
        resolve_once({"id":"test","action":"check","threshold":50},ledger,ops)
        old=deepcopy(ops)
        mark_applied("test",ops)
        tx=prepare_complete("save","a"*40,docs,docs,"[]",ledger,old,ops)
        self.assertEqual(len(tx.files),5)
        self.assertIn(OPERATIONS_PATH,tx.files)
        with self.assertRaises(ValueError):
            prepare_complete("save","a"*40,docs,docs,"[]",ledger,ops,old)

    def test_reject_invalid_registry(self):
        docs=dict.fromkeys(PATHS,"old")
        for old,new in (([],{}),({},{"bad":{"signature":"invalid","result":42,"applied":False}})):
            with self.subTest(old=old,new=new):
                with self.assertRaises(ValueError):
                    prepare_complete("save","a"*40,docs,docs,"[]",Ledger(),old,new)

    def test_purchase_transaction(self):
        import json
        docs = dict(zip(PATHS, ("Personal: 1G; research: 2G", "History\n", "Private history\n")))
        ledger, ops = Ledger(), {}
        request = {"id":"fixture-purchase","action":"purchase_quote",
                   "wallet":{"G":1,"M":0,"N":0},"confirmed_price_noises":30}
        result = resolve_once(request, ledger, ops)
        old = deepcopy(ops)
        updated = dict(docs)
        w = result["wallet"]
        updated[PATHS[0]] = f"Personal: {w['G']}G {w['M']}M {w['N']}N; research: 2G"
        updated[PATHS[1]] += "Fixture purchase: 30N\n"
        updated[PATHS[2]] += "Fixture purchase applied\n"
        mark_applied(request["id"], ops)
        tx = prepare_complete("fixture-purchase","a"*40,docs,updated,"[]",ledger,old,ops)
        self.assertEqual(tx.files[PATHS[0]], "Personal: 0G 15M 28N; research: 2G")
        self.assertEqual(tx.files[PATHS[1]], updated[PATHS[1]])
        self.assertEqual(tx.files[PATHS[2]], updated[PATHS[2]])
        self.assertTrue(json.loads(tx.files[OPERATIONS_PATH])[request["id"]]["applied"])
        self.assertEqual(len(tx.files), 5)
        self.assertEqual(docs[PATHS[0]], "Personal: 1G; research: 2G")
        with self.assertRaises(ValueError):
            prepare_complete("fixture-purchase","a"*40,updated,docs,"[]",ledger,ops,old)

    def test_potion_transaction(self):
        import json
        from unittest.mock import patch
        docs = dict(zip(PATHS, ("Known: none; stock: 0", "History\n", "Private history\n")))
        ledger, ops = Ledger(), {}
        requests = [
            {"id":"fixture-learn","action":"potion_check","skill":70,"malus":-20},
            {"id":"fixture-brew","action":"potion_check","skill":70,"malus":-20},
        ]
        with patch("engine.ledger.roll", side_effect=[20, 30]) as die:
            for request in requests:
                result = resolve_once(request, ledger, ops)
                self.assertEqual(result["outcome"], "success")
                self.assertEqual(resolve_once(request, Ledger.load(ledger.serialize()), ops), result)
            self.assertEqual(die.call_count, 2)
        old = deepcopy(ops)
        updated = dict(docs)
        updated[PATHS[0]] = "Known: fixture potion; stock: 1"
        updated[PATHS[1]] += "Fixture learning and brewing\n"
        updated[PATHS[2]] += "Fixture effects approved by MJ\n"
        for request in requests:
            mark_applied(request["id"], ops)
        tx = prepare_complete("fixture-potions","a"*40,docs,updated,"[]",ledger,old,ops)
        self.assertEqual(tx.files[PATHS[0]], updated[PATHS[0]])
        self.assertEqual(len(tx.files), 5)
        for request in requests:
            self.assertTrue(json.loads(tx.files[OPERATIONS_PATH])[request["id"]]["applied"])
            with self.assertRaises(ValueError):
                mark_applied(request["id"], ops)
        self.assertEqual(docs[PATHS[0]], "Known: none; stock: 0")
