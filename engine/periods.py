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
