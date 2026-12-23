"""NPC records: historical reference never silently becomes active state."""
from dataclasses import dataclass, field
from datetime import date

@dataclass
class NPC:
    id: str
    name: str
    depth: str
    reference: dict = field(default_factory=dict)
    active: dict = field(default_factory=dict)
    knowledge: dict = field(default_factory=dict)
    relations: dict = field(default_factory=dict)
    objectives: list = field(default_factory=list)
    resources: dict = field(default_factory=dict)
    constraints: list = field(default_factory=list)
    history: list = field(default_factory=list)

    def __post_init__(self):
        if not self.id or not self.name or self.depth not in {"A", "B", "C"}:
            raise ValueError("Invalid NPC identity or depth")

    def establish(self, key, value, *, as_of, source):
        date.fromisoformat(as_of)
        if not source or not key:
            raise ValueError("Source and field required")
        previous = self.active.get(key)
        if previous and as_of < previous["as_of"]:
            raise ValueError("Older fact cannot overwrite active state")
        if previous and as_of == previous["as_of"] and value != previous["value"]:
            raise ValueError("Same-date conflict requires explicit reconciliation")
        record = {"value": value, "as_of": as_of, "source": source}
        if previous != record:
            self.history.append({"field": key, "previous": previous, "new": record})
            self.active[key] = record

    def current(self, key):
        if key not in self.active:
            raise LookupError("Active NPC fact not established: " + key)
        return self.active[key]["value"]

    def knows(self, fact_id):
        return fact_id in self.knowledge

    def learn_fact(self, fact_id, *, as_of, source):
        date.fromisoformat(as_of)
        if not fact_id or not source:
            raise ValueError("Fact and provenance required")
        self.knowledge.setdefault(fact_id, {"as_of": as_of, "source": source})

    def public_identity(self):
        return {"id": self.id, "name": self.name}
