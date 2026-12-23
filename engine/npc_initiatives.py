"""Private planning only. Selection never executes an initiative."""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Initiative:
    id: str
    actor_id: str
    objective: str
    earliest: str
    required_knowledge: tuple = ()
    required_resources: tuple = ()
    dependencies: tuple = ()
    obstacles: tuple = ()
    requires_player: bool = False

def ready(initiatives, registry, *, now, completed=(), cleared_obstacles=()):
    instant = datetime.fromisoformat(now)
    completed = set(completed)
    cleared = set(cleared_obstacles)
    ids = set()
    eligible = []
    for item in initiatives:
        if not item.id or item.id in ids:
            raise ValueError("Missing or duplicate initiative ID")
        ids.add(item.id)
        due = datetime.fromisoformat(item.earliest)
        if item.id in completed or due > instant:
            continue
        actor = registry.get(item.actor_id)
        try:
            available = actor.current("available")
        except LookupError:
            continue
        if available is not True:
            continue
        if not all(actor.knows(fact) for fact in item.required_knowledge):
            continue
        if not all(actor.resources.get(resource, 0) >= amount for resource, amount in item.required_resources):
            continue
        if not set(item.dependencies) <= completed or not set(item.obstacles) <= cleared:
            continue
        eligible.append(item)
    return sorted(eligible, key=lambda x: (datetime.fromisoformat(x.earliest), x.id))
