"""Read-only MJ bootstrap from a single immutable campaign revision."""
import re
from .campaign_snapshot import load_snapshot
from .persistence import PATHS
from .npc_registry import load_campaign_registry
from .arbitration_context import load_arbitrations

SCENARIOS = {2: "campaign/10_SCENARIO_AMULETTE.md", 3: "campaign/11_SCENARIO_CALICE.md", 4: "campaign/12_SCENARIO_SPECTRES.md"}

CONTEXT_PATHS = (
    "campaign/00_INDEX.md",
    "campaign/01_INSTRUCTIONS_PROJET.md",
    "campaign/02_REGLES_RAPIDES.md",
    "campaign/03_LUCIUS_ASHCROFT.md",
    "campaign/04_CAMPAGNE.md",
    "campaign/07_SOURCES_COMPLEMENTAIRES.md",
    "campaign/08_REFERENTIEL_PNJ.md",
    "campaign/ARBITRAGES_MJ.md",
)

def load_mj_context(sha, read):
    """Keep source documents distinct; never activate candidate JSON."""
    sha, documents, ledger, operations = load_snapshot(sha, read)
    state = documents[PATHS[0]]
    revisions = re.findall(r"révision de continuité (\d+)", state.splitlines()[1] if len(state.splitlines()) > 1 else "")
    if len(revisions) != 1 or "STATUT : ACTIF" not in state.splitlines()[1]:
        raise ValueError("Active revision not established")
    annual = re.search(r"scénario annuel (\d+)", state.splitlines()[1])
    if not annual or int(annual.group(1)) not in SCENARIOS:
        raise ValueError("Active scenario not established")
    scenario = SCENARIOS[int(annual.group(1))]
    context = {path: read(path, sha) for path in (*CONTEXT_PATHS, scenario)}
    if any(not isinstance(v, str) or not v.strip() for v in context.values()):
        raise ValueError("Incomplete MJ context")
    registry = load_campaign_registry(sha, read, revision=int(revisions[0]))
    return {"arbitrations": load_arbitrations(sha, read), "npc_registry": registry, "sha": sha, "revision": int(revisions[0]), "sources": context, "scenario": scenario,
            "documents": documents, "ledger": ledger, "operations": operations}

def player_checkpoint(context):
    """Explicit allowlist: no narrative, source documents or secret rolls."""
    return {"revision": context["revision"], "sha": context["sha"]}
