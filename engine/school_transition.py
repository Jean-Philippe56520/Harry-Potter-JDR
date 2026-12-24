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
        if decision == "promote" and "attributes" in record:
            item.update(annual_growth(record["attributes"], completed_year=year, closed=closed))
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
                              old_ledger, old_operations, documented_removals=()):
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
    from .persistence import PATHS
    verify_transition_rosters(records, result, documents[PATHS[0]], updated_documents[PATHS[0]],
                              documented_removals=documented_removals)
    operations = deepcopy(old_operations)
    operations[key] = {"signature": signature({"closure":closure,"decisions":decisions,"documented_removals":sorted(documented_removals)}),
                       "result":result,"applied":True}
    return result, prepare_complete(key, expected_head, documents, updated_documents,
                                    old_ledger, Ledger.load(old_ledger), old_operations, operations)


def documented_school_years(text):
    """Extract known school years from the two active roster tables."""
    import re
    result = {}
    columns = None
    for line in text.splitlines():
        if not line.startswith("|"):
            columns = None
            continue
        cells = [x.strip() for x in line.strip("|").split("|")]
        if cells[:2] == ["Identité", "Année"]:
            columns = (0, 1)
            continue
        if cells[:4] == ["Maison", "Poste", "Élève", "Année"]:
            columns = (2, 3)
            continue
        if columns is None or len(cells) <= max(columns):
            continue
        name, year = (cells[i] for i in columns)
        match = re.fullmatch(r"([1-7])e", year)
        if not match:
            continue
        key = name.casefold()
        value = int(match.group(1))
        if key in result and result[key] != value:
            raise ValueError("Conflicting documented school years")
        result[key] = value
    return result


def verify_transition_rosters(records, result, before, after, *, documented_removals=()):
    """Cross-check known roster identities without inventing missing pupils."""
    old, new = documented_school_years(before), documented_school_years(after)
    names = [record["name"].casefold() for record in records.values()]
    if len(set(names)) != len(names) or not set(old) <= set(names):
        raise ValueError("Incomplete or duplicate roster identities")
    removals = set(documented_removals)
    missing = {record["name"].casefold() for key, record in records.items()
               if record["name"].casefold() in old
               and record["name"].casefold() not in new
               and result[key]["school_year"] is not None}
    if missing != removals:
        raise ValueError("Continuing roster omissions require explicit review")
    for key, record in records.items():
        name = record["name"].casefold()
        if name in old and old[name] != record["school_year"]:
            raise ValueError("Previous roster year mismatch")
        if name in new and new[name] != result[key]["school_year"]:
            raise ValueError("Updated roster year mismatch")
    return result


def annual_growth(attributes, *, completed_year, closed):
    """Geek-It 7.1 / 22.1.2: base attributes only, no healing or new rolls."""
    if closed is not True or type(completed_year) is not int or not 1 <= completed_year <= 7:
        raise ValueError("Attested completed year required")
    if set(attributes) != {"FOR","CON","TAI","INT","POU","PER","APP","DEX"} or any(
            type(v) is not int or v < 1 for v in attributes.values()):
        raise ValueError("Complete base attributes required")
    updated = dict(attributes)
    if completed_year <= 5:
        for key in ("FOR","CON","TAI"):
            updated[key] += 1
    total = updated["FOR"] + updated["TAI"]
    if total > 60:
        raise ValueError("Damage bonus outside documented table")
    bonus = "0" if total <= 24 else "1d3" if total <= 32 else "1d6" if total <= 40 else "2d6"
    return {"attributes":updated, "max_hp":(updated["CON"]+updated["TAI"]+1)//2,
            "damage_bonus":bonus, "idea":updated["INT"]*5, "luck":updated["POU"]*5}


def prepare_sports_season(cup, old_sports, roster, fixtures, *, closure, start, documents, as_of):
    """A7: archive previous results and prepare an attested new season, without rolls."""
    from .fougue import scenario_start_reserve
    from .state_validation import HOUSES
    from itertools import combinations
    scenario_start_reserve(0, closure=closure, start=start, documents=documents, as_of=as_of)
    if set(cup) != HOUSES or any(type(v) is not int or v < 0 for v in cup.values()):
        raise ValueError("Invalid previous cup")
    if len({x["name"] for x in roster}) != len(roster) or any(
            x["house"] not in HOUSES or type(x["reserve"]) is not bool or type(x["captain"]) is not bool
            or type(x["year"]) is not int or not 1 <= x["year"] <= 7 for x in roster):
        raise ValueError("Invalid new roster")
    for house in HOUSES:
        team = [x for x in roster if x["house"] == house]
        if (len(team) != 10 or sum(x["reserve"] for x in team) != 3
                or sum(x["captain"] for x in team) != 1):
            raise ValueError("Incomplete new team")
    pairs = [frozenset(pair) for pair in fixtures]
    if len(pairs) != 6 or set(pairs) != {frozenset(p) for p in combinations(HOUSES,2)}:
        raise ValueError("Six distinct house pairings required")
    return {"archive":{"cup":deepcopy(cup),"quidditch":deepcopy(old_sports)},
            "cup":dict.fromkeys(HOUSES,0),
            "quidditch":{"roster":deepcopy(roster),"fixtures":[list(p) for p in fixtures],"results":[]}}


def prepare_new_year(*, closure, start, as_of, expected_head, documents, updated_documents,
                     old_ledger, old_operations, cup, old_sports, roster, fixtures,
                     skills, allocation, points, prodigies=None, npc_registry=None):
    """Atomic A7 rentrée: allocation, sports archive and scenario reserve."""
    from .progression import annual_allocation
    from .fougue import prepare_scenario_reset
    from .operations import signature
    from .complete_save import prepare_complete, OPERATIONS_PATH
    from .ledger import Ledger
    import json
    year = closure["school_year"]
    key = "new-year-"+str(start["school_year"])
    if key in old_operations or not old_operations.get("annual-transition-"+str(year),{}).get("applied"):
        raise ValueError("Annual transition missing or new year already applied")
    sports = prepare_sports_season(cup, old_sports, roster, fixtures, closure=closure,
                                   start=start, documents=documents, as_of=as_of)
    allocated = annual_allocation(skills, **allocation)
    reserve, reset = prepare_scenario_reset(points, closure=closure, start=start, as_of=as_of,
        expected_head=expected_head, documents=documents, updated_documents=updated_documents,
        old_ledger=old_ledger, old_operations=old_operations)
    operations = json.loads(reset.files[OPERATIONS_PATH])
    result = {"sports":sports,"allocation":allocated,"fougue":reserve}
    ledger = Ledger.load(old_ledger)
    request = {"closure":closure,"start":start,"allocation":allocation}
    private_result = deepcopy(result)
    if prodigies is not None:
        from .prodigies import plan_renewal, validate_eligible_registry, validate_present, verify_known_prodigies
        present, eligible = prodigies["present"], prodigies["eligible"]
        if npc_registry is None or npc_registry.source_sha != expected_head:
            raise ValueError("Active NPC registry from expected HEAD required")
        verify_known_prodigies(npc_registry, old_operations['annual-transition-'+str(year)]['result'])
        validate_eligible_registry(eligible, npc_registry)
        validate_present(present, prodigies['continuing'], eligible,
            old_operations['annual-transition-'+str(year)]['result'],
            source=prodigies['source'], documents=documents)
        private_result["prodigies"] = plan_renewal(ledger, school_year=start["school_year"],
            present=present, eligible=eligible, transition_confirmed=True)
        request["prodigies"] = {"present":present, "eligible":eligible, "continuing":prodigies["continuing"], "source":prodigies["source"]}
    operations[key] = {"signature":signature(request),
                       "result":private_result,"applied":True}
    return result, prepare_complete(key,expected_head,documents,updated_documents,
                                    old_ledger,ledger,old_operations,operations)


def duel_practice_eligible(*, school_year, closed, personal_practice, official_club_practice, mj_confirmed):
    """Annual eligibility only; the cumulative bonus schedule is separate."""
    if type(school_year) is not int or not 1 <= school_year <= 7:
        raise ValueError("Invalid school year")
    if any(type(v) is not bool for v in (closed, personal_practice, official_club_practice, mj_confirmed)):
        raise ValueError("Explicit practice assessment required")
    if school_year < 3 and official_club_practice:
        raise ValueError("Official duel club starts in year three")
    return closed and mj_confirmed and (personal_practice or official_club_practice)
