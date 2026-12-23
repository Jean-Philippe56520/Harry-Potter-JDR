import unittest
import json
from unittest.mock import patch
from engine.session import prepare_resolution, prepare_application
from engine.persistence import PATHS
from engine.complete_save import OPERATIONS_PATH

class SessionTests(unittest.TestCase):
    def test_interruption(self):
        docs = dict.fromkeys(PATHS, "old")
        req = {"id":"scene-test","action":"check","threshold":50}
        with patch("engine.ledger.roll",return_value=42) as die:
            result, tx = prepare_resolution(req,"a"*40,docs,"[]",{})
            ops = json.loads(tx.files[OPERATIONS_PATH])
            ledger = next(v for k,v in tx.files.items() if k.endswith("/rolls.json"))
            again, _ = prepare_resolution(req,"b"*40,docs,ledger,ops)
            self.assertEqual(result,again)
            die.assert_called_once_with(100)
        updated = {k:v+"\nnew" for k,v in docs.items()}
        applied = prepare_application(req["id"],"b"*40,docs,updated,ledger,ops)
        new_ops = json.loads(applied.files[OPERATIONS_PATH])
        self.assertTrue(new_ops[req["id"]]["applied"])
        with self.assertRaises(ValueError):
            prepare_application(req["id"],"c"*40,updated,docs,ledger,new_ops)
