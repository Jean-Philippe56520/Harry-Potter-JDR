"""Learning gateway: reuse the existing resolution and application registers."""
from .session import prepare_resolution
from .timeline import campaign_window
from .fougue import validate

def learning_request(state, start, end, *, slot_id, track, minutes,
                     intelligence, penalty, prerequisites_confirmed,
                     attendance_confirmed, important_roll):
    """Prepare a single attempt only after explicit GM validation of prerequisites."""
    if prerequisites_confirmed is not True or attendance_confirmed is not True:
        raise ValueError("Learning prerequisites or attendance not confirmed")
    if type(important_roll) is not bool:
        raise ValueError("Roll importance must be explicit")
    points = state["lucius"]["fougue"]
    validate(points)
    if important_roll and points:
        raise ValueError("Stop before important roll: fougue decision required")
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
    return {"id": "learning-" + slot_id, "action": "learning",
            "learning": {"intelligence": intelligence, "penalty": penalty},
            "study": {"track": track, "minutes": minutes}}

def prepare_learning(state, start, end, expected_head, documents,
                     old_ledger, old_operations, **kwargs):
    request = learning_request(state, start, end, **kwargs)
    return prepare_resolution(request, expected_head, documents,
                              old_ledger, old_operations)
