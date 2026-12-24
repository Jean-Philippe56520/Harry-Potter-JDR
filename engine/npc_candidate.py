"""Validate migration candidates without activating NPCs."""
from copy import deepcopy
from datetime import date

def validate_candidate(document, *, source_blob, revision=40):
    if document.get("schema_version") != 1 or document.get("status") != "candidate_not_authoritative":
        raise ValueError("Expected NPC migration candidate")
    source = document["source"]
    if source != {"path": "campaign/05_ETAT_ACTUEL.md", "blob": source_blob, "revision": revision}:
        raise ValueError("Candidate source mismatch")
    records = {}
    for record in document["records"]:
        name = record["name"]
        if not isinstance(name, str) or not name.strip() or name.casefold() in records or name.casefold() == "lucius ashcroft":
            raise ValueError("Invalid or duplicate NPC identity")
        if record["depth"] not in (None, "A", "B", "C"):
            raise ValueError("Invalid depth")
        for key, fact in record["facts"].items():
            if not key or not fact["source"] or fact["value"] is None:
                raise ValueError("Missing fact or provenance")
            date.fromisoformat(fact["as_of"])
        records[name.casefold()] = deepcopy(record)
    return records


def verify_candidate_quotes(document, source_text, *, source_blob, revision=40, chronicle_text=None):
    """Check structured documentary references without activating candidates."""
    records = validate_candidate(document, source_blob=source_blob, revision=revision)
    for record in records.values():
        for fact in record["facts"].values():
            ref = fact["source"]
            if isinstance(ref, dict):
                quote = ref.get("quote")
                text = {document["source"]["path"]: source_text, "campaign/09_CHRONIQUE_MJ.md": chronicle_text}.get(ref.get("path"))
                if (not isinstance(text, str)
                        or not isinstance(quote, str) or not quote.strip()
                        or quote not in text):
                    raise ValueError("Unverified candidate fact")
    return records
