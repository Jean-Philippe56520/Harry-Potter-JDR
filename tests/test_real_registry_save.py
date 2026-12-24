import unittest
import json
from pathlib import Path
from engine.mj_context import load_mj_context
from engine.npc_registry import synchronize_registry_save, MANIFEST_PATH
from engine.save import Save
from engine.persistence import PATHS

class RealRegistrySaveTests(unittest.TestCase):
    def test_real_registry_and_next_revision(self):
        root = Path(__file__).resolve().parents[1]
        sha = "a" * 40
        def read(path, ref):
            return (root / path).read_bytes().decode("utf-8")
        ctx = load_mj_context(sha, read)
        manifest = json.loads(read(MANIFEST_PATH, sha))
        self.assertEqual(len(ctx["npc_registry"].public_identities()), len(manifest["ids"]))
        docs = dict(ctx["documents"])
        old = ctx["revision"]
        docs[PATHS[0]] = docs[PATHS[0]].replace(f"révision de continuité {old}", f"révision de continuité {old+1}", 1)
        docs[PATHS[1]] += "\nFixture only\n"
        docs[PATHS[2]] += "\nFixture only\n"
        tx = synchronize_registry_save(Save("fixture", sha, docs), read)
        def prospective(path, ref):
            return tx.files[path] if path in tx.files else read(path, ref)
        self.assertEqual(load_mj_context(sha, prospective)["revision"], old+1)
        self.assertEqual(json.loads(tx.files[MANIFEST_PATH])["revision"], old+1)
        self.assertEqual(load_mj_context(sha, read)["revision"], old)
