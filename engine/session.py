"""Session de resolution: persister avant narration, appliquer ensuite."""
from copy import deepcopy
from .ledger import Ledger
from .operations import resolve_once, mark_applied, validate_operations
from .complete_save import prepare_complete

def prepare_resolution(request, expected_head, documents, old_ledger, old_operations):
    validate_operations(old_operations)
    ledger = Ledger.load(old_ledger)
    operations = deepcopy(old_operations)
    result = resolve_once(request, ledger, operations)
    tx = prepare_complete(request["id"], expected_head, documents, documents,
                          old_ledger, ledger, old_operations, operations)
    return result, tx

def prepare_application(key, expected_head, previous, updated, old_ledger, old_operations):
    validate_operations(old_operations)
    operations = deepcopy(old_operations)
    mark_applied(key, operations)
    if previous == updated:
        raise ValueError("Aucune consequence documentee")
    ledger = Ledger.load(old_ledger)
    return prepare_complete(key, expected_head, previous, updated,
                            old_ledger, ledger, old_operations, operations)


def run_transaction(prepare, *, head, read, tree, commit, move):
    """Load one revision, prepare using existing mechanics, publish and verify."""
    from .campaign_snapshot import load_snapshot
    from .git_publish import publish
    sha, documents, ledger, operations = load_snapshot(head(), lambda path, ref: read(ref, path))
    result, tx = prepare(sha, documents, ledger, operations)
    if tx.expected_head != sha:
        raise ValueError("Transaction snapshot mismatch")
    saved = publish(tx, head=head, tree=tree, commit=commit, move=move, read=read)
    return result, saved
