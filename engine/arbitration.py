"""Review-only arbitration workflow; never applies game rules."""
from copy import deepcopy

def pending(cards, decisions):
    ids = {c["id"] for c in cards}
    if len(ids) != len(cards):
        raise ValueError("Duplicate card")
    done = {d["id"] for d in decisions}
    if len(done) != len(decisions) or not done <= ids:
        raise ValueError("Invalid decision ledger")
    return [deepcopy(c) for c in cards if c["id"] not in done]

def record(cards, decisions, card_id, choice, evidence, *, confirmed=False):
    if not confirmed:
        raise ValueError("Explicit confirmation required")
    if not isinstance(choice, str) or not choice.strip() or not isinstance(evidence, str) or not evidence.strip():
        raise ValueError("Choice and evidence required")
    if card_id not in {c["id"] for c in pending(cards, decisions)}:
        raise ValueError("Unknown or already decided card")
    return deepcopy(decisions) + [{"id": card_id, "choice": choice, "evidence": evidence, "status": "confirmed_not_applied"}]
