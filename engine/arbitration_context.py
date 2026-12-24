"""Confirmed arbitration policy, pinned to the same commit as the MJ context."""
import json

def load_arbitrations(sha, read):
    decisions = json.loads(read("campaign/arbitration_decisions.json", sha))
    implementation = json.loads(read("campaign/arbitration_implementation.json", sha))
    rows = decisions["decisions"]
    mapping = implementation["decisions"]
    confirmed = {r["id"]: r for r in rows}
    indexed = {r["id"]: r for r in mapping}
    if len(confirmed) != len(rows) or len(indexed) != len(mapping) or confirmed.keys() != indexed.keys():
        raise ValueError("Arbitration registry mismatch")
    for key, row in confirmed.items():
        if row["status"] != "confirmed_not_applied" or not row["choice"].strip() or row["choice"] != indexed[key]["choice"]:
            raise ValueError("Unconfirmed or inconsistent arbitration")
    return {"decisions": confirmed, "implementation": indexed,
            "deferred": decisions["deferred"], "activation": False}
