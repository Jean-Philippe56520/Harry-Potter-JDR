"""Isolated integration: real engine, simulated Git storage, deterministic dice."""
import json
import unittest
from unittest.mock import patch
from engine.mj_interface import resolve_for_mj, player_view
from engine.session import run_transaction, prepare_application
from engine.persistence import PATHS
from engine.save import LEDGER_PATH
from engine.complete_save import OPERATIONS_PATH

class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.current = "a"*40
        self.revisions = {self.current: {**dict.fromkeys(PATHS, "fixture"), LEDGER_PATH:"[]", OPERATIONS_PATH:"{}"}}
        self.pending = {}
        self.reject = False
        self.kw = dict(head=lambda:self.current, read=self.read, tree=self.tree,
                       commit=self.commit, move=self.move)
    def read(self, sha, path):
        return self.revisions[sha][path]
    def tree(self, parent, entries):
        self.pending = dict(self.revisions[parent])
        self.pending.update({e["path"]:e["content"] for e in entries})
        return "tree"
    def commit(self, tree, parent, message):
        sha = format(len(self.revisions)+1, "040x")
        self.revisions[sha] = dict(self.pending)
        return sha
    def move(self, sha, expected):
        if self.reject or self.current != expected:
            return False
        self.current = sha
        return True
    def resolve(self, request, expected=None):
        return resolve_for_mj(request, expected_head=expected or self.current, **self.kw)
    def test_roundtrip(self):
        req = dict(id="fixture-public", action="check", threshold=50, secret=False)
        private = dict(req, id="npc-fixture", secret=True)
        old = self.current
        with patch("engine.ledger.roll", return_value=42) as die:
            first = self.resolve(req)
            self.assertEqual(player_view(first)["roll"],42)
            self.assertEqual(first["saved"],self.current)
            with self.assertRaisesRegex(ValueError,"Stale"):
                self.resolve(req,old)
            self.assertEqual(player_view(self.resolve(req)),player_view(first))
            self.assertIsNone(player_view(self.resolve(private)))
            self.assertEqual(die.call_count,2)
        def apply(sha, docs, ledger, ops):
            updated = {k:v+"\nconsequence" for k,v in docs.items()}
            return None,prepare_application(req["id"],sha,docs,updated,ledger,ops)
        run_transaction(apply,**self.kw)
        self.assertTrue(json.loads(self.read(self.current,OPERATIONS_PATH))[req["id"]]["applied"])
        self.assertEqual(len(json.loads(self.read(self.current,LEDGER_PATH))),2)
        with self.assertRaises(ValueError):
            run_transaction(apply,**self.kw)
    def test_rejected_publication(self):
        old = self.current
        self.reject = True
        with patch("engine.ledger.roll",return_value=42):
            with self.assertRaisesRegex(RuntimeError,"Publication"):
                self.resolve(dict(id="fixture",action="check",threshold=50,secret=False))
        self.assertEqual(self.current,old)
        self.assertEqual(self.read(old,LEDGER_PATH),"[]")
