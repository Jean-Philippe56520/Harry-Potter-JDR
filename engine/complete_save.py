"""Sauvegarde conjointe des documents, jets et operations."""
import json
from types import MappingProxyType
from .save import prepare_save, Save

OPERATIONS_PATH="campaign/private/operations.json"

def prepare_complete(operation_id, expected_head, previous, updated, old_ledger, ledger, old_operations, operations):
    tx=prepare_save(operation_id,expected_head,previous,updated,old_ledger,ledger)
    for key,entry in old_operations.items():
        new=operations.get(key)
        if new is None or any(new.get(k)!=entry[k] for k in ("signature","result")) or (entry["applied"] and not new.get("applied")):
            raise ValueError("Operation historique alteree")
    for key,entry in operations.items():
        if not isinstance(key,str) or not key or set(entry)!={"signature","result","applied"} or type(entry["applied"]) is not bool:
            raise ValueError("Operation invalide")
    return Save(tx.operation_id,tx.expected_head,MappingProxyType({**tx.files,OPERATIONS_PATH:json.dumps(operations,sort_keys=True,allow_nan=False)}))
