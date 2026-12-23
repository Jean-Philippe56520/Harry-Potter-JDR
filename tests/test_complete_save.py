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
