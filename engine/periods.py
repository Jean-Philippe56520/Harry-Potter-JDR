"""Validate experience against an explicitly sourced campaign calendar."""
from datetime import date

def validate_period(period_id, calendar, as_of, evidence):
    """Calendar entries use inclusive start/end dates; closure is explicit."""
    if period_id not in calendar:
        raise ValueError("Unknown period")
    entry = calendar[period_id]
    start, end, now = map(date.fromisoformat, (entry["start"], entry["end"], as_of))
    if start > end or not entry.get("source") or entry.get("closed") is not True or now < end:
        raise ValueError("Period not eligible")
    if not evidence:
        raise ValueError("Missing evidence")
    for item in evidence:
        day = date.fromisoformat(item["date"])
        if not start <= day <= end or item.get("success") is not True or not item.get("source"):
            raise ValueError("Evidence outside period or undocumented")
    return period_id


def week_bounds(anchor, week):
    """Project a numbered seven-day week from an explicit first-week anchor."""
    from datetime import timedelta
    if type(week) is not int or not 1 <= week <= 52:
        raise ValueError("Invalid school week")
    start = date.fromisoformat(anchor) + timedelta(days=7*(week-1))
    return start.isoformat(), (start+timedelta(days=6)).isoformat()


def project_experience_deadlines(anchor, reference, *, source):
    """Planning only: projected dates never establish actual period closure."""
    if not isinstance(source, str) or not source.strip():
        raise ValueError("Missing anchor provenance")
    if reference.get("experience_weeks") != [16, 31, 46]:
        raise ValueError("Unverified school reference")
    return [{"week": week, "window": week_bounds(anchor, week),
             "source": source, "closed": False}
            for week in reference["experience_weeks"]]


def load_attested_periods(records, as_of):
    """Load documented closures only; projections are never accepted as records."""
    import re
    now = date.fromisoformat(as_of)
    calendar = {}
    for entry in records:
        key = entry["id"]
        if not re.fullmatch(r"school-\d{4}-p[123]", key) or key in calendar:
            raise ValueError("Invalid or duplicate period identity")
        start, end = map(date.fromisoformat, (entry["start"], entry["end"]))
        if (entry.get("status") != "attested" or entry.get("closed") is not True
                or not entry.get("source") or not entry.get("closure_source")
                or not start <= end <= now):
            raise ValueError("Unattested closure")
        if any(start <= date.fromisoformat(x["end"]) and end >= date.fromisoformat(x["start"])
               for x in calendar.values()):
            raise ValueError("Overlapping periods")
        calendar[key] = dict(entry)
    return calendar


def verify_documentary_sources(records, documents):
    """Require exact documentary excerpts from the same trusted snapshot."""
    allowed = {"campaign/05_ETAT_ACTUEL.md", "campaign/06_JOURNAL.md",
               "campaign/09_CHRONIQUE_MJ.md"}
    for record in records:
        for field in ("source", "closure_source"):
            ref = record[field]
            if not isinstance(ref, dict):
                raise ValueError("Documentary reference required")
            path, quote = ref.get("path"), ref.get("quote")
            if (path not in allowed or not isinstance(quote, str)
                    or not quote.strip() or quote not in documents.get(path, "")):
                raise ValueError("Unverified documentary reference")
    return records
