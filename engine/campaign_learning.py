"""Learning gateway: reuse the existing resolution and application registers."""
from .session import prepare_resolution
from .timeline import campaign_window
from .fougue import authorize_decision

def learning_request(state, start, end, *, slot_id, track, minutes,
                     intelligence, penalty, prerequisites_confirmed,
                     attendance_confirmed, important_roll, accelerated=False, risky=False,
                     fougue_decision=None, fougue_authority=None):
    """Prepare a single attempt only after explicit GM validation of prerequisites."""
    if prerequisites_confirmed is not True or attendance_confirmed is not True:
        raise ValueError("Learning prerequisites or attendance not confirmed")
    if type(important_roll) is not bool:
        raise ValueError("Roll importance must be explicit")
    points = state["lucius"]["fougue"]
    spend = authorize_decision(points, important=important_roll,
        accelerated=accelerated, risky=risky, domain="learning",
        decision=fougue_decision, authority=fougue_authority)
    window = campaign_window(state, start, end)
    slots = [slot for slot in window["learning"] if slot["id"] == slot_id]
    if len(slots) != 1 or track not in slots[0]["tracks"]:
        raise ValueError("Unknown learning slot")
    slot = slots[0]
    if slot["status"] != "habitual_adjustable":
        raise ValueError("Unconfirmed learning slot")
    if type(minutes) is not int or not 0 < minutes <= slot["available_minutes"]:
        raise ValueError("Invalid study duration")
    if window["stop"] is None or window["stop"].id != slot_id:
        raise ValueError("Earlier stop must be resolved first")
    request = {"id": "learning-" + slot_id, "action": "learning",
            "learning": {"intelligence": intelligence, "penalty": penalty},
            "study": {"track": track, "minutes": minutes}}
    if fougue_decision is not None:
        request["fougue_decision"] = {"spend": spend, "authority": fougue_authority,
                                      "points": points}
    if spend:
        request.update(action="fougue", points=points)
    return request

def prepare_learning(state, start, end, expected_head, documents,
                     old_ledger, old_operations, **kwargs):
    request = learning_request(state, start, end, **kwargs)
    return prepare_resolution(request, expected_head, documents,
                              old_ledger, old_operations)


def prepare_learning_application(request, expected_head, previous, *,
                                 state_before, state_after, consequences,
                                 old_ledger, old_operations, private_consequences="",
                                 invert=None):
    """Prepare five-file save from a persisted attempt; never roll again.

    The GM supplies the exact state excerpt replacement after rule validation.
    Mechanical domain-specific effects remain subject to that validation.
    """
    import json
    from .operations import signature, validate_operations
    from .session import prepare_application
    from .persistence import PATHS
    from .ledger import Ledger
    from .progression import learning
    from dataclasses import asdict

    validate_operations(old_operations)
    key = request["id"]
    if request["action"] not in ("learning", "fougue") or not key.startswith("learning-"):
        raise ValueError("Not a learning operation")
    entry = old_operations.get(key)
    if entry is None or entry["signature"] != signature(request) or entry["applied"]:
        raise ValueError("Missing, mismatched or applied learning operation")
    rolls = [item for item in json.loads(Ledger.load(old_ledger).serialize())
             if item["id"] == key]
    if len(rolls) != 1:
        raise ValueError("Unique persisted roll required")
    raw = rolls[0]["result"]
    spent = request["action"] == "fougue"
    if spent:
        from .fougue import reverse_d100, FougueRoll, choose, validate
        points = request["points"]
        validate(points)
        if not points or request.get("fougue_decision", {}).get("spend") is not True:
            raise ValueError("Missing prior spending decision")
        attempt = FougueRoll(points-1, raw, reverse_d100(raw))
        if entry["result"] != asdict(attempt):
            raise ValueError("Fougue result mismatch")
        target = learning(**request["learning"], value=raw).threshold
        check, aggravated = choose(attempt, target, invert)
        result = asdict(check)
    else:
        if invert is not None:
            raise ValueError("Inversion requires prior spending")
        result = asdict(learning(**request["learning"], value=raw))
        if entry["result"] != result:
            raise ValueError("Learning result does not match persisted roll")
    if not all(isinstance(v, str) and v.strip()
               for v in (state_before, state_after, consequences)):
        raise ValueError("Explicit documented consequences required")
    if state_before == state_after or previous[PATHS[0]].count(state_before) != 1:
        raise ValueError("State excerpt missing, ambiguous or unchanged")
    updated = dict(previous)
    updated[PATHS[0]] = previous[PATHS[0]].replace(state_before, state_after, 1)
    if spent:
        import re
        def reserve(doc):
            values = re.findall(r"\bfougue\s*([0-5])/5\b", doc, re.IGNORECASE)
            if len(values) != 1:
                raise ValueError("Unique active reserve required")
            return int(values[0])
        if reserve(previous[PATHS[0]]) != points or reserve(updated[PATHS[0]]) != points-1:
            raise ValueError("Fougue reserve mismatch")
        consequences = (f"Fougue {points}/5 -> {points-1}/5; raw {raw}; "
                        f"invert {invert}; aggravated {aggravated}; " + consequences)
    note = (f"\n\n- {key} | {request['study']['track']} | "
            f"{request['study']['minutes']} min | d100 {result['roll']} / "
            f"{result['threshold']} | {result['outcome']} | {consequences}\n")
    if not isinstance(private_consequences, str):
        raise ValueError("Invalid private consequences")
    if rolls[0]["secret"]:
        raise ValueError("Secret learning requires private-only application")
    updated[PATHS[1]] += note
    updated[PATHS[2]] += note + (f"\n{private_consequences}\n" if private_consequences else "")
    return prepare_application(key, expected_head, previous, updated,
                               old_ledger, old_operations)


def prepare_study_hours(state, start, end, expected_head, previous, *,
                        slot_id, track, minutes, attendance_confirmed,
                        state_before, state_after, consequences,
                        old_ledger, old_operations, private_consequences=""):
    """Record GM-attested study without rolling or granting automatic mastery."""
    from copy import deepcopy
    from .operations import signature, validate_operations
    from .complete_save import prepare_complete
    from .persistence import PATHS
    from .ledger import Ledger
    validate_operations(old_operations)
    request = learning_request(state, start, end, slot_id=slot_id,
        track=track, minutes=minutes, intelligence=0, penalty=0,
        prerequisites_confirmed=True, attendance_confirmed=attendance_confirmed,
        important_roll=False)
    key = request["id"]
    if key in old_operations:
        raise ValueError("Study slot already recorded or resolved")
    if not all(isinstance(v, str) and v.strip()
               for v in (state_before, state_after, consequences)):
        raise ValueError("Explicit documented consequences required")
    if state_before == state_after or previous[PATHS[0]].count(state_before) != 1:
        raise ValueError("State excerpt missing, ambiguous or unchanged")
    updated = dict(previous)
    updated[PATHS[0]] = previous[PATHS[0]].replace(state_before, state_after, 1)
    note = f"\n\n- {key} | {track} | {minutes} min | no roll | {consequences}\n"
    if not isinstance(private_consequences, str):
        raise ValueError("Invalid private consequences")
    updated[PATHS[1]] += note
    updated[PATHS[2]] += note + (f"\n{private_consequences}\n" if private_consequences else "")
    operations = deepcopy(old_operations)
    operations[key] = {"signature": signature({"action":"study_hours",
        "id":key,"track":track,"minutes":minutes}),
        "result":{"minutes":minutes,"track":track},"applied":True}
    return prepare_complete(key, expected_head, previous, updated,
        old_ledger, Ledger.load(old_ledger), old_operations, operations)
