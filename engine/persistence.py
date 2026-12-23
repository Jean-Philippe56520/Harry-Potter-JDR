"""Preparation de sauvegardes atomiques; aucune ecriture reseau ici."""
from dataclasses import dataclass
from hashlib import sha256
from types import MappingProxyType
import re

PATHS=("campaign/05_ETAT_ACTUEL.md","campaign/06_JOURNAL.md","campaign/09_CHRONIQUE_MJ.md")

@dataclass(frozen=True)
class Transaction:
    operation_id: str
    expected_head: str
    files: dict

    def __post_init__(self):
        if not re.fullmatch(r"[a-zA-Z0-9_-]{1,128}",self.operation_id):
            raise ValueError("Identifiant invalide")
        if not re.fullmatch(r"[0-9a-f]{40}",self.expected_head):
            raise ValueError("Commit attendu invalide")
        if set(self.files)!=set(PATHS) or any(not isinstance(v,str) or not v.strip() for v in self.files.values()):
            raise ValueError("Sauvegarde incomplete")
        object.__setattr__(self,"files",MappingProxyType(dict(self.files)))

def prepare(operation_id, expected_head, previous, updated):
    tx=Transaction(operation_id,expected_head,updated)
    if set(previous)!=set(PATHS):
        raise ValueError("Etat precedent incomplet")
    if not updated[PATHS[1]].startswith(previous[PATHS[1]]):
        raise ValueError("Journal non append-only")
    return tx

def fingerprint(text):
    return sha256(text.encode("utf-8")).hexdigest()
