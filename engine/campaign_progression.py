"""Campaign-only progression gateway; mechanical CLI is not a campaign authority."""
from .periods import validate_period
from .session import prepare_resolution
from .npc_progression import prepare_calendar_resolution

def prepare_campaign_progression(request, expected_head, documents, old_ledger,
                                 old_operations, *, calendar, as_of, period, evidence):
    """Use a verified calendar snapshot supplied by the campaign loader."""
    if request["action"] not in ("experience", "school_period"):
        raise ValueError("Not a period progression")
    validate_period(period, calendar, as_of, evidence)
    if request["action"] == "experience":
        if request.get("eligible") is not True:
            raise ValueError("Experience not eligible")
    return prepare_resolution(request, expected_head, documents, old_ledger, old_operations)

def prepare_campaign_npc(*args, **kwargs):
    return prepare_calendar_resolution(*args, **kwargs)
