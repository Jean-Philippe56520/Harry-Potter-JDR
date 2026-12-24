import json
import unittest
from unittest.mock import patch
from engine.npc_registry import NPCRegistry
from engine.npc_initiatives import Initiative
from engine.npc_resolution import prepare_npc_resolution
from engine.persistence import PATHS
from engine.complete_save import OPERATIONS_PATH

class NPCResolutionTests(unittest.TestCase):
    def setUp(self):
        self.registry = NPCRegistry()
        actor = self.registry.register("actor", "Test", "B")
        actor.establish("available", True, as_of="1983-10-04", source="fixture")
        self.now = "1983-10-04T12:00"
        self.item = Initiative("test", "actor", "fixture", self.now)
        self.req = {"id":"npc-test","action":"check","threshold":50,"secret":True}
        self.args = dict(now=self.now, completed=[], cleared_obstacles=[],
                         expected_head="a"*40, documents=dict.fromkeys(PATHS,"old"),
                         old_ledger="[]", old_operations={})

    def test_replay(self):
        with patch("engine.ledger.roll", return_value=42) as die:
            result, tx = prepare_npc_resolution(self.item,self.registry,self.req,**self.args)
            self.args["old_operations"] = json.loads(tx.files[OPERATIONS_PATH])
            self.args["old_ledger"] = next(v for k,v in tx.files.items() if k.endswith("/rolls.json"))
            again, _ = prepare_npc_resolution(self.item,self.registry,self.req,**self.args)
            self.assertEqual(result,again)
            die.assert_called_once_with(100)
            self.assertTrue(json.loads(self.args["old_ledger"])[0]["secret"])

    def test_blocked(self):
        with patch("engine.ledger.roll") as die:
            for item, req in [
                (Initiative("test","actor","fixture",self.now,requires_player=True),self.req),
                (Initiative("test","actor","fixture","1983-10-05T12:00"),self.req),
                (self.item,dict(self.req,secret=False)),
                (self.item,dict(self.req,id="other")),
            ]:
                with self.assertRaises(ValueError):
                    prepare_npc_resolution(item,self.registry,req,**self.args)
            die.assert_not_called()

    def test_pinned_resolution(self):
        from engine.npc_resolution import prepare_snapshot_npc_resolution
        from engine.save import LEDGER_PATH
        sha="a"*40
        files={**dict.fromkeys(PATHS,"old"),LEDGER_PATH:"[]",OPERATIONS_PATH:"{}"}
        calls=[]
        def read(path, ref):
            calls.append((path,ref))
            return files[path]
        args=dict(sha=sha,read=read,now=self.now,completed=[],cleared_obstacles=[])
        with patch("engine.ledger.roll",return_value=42) as die:
            result,tx=prepare_snapshot_npc_resolution(self.item,self.registry,self.req,**args)
            self.assertEqual(tx.expected_head,sha)
            self.assertEqual(calls,[(path,sha) for path in files])
            files.update(tx.files)
            again,_=prepare_snapshot_npc_resolution(self.item,self.registry,self.req,**args)
            self.assertEqual(result,again)
            die.assert_called_once_with(100)

    def test_active_actor_pinned(self):
        from dataclasses import asdict
        from engine.npc_resolution import prepare_active_npc_resolution
        from engine.save import LEDGER_PATH
        sha="a"*40
        path="campaign/private/npc_records/actor.json"
        files={**dict.fromkeys(PATHS,"old"),LEDGER_PATH:"[]",OPERATIONS_PATH:"{}",path:json.dumps(asdict(self.registry.get("actor")))}
        def read(p, ref):
            self.assertEqual(ref,sha)
            return files[p]
        args=dict(sha=sha,read=read,now=self.now,completed=[],cleared_obstacles=[])
        with patch("engine.ledger.roll",return_value=42) as die:
            result,tx=prepare_active_npc_resolution(self.item,self.req,**args)
            self.assertEqual(tx.expected_head,sha)
            die.assert_called_once_with(100)
        files[path]=json.dumps({**asdict(self.registry.get("actor")),"id":"wrong"})
        with patch("engine.ledger.roll") as die:
            with self.assertRaises(ValueError):
                prepare_active_npc_resolution(self.item,self.req,**args)
            die.assert_not_called()
