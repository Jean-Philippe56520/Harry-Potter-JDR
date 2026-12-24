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


def prepare_attested_progression(request, expected_head, documents, old_ledger,
                                 old_operations, *, records, as_of, period, evidence):
    from .periods import load_attested_periods, verify_documentary_sources
    verify_documentary_sources(records, documents)
    calendar = load_attested_periods(records, as_of)
    return prepare_campaign_progression(request, expected_head, documents, old_ledger,
                                        old_operations, calendar=calendar, as_of=as_of,
                                        period=period, evidence=evidence)


def prepare_attested_npc(expected_head, documents, old_ledger, old_operations,
                         *, records, as_of, period, evidence, **kwargs):
    from .periods import load_attested_periods, verify_documentary_sources
    verify_documentary_sources(records, documents)
    return prepare_calendar_resolution(expected_head, documents, old_ledger, old_operations,
                                       calendar=load_attested_periods(records, as_of),
                                       as_of=as_of, period=period, evidence=evidence, **kwargs)


def prepare_snapshot_progression(request, sha, read, **kwargs):
    """Prepare a player progression from a pinned campaign snapshot."""
    from .campaign_snapshot import load_snapshot
    return prepare_attested_progression(request, *load_snapshot(sha, read), **kwargs)


def prepare_snapshot_npc(sha, read, **kwargs):
    """Prepare an NPC progression from the same pinned transaction inputs."""
    from .campaign_snapshot import load_snapshot
    return prepare_attested_npc(*load_snapshot(sha, read), **kwargs)
