"""Jointure du registre confidentiel et des sauvegardes."""
from .ledger import Ledger
from .persistence import prepare, PATHS
from dataclasses import dataclass
from types import MappingProxyType

LEDGER_PATH="campaign/private/rolls.json"

@dataclass(frozen=True)
class Save:
    operation_id: str
    expected_head: str
    files: object

def prepare_save(operation_id, expected_head, previous, updated, old_ledger, ledger):
    tx=prepare(operation_id,expected_head,previous,updated)
    old=Ledger.load(old_ledger)
    current=Ledger.load(ledger.serialize())
    import json
    a={e["id"]:e for e in json.loads(old.serialize())}
    b={e["id"]:e for e in json.loads(current.serialize())}
    if any(b.get(k)!=v for k,v in a.items()):
        raise ValueError("Jet historique modifie ou supprime")
    return Save(tx.operation_id,tx.expected_head,MappingProxyType({**tx.files,LEDGER_PATH:current.serialize()}))
