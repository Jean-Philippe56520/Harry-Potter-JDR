"""Bridge A2 planning and the existing transactional resolution engine."""
from .npc_initiatives import ready
from .session import prepare_resolution

def prepare_npc_resolution(initiative, registry, request, *, now, completed,
                           cleared_obstacles, expected_head, documents,
                           old_ledger, old_operations):
    if initiative.requires_player:
        raise ValueError("Player decision required before resolution")
    if not ready([initiative], registry, now=now, completed=completed,
                 cleared_obstacles=cleared_obstacles):
        raise ValueError("Initiative not ready")
    if request.get("id") != "npc-" + initiative.id:
        raise ValueError("Stable initiative operation ID required")
    if request.get("secret") is not True:
        raise ValueError("NPC autonomous resolution must remain private")
    return prepare_resolution(request, expected_head, documents,
                              old_ledger, old_operations)
