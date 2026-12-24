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


def prepare_snapshot_npc_resolution(initiative, registry, request, *, sha, read,
                                    now, completed, cleared_obstacles):
    """Use one pinned campaign revision for autonomous mechanical resolution."""
    from .campaign_snapshot import load_snapshot
    head, documents, ledger, operations = load_snapshot(sha, read)
    return prepare_npc_resolution(initiative, registry, request, now=now,
                                  completed=completed, cleared_obstacles=cleared_obstacles,
                                  expected_head=head, documents=documents,
                                  old_ledger=ledger, old_operations=operations)
