"""Registre des operations resolues, distinct de leur application en campagne."""
import json
import re
from hashlib import sha256
from copy import deepcopy
from .cli import execute

def signature(request):
    return sha256(json.dumps(request,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()

def validate_operations(operations):
    if not isinstance(operations, dict):
        raise ValueError("Registre invalide")
    for key, entry in operations.items():
        if not isinstance(key,str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}",key):
            raise ValueError("Identifiant invalide")
        if not isinstance(entry,dict) or set(entry)!={"signature","result","applied"}:
            raise ValueError("Operation invalide")
        if not isinstance(entry["signature"],str) or not re.fullmatch(r"[0-9a-f]{64}",entry["signature"]) or type(entry["applied"]) is not bool:
            raise ValueError("Operation invalide")
        json.dumps(entry["result"],allow_nan=False)

def resolve_once(request, ledger, operations):
    validate_operations(operations)
    key=request["id"]
    if not isinstance(key,str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}",key):
        raise ValueError("Identifiant invalide")
    sig=signature(request)
    if key in operations:
        previous=operations[key]
        if previous["signature"]!=sig:
            raise ValueError("Identifiant reutilise avec contexte different")
        return deepcopy(previous["result"])
    result=execute(request,ledger)
    operations[key]={"signature":sig,"result":deepcopy(result),"applied":False}
    return result

def mark_applied(key, operations):
    validate_operations(operations)
    if operations[key]["applied"]:
        raise ValueError("Operation deja appliquee")
    operations[key]["applied"]=True
