"""Sauvegarde conjointe des documents, jets et operations."""
import json
from types import MappingProxyType
from .save import prepare_save, Save
from .operations import validate_operations

OPERATIONS_PATH="campaign/private/operations.json"

def prepare_complete(operation_id, expected_head, previous, updated, old_ledger, ledger, old_operations, operations):
    validate_operations(old_operations)
    validate_operations(operations)
    tx=prepare_save(operation_id,expected_head,previous,updated,old_ledger,ledger)
    for key,entry in old_operations.items():
        new=operations.get(key)
        if new is None or any(new.get(k)!=entry[k] for k in ("signature","result")) or (entry["applied"] and not new.get("applied")):
            raise ValueError("Operation historique alteree")
    return Save(tx.operation_id,tx.expected_head,MappingProxyType({**tx.files,OPERATIONS_PATH:json.dumps(operations,sort_keys=True,allow_nan=False)}))
