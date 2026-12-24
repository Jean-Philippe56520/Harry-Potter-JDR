"""Transactional initiative reroll using the existing CLI mechanic."""
import json
from copy import deepcopy
from dataclasses import asdict
from .campaign_fougue import reserve
from .duel import initiative
from .fougue import authorize_decision
from .ledger import Ledger
from .operations import signature, mark_applied, validate_operations
from .session import prepare_resolution
from .complete_save import prepare_complete
from .persistence import PATHS

def _validate(original, request, documents, ledger, operations):
    validate_operations(operations)
    key = original["id"]
    entry = operations.get(key)
    if original["action"] != "initiative" or original.get("secret") is not False or not entry or entry["applied"] or entry["signature"] != signature(original):
        raise ValueError("Pending public initiative required")
    rolls = {e["id"]: e for e in json.loads(Ledger.load(ledger).serialize())}
    die = rolls.get(key)
    if not die or die["secret"] or die["sides"] != 6:
        raise ValueError("Original public d6 required")
    previous = asdict(initiative(**original["initiative"], value=die["result"]))
    if entry["result"] != previous:
        raise ValueError("Original initiative mismatch")
    points = reserve(documents[PATHS[0]])
    if (request["id"] != key+"-fougue" or request["action"] != "initiative_fougue"
        or request.get("secret") is not False or request["previous"] != previous
        or request["points"] != points or not authorize_decision(points, important=True,
            decision=request.get("spend"), authority=request.get("authority"))):
        raise ValueError("Invalid initiative spending")
    if any(not e["applied"] for k,e in operations.items() if k not in (key,request["id"])):
        raise ValueError("Other pending operation")
    return rolls

def prepare_initiative_fougue(original, request, expected_head, documents, ledger, operations):
    _validate(original, request, documents, ledger, operations)
    return prepare_resolution(request, expected_head, documents, ledger, operations)

def apply_initiative_fougue(original, request, expected_head, documents, ledger, operations,
                            *, state_before, state_after, consequences, private_consequences=""):
    rolls = _validate(original, request, documents, ledger, operations)
    key = request["id"]
    entry = operations.get(key)
    die = rolls.get(key)
    if not entry or entry["applied"] or entry["signature"] != signature(request) or not die or die["secret"] or die["sides"] != 6:
        raise ValueError("Pending reroll required")
    previous = request["previous"]
    points = request["points"]
    result = {"initiative": {"priority": previous["priority"],
        "score": previous["score"]-previous["die"]+die["result"]+2,
        "die": die["result"]}, "remaining": points-1}
    if entry["result"] != result:
        raise ValueError("Reroll mismatch")
    if not all(isinstance(v,str) and v.strip() for v in (state_before,state_after,consequences)) or not isinstance(private_consequences,str):
        raise ValueError("Explicit consequences required")
    if documents[PATHS[0]].count(state_before) != 1:
        raise ValueError("Ambiguous state change")
    updated = dict(documents)
    updated[PATHS[0]] = updated[PATHS[0]].replace(state_before,state_after,1)
    if reserve(updated[PATHS[0]]) != points-1:
        raise ValueError("Reserve mismatch")
    note = f"\n\n- {key} | Initiative {previous} -> {result['initiative']} | Fougue {points}/5 -> {points-1}/5 | {consequences}\n"
    updated[PATHS[1]] += note
    updated[PATHS[2]] += note + ("\n"+private_consequences+"\n" if private_consequences else "")
    applied = deepcopy(operations)
    mark_applied(original["id"], applied)
    mark_applied(key, applied)
    return result, prepare_complete(key,expected_head,documents,updated,ledger,Ledger.load(ledger),operations,applied)
