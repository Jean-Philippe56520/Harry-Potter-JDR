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
    if key+"-fougue" in old_operations and not old_operations[key+"-fougue"]["applied"]:
        raise ValueError("Pending fougue reroll must be applied atomically")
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
    if "STATUT : ACTIF" in documents["campaign/05_ETAT_ACTUEL.md"]:
        from .npc_registry import synchronize_registry_save
        tx = synchronize_registry_save(tx, lambda path, ref: read(ref, path))
    saved = publish(tx, head=head, tree=tree, commit=commit, move=move, read=read)
    return result, saved


def prepare_general_fougue(request, expected_head, documents, old_ledger, old_operations):
    """Public, explicitly authorized spending; reuse the persisted resolution."""
    import re
    from .fougue import authorize_decision
    from .persistence import PATHS
    from .operations import signature
    validate_operations(old_operations)
    if request["action"] != "fougue" or request.get("secret") is not False:
        raise ValueError("Public ordinary fougue required")
    if type(request["threshold"]) is not int:
        raise ValueError("Invalid threshold")
    if "spend" in request and "decision" in request and request["spend"] is not request["decision"]:
        raise ValueError("Conflicting fougue decisions")
    points = request["points"]
    if not authorize_decision(points, important=True,
                              decision=request.get("spend", request.get("decision")), authority=request.get("authority")):
        raise ValueError("Explicit spending required")
    key = request["id"]
    if not key or key.startswith("learning-"):
        raise ValueError("Invalid fougue operation identity")
    existing = old_operations.get(key)
    if existing is not None:
        if existing["signature"] != signature(request) or existing["applied"]:
            raise ValueError("Mismatched or applied fougue operation")
    values = re.findall(r"\bfougue\s*([0-5])/5\b", documents[PATHS[0]], re.IGNORECASE)
    if len(values) != 1 or int(values[0]) != points:
        raise ValueError("Active reserve mismatch")
    if any(not entry["applied"] for k, entry in old_operations.items() if k != key):
        raise ValueError("Resolve pending operation first")
    return prepare_resolution(request, expected_head, documents, old_ledger, old_operations)


def prepare_general_fougue_application(request, expected_head, previous, *,
                                       state_before, state_after, consequences,
                                       old_ledger, old_operations, invert,
                                       private_consequences=""):
    import json
    import re
    from dataclasses import asdict
    from .fougue import FougueRoll, reverse_d100, choose, validate
    from .operations import signature
    from .persistence import PATHS
    validate_operations(old_operations)
    key = request["id"]
    entry = old_operations.get(key)
    if "spend" in request and "decision" in request and request["spend"] is not request["decision"]:
        raise ValueError("Conflicting fougue decisions")
    if (request["action"] != "fougue" or request.get("secret") is not False
            or not key or key.startswith("learning-") or entry is None
            or entry["signature"] != signature(request) or entry["applied"]
            or request.get("spend", request.get("decision")) is not True or request.get("authority") != "player"):
        raise ValueError("Invalid pending public fougue operation")
    points = request["points"]
    validate(points)
    if not points or type(request["threshold"]) is not int:
        raise ValueError("Invalid fougue parameters")
    rolls = [e for e in json.loads(Ledger.load(old_ledger).serialize()) if e["id"] == key]
    if len(rolls) != 1 or rolls[0]["secret"] or rolls[0]["sides"] != 100:
        raise ValueError("Unique public d100 required")
    raw = rolls[0]["result"]
    attempt = FougueRoll(points-1, raw, reverse_d100(raw))
    if entry["result"] != asdict(attempt):
        raise ValueError("Persisted fougue mismatch")
    result, aggravated = choose(attempt, request["threshold"], invert)
    if not all(isinstance(v, str) and v.strip() for v in
               (state_before, state_after, consequences)) or not isinstance(private_consequences, str):
        raise ValueError("Explicit consequences required")
    if state_before == state_after or previous[PATHS[0]].count(state_before) != 1:
        raise ValueError("Ambiguous state change")
    updated = dict(previous)
    updated[PATHS[0]] = previous[PATHS[0]].replace(state_before, state_after, 1)
    def reserve(doc):
        values = re.findall(r"\bfougue\s*([0-5])/5\b", doc, re.IGNORECASE)
        if len(values) != 1:
            raise ValueError("Unique reserve required")
        return int(values[0])
    if reserve(previous[PATHS[0]]) != points or reserve(updated[PATHS[0]]) != points-1:
        raise ValueError("Fougue reserve mismatch")
    note = (f"\n\n- {key} | Fougue {points}/5 -> {points-1}/5; "
            f"raw {raw}; invert {invert}; d100 {result.roll}/{result.threshold}; "
            f"{result.outcome}; aggravated {aggravated} | {consequences}\n")
    updated[PATHS[1]] += note
    updated[PATHS[2]] += note + ("\n"+private_consequences+"\n" if private_consequences else "")
    return asdict(result), prepare_application(key, expected_head, previous, updated,
                                               old_ledger, old_operations)
