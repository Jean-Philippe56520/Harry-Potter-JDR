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
