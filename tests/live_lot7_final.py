"""Live REST acceptance, exclusively on the disposable lot 5 branch."""
import os
from engine.github_transport import GitHubTransport
from engine.mj_context import load_mj_context, player_checkpoint
from engine.mj_interface import resolve_for_mj, player_view
from engine.session import run_transaction, prepare_application
from engine.persistence import PATHS

def main():
    assert os.environ["GITHUB_REF_NAME"] == "recette-finale-lot7"
    t = GitHubTransport(os.environ["GITHUB_REPOSITORY"], "recette-finale-lot7", os.environ["GH_TOKEN"])
    read = lambda path, sha: t.read(sha, path)
    ctx = load_mj_context(t.head(), read)
    assert ctx["revision"] == 40
    assert len(ctx["arbitrations"]["decisions"]) == 42
    assert not ctx["arbitrations"]["deferred"]
    assert len(ctx["npc_registry"].public_identities()) == 57
    assert set(player_checkpoint(ctx)) == {"revision", "sha"}
    req = dict(id="lot7-final-test-public", action="check", threshold=66, secret=False)
    private = dict(id="npc-lot7-final-test", action="check", threshold=50, secret=True)
    assert req["id"] not in ctx["operations"]
    def resolve(request):
        return resolve_for_mj(request, expected_head=t.head(), **t.callbacks())
    first = resolve(req)
    assert player_view(first) == player_view(resolve(req))
    assert player_view(resolve(private)) is None
    def apply(sha, docs, ledger, ops):
        updated = dict(docs)
        updated[PATHS[0]] = docs[PATHS[0]].replace("révision de continuité 40", "révision de continuité 41", 1) + "\n\nRECETTE NON CANONIQUE — test technique uniquement.\n"
        for path in PATHS[1:]:
            updated[path] += "\n\nRECETTE NON CANONIQUE — test technique uniquement.\n"
        return None, prepare_application(req["id"], sha, docs, updated, ledger, ops)
    run_transaction(apply, **t.callbacks())
    after = load_mj_context(t.head(), read)
    assert after["revision"] == 41
    assert after["operations"][req["id"]]["applied"]
    assert after["operations"][private["id"]]["applied"] is False
    assert len(after["ledger"]) >= len(ctx["ledger"])
    print("Lot 5: live bootstrap, public/private resolution, replay, atomic application and reload passed.")
if __name__ == "__main__":
    main()
