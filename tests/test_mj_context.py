import unittest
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
        self.files[LEDGER_PATH] = "[]"
        self.files[OPERATIONS_PATH] = "{}"

    def read(self, path, sha):
        self.assertEqual(sha, self.sha)
        self.assertNotIn("candidate", path)
        return self.files[path]

    def test_pinned_context_and_public_allowlist(self):
        ctx = load_mj_context(self.sha, self.read)
        self.assertEqual(ctx["revision"], 40)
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
