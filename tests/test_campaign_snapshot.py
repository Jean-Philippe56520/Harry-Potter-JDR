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
