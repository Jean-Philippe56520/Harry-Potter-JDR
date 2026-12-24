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


    def test_transaction_roundtrip(self):
        from engine.session import run_transaction
        from engine.save import LEDGER_PATH
        current = ["a"*40]
        revisions = {current[0]: {**dict.fromkeys(PATHS,"old"), LEDGER_PATH:"[]", OPERATIONS_PATH:"{}"}}
        reads = []
        pending = {}
        def read(ref,path):
            reads.append((ref,path))
            return revisions[ref][path]
        def tree(parent,entries):
            pending.update({e["path"]:e["content"] for e in entries})
            return "tree"
        def commit(tree_sha,parent,message):
            sha = chr(ord(parent[0])+1)*40
            revisions[sha] = dict(pending)
            return sha
        def move(sha,expected):
            if current[0] != expected:
                return False
            current[0] = sha
            return True
        kwargs = dict(head=lambda:current[0],read=read,tree=tree,commit=commit,move=move)
        req = {"id":"fixture","action":"check","threshold":50}
        def prepare(sha,docs,ledger,ops):
            return prepare_resolution(req,sha,docs,ledger,ops)
        with patch("engine.ledger.roll",return_value=42) as die:
            result,saved = run_transaction(prepare,**kwargs)
            self.assertEqual(saved,"b"*40)
            self.assertEqual({ref for ref,path in reads[:5]},{"a"*40})
            self.assertEqual(len(reads),10)
            again,_ = run_transaction(prepare,**kwargs)
            self.assertEqual(result,again)
            die.assert_called_once_with(100)
        def apply(sha,docs,ledger,ops):
            updated = {k:v+"\nnew" for k,v in docs.items()}
            return None,prepare_application(req["id"],sha,docs,updated,ledger,ops)
        run_transaction(apply,**kwargs)
        self.assertTrue(json.loads(revisions[current[0]][OPERATIONS_PATH])["fixture"]["applied"])
        with self.assertRaises(ValueError):
            run_transaction(apply,**kwargs)
        def concurrent(sha,docs,ledger,ops):
            result,tx = prepare(sha,docs,ledger,ops)
            current[0] = "f"*40
            return result,tx
        with self.assertRaises(RuntimeError):
            run_transaction(concurrent,**kwargs)
