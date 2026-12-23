"""A7: prepare school transitions without changing campaign state."""
from copy import deepcopy

def plan_transition(records, *, closed, decisions):
    if closed is not True:
        raise ValueError("School year not closed")
    if set(decisions) != set(records):
        raise ValueError("Explicit decision required for each known student")
    result = {}
    for key, record in records.items():
        year = record.get("school_year")
        if type(year) is not int or not 1 <= year <= 7:
            raise ValueError("Unknown or invalid school year")
        decision = decisions[key]
        item = deepcopy(record)
        if decision == "promote" and year < 7:
            item["school_year"] = year + 1
        elif decision == "graduate" and year == 7:
            item["school_year"] = None
            item["school_status"] = "former_student"
        elif decision == "leave":
            item["school_year"] = None
            item["school_status"] = "departed"
        elif decision != "retain":
            raise ValueError("Invalid school transition")
        result[key] = item
    return result
