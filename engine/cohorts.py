"""Known school cohorts only; no inferred population or talents."""
def cohort_members(records, *, school_year, house=None):
    if type(school_year) is not int or not 1 <= school_year <= 7:
        raise ValueError("Invalid school year")
    return tuple(sorted(record["name"] for record in records
                        if record["facts"].get("school_year", {}).get("value") == school_year
                        and (house is None or record["facts"].get("house", {}).get("value") == house)))
