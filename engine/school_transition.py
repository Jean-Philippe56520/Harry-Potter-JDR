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


def plan_attested_transition(records, *, decisions, closure, documents, as_of):
    """Require an explicit annual closure reference before planning A7."""
    from datetime import date
    from .periods import verify_documentary_sources
    if closure.get("kind") != "annual" or closure.get("closed") is not True:
        raise ValueError("Annual closure not attested")
    if date.fromisoformat(closure["date"]) > date.fromisoformat(as_of):
        raise ValueError("Future annual closure")
    verify_documentary_sources([closure], documents)
    return plan_transition(records, closed=True, decisions=decisions)


def prepare_annual_transition(records, *, decisions, closure, as_of,
                              expected_head, documents, updated_documents,
                              old_ledger, old_operations):
    """Prepare a single annual transition and its application marker."""
    from .operations import signature, validate_operations
    from .complete_save import prepare_complete
    from .ledger import Ledger
    from datetime import date
    validate_operations(old_operations)
    year = closure["school_year"]
    if type(year) is not int or date.fromisoformat(closure["date"]).year != year + 1:
        raise ValueError("Invalid school year closure identity")
    key = "annual-transition-" + str(year)
    if key in old_operations:
        raise ValueError("Annual transition already recorded")
    result = plan_attested_transition(records, decisions=decisions, closure=closure,
                                      documents=documents, as_of=as_of)
    if updated_documents == documents:
        raise ValueError("Annual transition must update campaign documents")
    operations = deepcopy(old_operations)
    operations[key] = {"signature": signature({"closure":closure,"decisions":decisions}),
                       "result":result,"applied":True}
    return result, prepare_complete(key, expected_head, documents, updated_documents,
                                    old_ledger, Ledger.load(old_ledger), old_operations, operations)
