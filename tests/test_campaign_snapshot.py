import unittest
from engine.campaign_snapshot import load_snapshot
from engine.persistence import PATHS
from engine.save import LEDGER_PATH
from engine.complete_save import OPERATIONS_PATH

class SnapshotTests(unittest.TestCase):
    def test_pinned_reads(self):
        sha="a"*40
        calls=[]
        files={**dict.fromkeys(PATHS,"fixture"),LEDGER_PATH:"[]",OPERATIONS_PATH:"{}"}
        def read(path, ref):
            calls.append((path,ref))
            return files[path]
        self.assertEqual(load_snapshot(sha,read),(sha,dict.fromkeys(PATHS,"fixture"),"[]",{}))
        self.assertEqual(calls,[(path,sha) for path in files])
        with self.assertRaises(ValueError):
            load_snapshot("main",read)
        files[PATHS[0]]=""
        with self.assertRaises(ValueError):
            load_snapshot(sha,read)

    def test_snapshot_progression_blocks_unattested(self):
        from unittest.mock import patch
        from engine.campaign_progression import prepare_snapshot_progression, prepare_snapshot_npc
        files={**dict.fromkeys(PATHS,"fixture"),LEDGER_PATH:"[]",OPERATIONS_PATH:"{}"}
        sha="a"*40
        def read(path, ref):
            self.assertEqual(ref,sha)
            return files[path]
        args=dict(records=[],as_of="1983-10-04",period="school-1983-p1",evidence=[])
        with patch("engine.ledger.roll",side_effect=AssertionError("premature roll")):
            with self.assertRaises(ValueError):
                prepare_snapshot_progression({"action":"experience","id":"fixture"},sha,read,**args)
            with self.assertRaises(ValueError):
                prepare_snapshot_npc(sha,read,**args)
