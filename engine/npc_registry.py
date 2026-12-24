"""Registry with explicit identity binding; no automatic activation."""
from copy import deepcopy
from engine.npc import NPC
from engine.npc_candidate import validate_candidate

class NPCRegistry:
    def __init__(self):
        self._records = {}
        self.source_sha = None
        self._references = {}
        self._candidates = {}

    def load_references(self, document):
        if document.get("status") != "reference_only_not_active":
            raise ValueError("Expected historical reference document")
        pending = {}
        for profile in document["profiles"] + document["students"]:
            name = profile["name"]
            if name in pending or name in self._references:
                raise ValueError("Duplicate reference: " + name)
            pending[name] = deepcopy(profile)
        self._references.update(pending)

    def register(self, npc_id, name, depth, *, reference_name=None):
        if npc_id in self._records:
            raise ValueError("Duplicate NPC ID")
        reference = {} if reference_name is None else deepcopy(self._references[reference_name])
        npc = NPC(npc_id, name, depth, reference=reference)
        self._records[npc_id] = npc
        return npc

    def get(self, npc_id):
        return self._records[npc_id]

    def find_name(self, name):
        return [npc for npc in self._records.values() if npc.name.casefold() == name.casefold()]

    def public_identities(self):
        return [npc.public_identity() for npc in self._records.values()]

    def reference_names(self):
        return tuple(sorted(self._references))

    def load_candidates(self, document, *, source_blob, revision=40):
        pending = validate_candidate(document, source_blob=source_blob, revision=revision)
        if self._candidates.keys() & pending.keys():
            raise ValueError("Duplicate candidate identity")
        self._candidates.update(pending)

    def candidate(self, name):
        return deepcopy(self._candidates[name.casefold()])

    def candidate_names(self):
        return tuple(sorted(record["name"] for record in self._candidates.values()))


def load_active_registry(sha, read, npc_ids):
    """Load explicitly selected active records, never migration candidates."""
    import json
    import re
    from datetime import date
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Immutable Git SHA required")
    registry = NPCRegistry()
    registry.source_sha = sha
    for npc_id in npc_ids:
        if not isinstance(npc_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", npc_id):
            raise ValueError("Invalid NPC identity")
        data = json.loads(read("campaign/private/npc_records/" + npc_id + ".json", sha))
        if data.get("id") != npc_id or npc_id in registry._records:
            raise ValueError("NPC identity mismatch or duplicate")
        npc = NPC(**data)
        for fact in npc.active.values():
            date.fromisoformat(fact["as_of"])
            if not fact["source"] or "value" not in fact:
                raise ValueError("Missing active fact provenance")
        registry._records[npc_id] = npc
    return registry


def load_campaign_registry(sha, read, *, revision):
    """Load the entire explicitly qualified private registry."""
    import json
    manifest = json.loads(read("campaign/private/npc_registry_manifest.json", sha))
    if manifest["revision"] != revision:
        raise ValueError("NPC registry revision mismatch")
    return load_active_registry(sha, read, manifest["ids"])
