"""Fougue ordinaire, Geek-It v1.12, sections 8.1-8.3.
Les variantes combat, initiative et poursuite sont distinctes.
"""
from dataclasses import dataclass
from .dice import d100
from .checks import resolve, Check

def validate(points: int) -> None:
    if type(points) is not int or not 0 <= points <= 5:
        raise ValueError("Reserve de fougue invalide")

def reverse_d100(value: int) -> int:
    if type(value) is not int or not 1 <= value <= 100:
        raise ValueError("d100 invalide")
    n = value % 100
    return (n % 10 * 10 + n // 10) or 100

@dataclass(frozen=True)
class FougueRoll:
    remaining: int
    original: int
    reversed: int

def spend_and_roll(points: int) -> FougueRoll:
    validate(points)
    if points == 0:
        raise ValueError("Fougue insuffisante")
    remaining = points - 1
    value = d100()
    return FougueRoll(remaining, value, reverse_d100(value))

def choose(attempt: FougueRoll, threshold: int, invert: bool) -> tuple[Check, bool]:
    if type(invert) is not bool:
        raise ValueError("Choix explicite requis")
    result = resolve(threshold, attempt.reversed if invert else attempt.original)
    return result, result.outcome in ("failure", "fumble")

def award(points: int, *, critical: bool, passionate: bool, combat: bool) -> int:
    validate(points)
    return min(5, points + int(critical and passionate and not combat))


def scenario_start_reserve(points, *, closure, start, documents, as_of):
    """A7: reset only at an attested start following an actual annual closure."""
    from datetime import date
    from .periods import verify_documentary_sources
    validate(points)
    if closure.get("kind") != "annual" or closure.get("closed") is not True:
        raise ValueError("Annual scenario not closed")
    if start.get("kind") != "scenario_start" or start.get("started") is not True:
        raise ValueError("Next scenario not started")
    year = closure["school_year"]
    if type(year) is not int or start.get("school_year") != year + 1:
        raise ValueError("Invalid next scenario identity")
    if not date.fromisoformat(closure["date"]) <= date.fromisoformat(start["date"]) <= date.fromisoformat(as_of):
        raise ValueError("Invalid scenario chronology")
    verify_documentary_sources([closure, start], documents)
    return 1


def prepare_scenario_reset(points, *, closure, start, as_of, expected_head,
                           documents, updated_documents, old_ledger, old_operations):
    """Prepare a unique, atomic scenario-start reserve reset."""
    from copy import deepcopy
    from .operations import signature, validate_operations
    from .complete_save import prepare_complete
    from .ledger import Ledger
    validate_operations(old_operations)
    result = scenario_start_reserve(points, closure=closure, start=start,
                                    documents=documents, as_of=as_of)
    key = "scenario-fougue-" + str(start["school_year"])
    if key in old_operations:
        raise ValueError("Scenario reserve already reset")
    if updated_documents == documents:
        raise ValueError("Scenario reset must update campaign documents")
    import re
    from .persistence import PATHS
    def reserve(text):
        values = re.findall(r"\bfougue\s*([0-5])/5\b", text, flags=re.IGNORECASE)
        if len(values) != 1:
            raise ValueError("Unique active reserve required")
        return int(values[0])
    if reserve(documents[PATHS[0]]) != points or reserve(updated_documents[PATHS[0]]) != result:
        raise ValueError("Active reserve does not match scenario reset")
    operations = deepcopy(old_operations)
    operations[key] = {"signature": signature({"closure":closure,"start":start,"points":points}),
                       "result":{"fougue":result},"applied":True}
    return result, prepare_complete(key, expected_head, documents, updated_documents,
                                    old_ledger, Ledger.load(old_ledger), old_operations, operations)


def authorize_decision(points, *, important, accelerated=False, risky=False,
                       domain="other", decision=None, authority=None):
    """A6: validate a declared decision before any roll; never spend automatically."""
    validate(points)
    if any(type(v) is not bool for v in (important, accelerated, risky)):
        raise ValueError("Explicit roll context required")
    if decision is None:
        if points and (important or risky):
            raise ValueError("Stop before important roll: fougue decision required")
        return False
    if type(decision) is not bool:
        raise ValueError("Explicit fougue decision required")
    if authority == "mj":
        if not (points >= 4 and accelerated and important and not risky
                and domain in ("learning", "research")):
            raise ValueError("Delegation not authorized")
    elif authority != "player":
        raise ValueError("Fougue authority required")
    if decision and not points:
        raise ValueError("Fougue insuffisante")
    return decision
