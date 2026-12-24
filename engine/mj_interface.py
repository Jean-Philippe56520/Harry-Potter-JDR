"""Trusted MJ adapter: persist mechanical results before returning a player view."""
from .session import run_transaction, prepare_resolution

# Only these simple player mechanics have a public projection.
PUBLIC_ACTIONS = frozenset({"roll", "check", "spell", "innate", "silent",
                            "purchase_quote", "potion_check"})

def resolve_for_mj(request, *, expected_head, head, read, tree, commit, move):
    """Trusted caller only. The returned MJ envelope is never player output."""
    if type(request.get("secret")) is not bool:
        raise ValueError("Explicit visibility required")
    if request["action"] not in PUBLIC_ACTIONS and not request["secret"]:
        raise ValueError("Private or specialized action required")
    if request["id"].startswith("npc-") and not request["secret"]:
        raise ValueError("NPC resolution must remain private")
    def prepare(sha, documents, ledger, operations):
        if sha != expected_head:
            raise ValueError("Stale MJ context")
        return prepare_resolution(request, sha, documents, ledger, operations)
    result, saved = run_transaction(prepare, head=head, read=read, tree=tree,
                                    commit=commit, move=move)
    return {"mj_result": result, "saved": saved,
            "player_result": None if request["secret"] else result}

def player_view(envelope):
    """Never expose the transaction, ledger, request or private result."""
    return envelope["player_result"]
