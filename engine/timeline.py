"""Chronological planning only: never resolve or advance campaign state."""
from dataclasses import dataclass
from datetime import datetime, timedelta, time

@dataclass(frozen=True)
class Event:
    id: str
    at: str
    kind: str
    requires_player: bool = False
    important_roll: bool = False
    confirmed: bool = True

def plan_window(start, end, events, *, fougue):
    from .fougue import validate
    validate(fougue)
    lower, upper = datetime.fromisoformat(start), datetime.fromisoformat(end)
    if upper < lower:
        raise ValueError("Reversed time window")
    ids = set()
    eligible = []
    for event in events:
        if not event.id or event.id in ids:
            raise ValueError("Duplicate event identity")
        ids.add(event.id)
        instant = datetime.fromisoformat(event.at)
        if event.confirmed and lower <= instant <= upper:
            eligible.append((instant,event))
    eligible.sort(key=lambda pair:(pair[0],pair[1].id))
    planned = []
    for instant,event in eligible:
        if event.requires_player or (event.important_roll and fougue > 0):
            return planned,event
        planned.append(event)
    return planned,None

def recurring_windows(schedule, start, end):
    """Expand candidate timetable without declaring any activity completed."""
    lower, upper = datetime.fromisoformat(start), datetime.fromisoformat(end)
    if upper < lower:
        raise ValueError("Reversed time window")
    result = []
    day = lower.date()
    while day <= upper.date():
        for index, item in enumerate(schedule):
            if day.isoweekday() not in item["days"]:
                continue
            begin = datetime.combine(day,time.fromisoformat(item["start"]))
            finish = datetime.combine(day,time.fromisoformat(item["end"]))
            if finish <= begin:
                raise ValueError("Invalid activity duration")
            if lower <= begin <= upper:
                result.append({"id":f"routine-{day.isoformat()}-{index}",
                               "start":begin.isoformat(),"end":finish.isoformat(),
                               "activity":item["activity"],"status":item["status"]})
        day += timedelta(days=1)
    return sorted(result,key=lambda item:(item["start"],item["id"]))
