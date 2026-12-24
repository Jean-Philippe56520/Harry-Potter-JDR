"""Private prodigy planning: 09 section 17.1. No rolls or activation here."""
def target(house, roll):
    if house not in ("Gryffondor", "Serpentard", "Serdaigle", "Poufsouffle"):
        raise ValueError("Unknown house")
    if type(roll) is not int or not 1 <= roll <= 100:
        raise ValueError("Invalid d100")
    low, high = (45, 88) if house == "Gryffondor" else (50, 90)
    return 0 if roll <= low else 1 if roll <= high else 2

def vacancies(house, roll, present, *, transition_confirmed):
    if transition_confirmed is not True:
        raise ValueError("Transition not confirmed")
    if type(present) is not int or present < 0:
        raise ValueError("Invalid confirmed count")
    return max(0, target(house, roll) - present)

def candidate_year(roll):
    if type(roll) is not int or roll not in (1, 2):
        raise ValueError("Invalid d2")
    return 1 if roll == 1 else 7


def plan_renewal(ledger, *, school_year, present, eligible, transition_confirmed):
    """Private future-year plan; never creates identities or activates gifts."""
    houses = ("Gryffondor", "Serpentard", "Serdaigle", "Poufsouffle")
    if type(school_year) is not int or school_year < 1984 or transition_confirmed is not True:
        raise ValueError("Future attested transition required")
    if set(present) != set(houses) or set(eligible) != set(houses):
        raise ValueError("Complete house counts required")
    seen = set()
    for house in houses:
        if type(present[house]) is not int or present[house] < 0:
            raise ValueError("Invalid confirmed count")
        if set(eligible[house]) != {1, 7}:
            raise ValueError("Both eligible cohorts required")
        for names in eligible[house].values():
            if not isinstance(names, (list, tuple)):
                raise ValueError("Explicit candidate list required")
            for name in names:
                if not isinstance(name, str) or not name.strip() or name.casefold() in seen:
                    raise ValueError("Invalid or duplicate candidate")
                seen.add(name.casefold())
    result = {}
    for house in houses:
        prefix = f"prodigies-{school_year}-{house.lower()}"
        roll = ledger.resolve(prefix+"-target", 100, secret=True).result
        count = vacancies(house, roll, present[house], transition_confirmed=True)
        slots = []
        remaining = {year: len(eligible[house][year]) for year in (1, 7)}
        for index in range(count):
            year = candidate_year(ledger.resolve(f"{prefix}-slot-{index+1}", 2, secret=True).result)
            available = remaining[year] > 0
            if available:
                remaining[year] -= 1
            slots.append({"year": year, "compatible_capacity": available})
        result[house] = {"target": target(house, roll), "present": present[house], "slots": slots}
    return result


def validate_eligible_registry(eligible, registry):
    """Require established active identity, house and cohort before planning."""
    for house, cohorts in eligible.items():
        for year, names in cohorts.items():
            for name in names:
                matches = registry.find_name(name)
                if len(matches) != 1:
                    raise ValueError("Candidate identity not uniquely active")
                npc = matches[0]
                try:
                    actual_house = npc.current("house")
                    actual_year = npc.current("school_year")
                    approved = npc.current("prodigy_eligible")
                except LookupError as exc:
                    raise ValueError("Candidate cohort or eligibility not established") from exc
                if approved is not True:
                    raise ValueError("Candidate eligibility not confirmed")
                if actual_house != house or type(actual_year) is not int or actual_year != year:
                    raise ValueError("Candidate cohort mismatch")
    return True


def validate_present(present, continuing, eligible, annual_records, *, source, documents):
    """Count explicitly attested continuing prodigies, including the PJ."""
    from .periods import verify_documentary_sources
    verify_documentary_sources([{"source": source, "closure_source": source}], documents)
    if set(continuing) != set(present):
        raise ValueError("Complete continuing house lists required")
    records = {}
    for record in annual_records.values():
        name = record["name"].casefold()
        if name in records:
            raise ValueError("Duplicate annual identity")
        records[name] = record
    seen = set()
    candidates = {name.casefold() for cohorts in eligible.values()
                  for names in cohorts.values() for name in names}
    for house, names in continuing.items():
        if not isinstance(names, (list, tuple)) or len(names) != present[house]:
            raise ValueError("Continuing count mismatch")
        for name in names:
            key = name.casefold()
            record = records.get(key, {})
            if (key in seen or key in candidates or record.get("house") != house
                    or type(record.get("school_year")) is not int
                    or not 1 <= record["school_year"] <= 7
                    or record.get("prodigy") is not True):
                raise ValueError("Unconfirmed continuing prodigy")
            seen.add(key)
    expected = {key for key, record in records.items()
                if record.get("prodigy") is True and record.get("school_year") is not None}
    if seen != expected:
        raise ValueError("Continuing prodigy omitted")
    return True


def verify_known_prodigies(registry, annual_records):
    """Reject omitted or contradictory established prodigies, not unknown pupils."""
    records = {record["name"].casefold(): record for record in annual_records.values()}
    for identity in registry.public_identities():
        npc = registry.get(identity["id"])
        if npc.active.get("prodigy", {}).get("value") is not True:
            continue
        if npc.active.get("school_year", {}).get("value") is None:
            if "school_year" not in npc.active:
                raise ValueError("Known prodigy school status missing")
            continue
        record = records.get(npc.name.casefold(), {})
        if (record.get("prodigy") is not True
                or record.get("school_year") != npc.current("school_year")
                or record.get("house") != npc.current("house")):
            raise ValueError("Known prodigy missing or inconsistent in annual records")
    return True
