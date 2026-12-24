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
    eligible.sort(key=lambda pair:(pair[0], not (pair[1].requires_player or (pair[1].important_roll and fougue > 0)), pair[1].id))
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
                               "activity":item["activity"],"status":item["status"],
                               "learning_tracks":list(item.get("learning_tracks", []))})
        day += timedelta(days=1)
    return sorted(result,key=lambda item:(item["start"],item["id"]))


def campaign_window(state, start, end, *, confirmed_events=(), calendar=None):
    """Read-only candidate planning; unresolved dates and conditions stay pending."""
    schedule = state["schedule"]
    routine = recurring_windows(schedule["recurring"], start, end)
    events = list(confirmed_events)
    pending = []
    for item in routine:
        if item["status"] == "habitual_adjustable":
            events.append(Event(item["id"], item["start"], "learning" if item.get("learning_tracks") else "routine", requires_player=True))
        else:
            pending.append(item)
    for index, item in enumerate(schedule["deadlines"]):
        if item.get("date") and item.get("time") and item["status"] == "planned":
            events.append(Event(f"deadline-{index}", item["date"]+"T"+item["time"],
                                "deadline", requires_player=True))
        else:
            pending.append(item)
    pending.extend(school_participation(state))
    pending.extend(reference_windows(state, calendar, start, end))
    planned, stop = plan_window(start, end, events, fougue=state["lucius"]["fougue"])
    return {"planned": planned, "stop": stop, "pending": pending,
            "routine": routine, "learning": learning_opportunities(routine, end)}


def reference_windows(state, calendar, start, end):
    """Expose overlapping date-only references; never invent times or closures."""
    lower, upper = datetime.fromisoformat(start).date(), datetime.fromisoformat(end).date()
    if upper < lower:
        raise ValueError("Reversed date window")
    result = []
    def add(kind, identity, dates, status):
        first, last = map(lambda value: datetime.fromisoformat(value).date(), dates)
        if last < first:
            raise ValueError("Reversed reference window")
        if first <= upper and last >= lower:
            result.append({"kind":kind,"id":identity,"window":list(dates),"status":status})
    if calendar is not None:
        projection = calendar["projection_1983_1984"]
        if projection["status"] != "planning_only":
            raise ValueError("Unsupported calendar authority")
        for item in projection["experience"]:
            add("experience",f"xp-{item['week']}",item["window"],"requires_attested_closure")
        for name, dates in projection["holidays"].items():
            add("holiday",name,dates,"planning_only")
        add("exams","exams",projection["exams"],"planning_only")
    match = state.get("quidditch",{}).get("planned_first_match")
    if match:
        add("quidditch","first-match",[match["date"]]*2,
            "date_only_announced" if match["announced"] else "prepared_not_announced")
    return result


def school_participation(state):
    """Expose documented participation without inferring attendance."""
    from copy import deepcopy
    return deepcopy(state["schedule"].get("school_participation", []))


def learning_opportunities(routine, end):
    """Offer study slots, not completed hours or authorized learning rolls."""
    limit = datetime.fromisoformat(end)
    result = []
    for item in routine:
        if not item.get("learning_tracks"):
            continue
        begin = datetime.fromisoformat(item["start"])
        finish = min(datetime.fromisoformat(item["end"]), limit)
        result.append({"id": item["id"], "tracks": list(item["learning_tracks"]),
                       "available_minutes": int((finish-begin).total_seconds() // 60),
                       "status": item["status"], "requires_resolution": True})
    return result
