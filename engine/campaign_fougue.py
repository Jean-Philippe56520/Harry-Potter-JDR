"""Transactional gateway for public, ordinary d100 fougue checks."""
import re
from dataclasses import asdict
from .fougue import authorize_decision, FougueRoll, choose, reverse_d100
from .persistence import PATHS
from .session import prepare_resolution, prepare_application
from .operations import signature

def reserve(document):
    values = re.findall(r"\bfougue\s*([0-5])/5\b", document, re.IGNORECASE)
    if len(values) != 1:
        raise ValueError("Unique active reserve required")
    return int(values[0])

def prepare_fougue(request, expected_head, documents, old_ledger, old_operations):
    if request["action"] != "fougue" or request.get("secret") is not False:
        raise ValueError("Public d100 fougue required")
    points = reserve(documents[PATHS[0]])
    if request["points"] != points or not authorize_decision(
        points, important=request["important"], risky=request["risky"],
        decision=request["decision"], authority=request["authority"]):
        raise ValueError("Prior spending authorization required")
    if type(request["threshold"]) is not int:
        raise ValueError("Explicit threshold required")
    return prepare_resolution(request, expected_head, documents, old_ledger, old_operations)

def apply_fougue(request, expected_head, previous, old_ledger, old_operations,
                 *, invert, state_before, state_after, consequences):
    key = request["id"]
    entry = old_operations.get(key)
    if (request["action"] != "fougue" or request.get("secret") is not False
        or entry is None or entry["applied"] or entry["signature"] != signature(request)):
        raise ValueError("Missing, mismatched or applied fougue operation")
    points = reserve(previous[PATHS[0]])
    attempt = FougueRoll(**entry["result"])
    if points != request["points"] or attempt.remaining != points-1 or attempt.reversed != reverse_d100(attempt.original):
        raise ValueError("Fougue reserve or result mismatch")
    result, aggravated = choose(attempt, request["threshold"], invert)
    if not all(isinstance(v,str) and v.strip() for v in (state_before,state_after,consequences)):
        raise ValueError("Explicit consequences required")
    if previous[PATHS[0]].count(state_before) != 1:
        raise ValueError("Unique state excerpt required")
    updated = dict(previous)
    updated[PATHS[0]] = previous[PATHS[0]].replace(state_before,state_after,1)
    if reserve(updated[PATHS[0]]) != points-1:
        raise ValueError("Fougue consumption mismatch")
    note = f"\n\n- {key} | Fougue {points}/5 -> {points-1}/5 | raw {attempt.original} | invert {invert} | {asdict(result)} | aggravated {aggravated} | {consequences}\n"
    updated[PATHS[1]] += note
    updated[PATHS[2]] += note
    return result, prepare_application(key, expected_head, previous, updated, old_ledger, old_operations)
