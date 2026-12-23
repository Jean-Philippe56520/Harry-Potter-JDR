"""Structural checks only: never establish facts or grant progression."""
import json
from datetime import date
from pathlib import Path

HOUSES = {"Serpentard", "Gryffondor", "Serdaigle", "Poufsouffle"}

def validate(state):
    errors = []
    def require(condition, label):
        if not condition:
            errors.append(label)
    def integer(value, low=0, high=None):
        return type(value) is int and value >= low and (high is None or value <= high)
    try:
        require(state["schema_version"] == 1, "schema_version")
        require(state["status"] == "candidate_not_authoritative", "candidate status")
        require(integer(state["source"]["revision"], 1), "source revision")
        date.fromisoformat(state["time"]["date"])
        p = state["lucius"]
        require(p["house"] in HOUSES, "house")
        require(integer(p["year"], 1, 7), "school year")
        for key in ("hp", "fougue"):
            require(integer(p["max_"+key], 1), "max_"+key)
            require(integer(p[key], 0, p["max_"+key]), key)
        require(set(p["attributes"]) == {"FOR","CON","TAI","INT","POU","PER","APP","DEX"}, "attributes keys")
        require(all(integer(v, 1) for v in p["attributes"].values()), "attributes values")
        require(all(integer(v, 0, 100) for v in p["skills"].values()), "skills")
        for account in ("personal", "research"):
            wallet = p["money"][account]
            require(set(wallet) == {"G","M","N"} and all(integer(v) for v in wallet.values()), "wallet "+account)
        spells = p["magic"]["spells"]
        names = [x["name"] for x in spells]
        require(len(names) == len(set(names)), "duplicate spells")
        for x in spells:
            require(integer(x["level"], 0) and integer(x["penalty"]) and x["category"] in {"E","S","M"}, "spell "+x["name"])
            require(type(x["extreme_mastered"]) is bool, "extreme flag "+x["name"])
        require(set(state["cup"]) == HOUSES and all(integer(v) for v in state["cup"].values()), "cup")
        members = state["slytherin"]["members"]
        by_name = {x["name"]: x for x in members}
        require(len(by_name) == len(members), "duplicate hierarchy members")
        require(by_name["Lucius Ashcroft"]["rank"] == p["rank"], "rank mismatch")
        for x in members:
            seen = {x["name"]}
            superior = x.get("superior")
            while superior is not None:
                if superior not in by_name or superior in seen:
                    errors.append("invalid hierarchy chain: "+x["name"])
                    break
                seen.add(superior)
                superior = by_name[superior].get("superior")
        roster = state["quidditch"]["roster"]
        require(len({x["name"] for x in roster}) == len(roster), "duplicate quidditch player")
        for house in HOUSES:
            team = [x for x in roster if x["house"] == house]
            require(sum(not x["reserve"] for x in team) == 7, "starters "+house)
            require(sum(x["reserve"] for x in team) == 3, "reserves "+house)
            require(sum(x["captain"] for x in team) == 1, "captain "+house)
        for x in state["schedule"]["recurring"]:
            require(all(integer(day,1,7) for day in x["days"]), "weekday "+x["activity"])
            require(x["start"] < x["end"], "time range "+x["activity"])
        for key in ("projects","knowledge","resume"):
            require(isinstance(state[key], dict), key)
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        errors.append("malformed state: "+str(exc))
    return errors

if __name__ == "__main__":
    import sys
    errors = validate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print("\n".join(errors) if errors else "Structural validation OK")
    raise SystemExit(bool(errors))
