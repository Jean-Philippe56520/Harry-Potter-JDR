import unittest
import json
import hashlib
from engine.mj_context import load_mj_context, player_checkpoint, CONTEXT_PATHS, SCENARIOS
from engine.persistence import PATHS
from engine.save import LEDGER_PATH
from engine.complete_save import OPERATIONS_PATH

class MJContextTests(unittest.TestCase):
    def setUp(self):
        self.sha = "a" * 40
        self.files = dict.fromkeys((*PATHS, *CONTEXT_PATHS, *SCENARIOS.values()), "fixture")
        self.files[PATHS[0]] = "# Etat\n**STATUT : ACTIF — révision de continuité 40, consolidation.** scénario annuel 2"
        self.files[PATHS[2]] = "secret fixture"
        self.files["campaign/arbitration_decisions.json"] = json.dumps({"decisions": [{"id":"test","choice":"rule","status":"confirmed_not_applied"}], "deferred":[]})
        self.files["campaign/arbitration_implementation.json"] = json.dumps({"decisions":[{"id":"test","choice":"rule","implementation":"MJ"}]})
        self.files[LEDGER_PATH] = "[]"
        self.files[OPERATIONS_PATH] = "{}"
        raw = self.files[PATHS[0]].encode("utf-8")
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\x00" + raw).hexdigest()
        self.files["campaign/private/npc_registry_manifest.json"] = json.dumps({"revision": 40, "ids": ["test_npc"], "source_blobs": {PATHS[0]: blob}})
        self.files["campaign/private/npc_records/test_npc.json"] = json.dumps({"id": "test_npc", "name": "Test", "depth": "C", "active": {"fact": {"value": 1, "as_of": "1983-10-04", "source": {"path": PATHS[0], "quote": "# Etat"}}}})

    def read(self, path, sha):
        self.assertEqual(sha, self.sha)
        self.assertNotIn("candidate", path)
        return self.files[path]

    def test_pinned_context_and_public_allowlist(self):
        ctx = load_mj_context(self.sha, self.read)
        self.assertEqual(ctx["revision"], 40)
        self.assertEqual(ctx["arbitrations"]["decisions"]["test"]["choice"], "rule")
        self.assertFalse(ctx["arbitrations"]["activation"])
        self.assertEqual(ctx["npc_registry"].get("test_npc").current("fact"), 1)
        self.assertEqual(ctx["scenario"], SCENARIOS[2])
        self.assertEqual(ctx["documents"][PATHS[2]], "secret fixture")
        self.assertEqual(player_checkpoint(ctx), {"revision": 40, "sha": self.sha})

    def test_missing_source(self):
        self.files[CONTEXT_PATHS[-1]] = ""
        with self.assertRaises(ValueError):
            load_mj_context(self.sha, self.read)

    def test_non_active(self):
        self.files[PATHS[0]] = "# Etat\nCandidate"
        with self.assertRaises(ValueError):
            load_mj_context(self.sha, self.read)

    def test_missing_scenario(self):
        self.files[SCENARIOS[2]] = ""
        with self.assertRaises(ValueError):
            load_mj_context(self.sha, self.read)

    def test_registry_source_mismatch(self):
        self.files[PATHS[0]] += "\nchanged"
        with self.assertRaises(ValueError):
            load_mj_context(self.sha, self.read)

    def test_arbitration_mismatch(self):
        self.files["campaign/arbitration_implementation.json"] = '{"decisions":[]}'
        with self.assertRaises(ValueError):
            load_mj_context(self.sha, self.read)
