"""Private NPC experience requests; reuse the transactional engine."""
from datetime import date
from hashlib import sha256
import json
from .operations import resolve_once

def resolve_period(*, npc_id, skill, period, closed, evidence, score, intelligence, cap, ledger, operations):
    if closed is not True:
        raise ValueError("Period not closed")
    if not all(isinstance(x, str) and x.strip() for x in (npc_id, skill, period)):
        raise ValueError("Missing identity")
    if not isinstance(evidence, list) or not evidence:
        raise ValueError("Documented success required")
    for item in evidence:
        if item.get("success") is not True or not item.get("source"):
            raise ValueError("Missing success provenance")
        date.fromisoformat(item["date"])
    identity = json.dumps([npc_id, skill, period], ensure_ascii=False)
    key = "npc-xp-" + sha256(identity.encode()).hexdigest()
    request = {"id": key, "action": "experience", "score": score,
               "intelligence": intelligence, "cap": cap, "eligible": True,
               "secret": True, "evidence": evidence}
    return key, resolve_once(request, ledger, operations)

def prepare_period_resolution(expected_head, documents, old_ledger, old_operations, **kwargs):
    from copy import deepcopy
    from .ledger import Ledger
    from .complete_save import prepare_complete
    ledger = Ledger.load(old_ledger)
    operations = deepcopy(old_operations)
    key, result = resolve_period(ledger=ledger, operations=operations, **kwargs)
    tx = prepare_complete(key, expected_head, documents, documents,
                          old_ledger, ledger, old_operations, operations)
    return key, result, tx

def prepare_period_application(key, expected_head, previous, updated, old_ledger, old_operations):
    from .session import prepare_application
    if not key.startswith("npc-xp-"):
        raise ValueError("Not an NPC experience operation")
    return prepare_application(key, expected_head, previous, updated, old_ledger, old_operations)

def updated_npc_skill(npc, skill, period, old_score, result, operations, *, as_of):
    """Prepare a private NPC copy; never mutate the original before publication."""
    from copy import deepcopy
    from .operations import validate_operations
    validate_operations(operations)
    identity = json.dumps([npc.id, skill, period], ensure_ascii=False)
    key = "npc-xp-" + sha256(identity.encode()).hexdigest()
    entry = operations[key]
    if entry["applied"] or entry["result"] != result:
        raise ValueError("Invalid or already applied experience")
    field = "skill:" + skill
    if npc.current(field) != old_score:
        raise ValueError("Stale NPC skill")
    if result['score'] - result['gain'] != old_score:
        raise ValueError('Experience baseline mismatch')
    updated = deepcopy(npc)
    updated.establish(field, result["score"], as_of=as_of, source=key)
    return updated

def prepare_skill_application(npc, skill, period, old_score, result, *, as_of,
                              expected_head, documents, old_ledger, old_operations):
    """Prepare the private record and operation marker in one Git transaction."""
    from dataclasses import asdict
    from types import MappingProxyType
    from .save import Save
    from .ledger import Ledger
    from .complete_save import prepare_complete
    from .operations import mark_applied
    from copy import deepcopy
    import re
    if not re.fullmatch(r"[A-Za-z0-9_-]+", npc.id):
        raise ValueError("Invalid NPC file identity")
    updated = updated_npc_skill(npc, skill, period, old_score, result,
                                old_operations, as_of=as_of)
    key = updated.active["skill:" + skill]["source"]
    operations = deepcopy(old_operations)
    mark_applied(key, operations)
    tx = prepare_complete(key, expected_head, documents, documents,
                          old_ledger, Ledger.load(old_ledger), old_operations, operations)
    path = "campaign/private/npc_records/" + npc.id + ".json"
    files = {**tx.files, path: json.dumps(asdict(updated), ensure_ascii=False,
                                         sort_keys=True, allow_nan=False)}
    return Save(tx.operation_id, tx.expected_head, MappingProxyType(files))


def prepare_calendar_resolution(expected_head, documents, old_ledger, old_operations, *, calendar, as_of, period, evidence, **kwargs):
    """Campaign entry point: validate sourced chronology before resolving any dice."""
    from .periods import validate_period
    validate_period(period, calendar, as_of, evidence)
    return prepare_period_resolution(expected_head, documents, old_ledger, old_operations,
                                     period=period, evidence=evidence, closed=True, **kwargs)
