"""Registre serialisable des jets; conserver les resultats originaux."""
from dataclasses import dataclass, asdict
from .dice import roll
import json

@dataclass(frozen=True)
class Entry:
    id: str
    sides: int
    result: int
    secret: bool

class Ledger:
    def __init__(self, entries=()):
        self._entries={}
        for e in entries:
            if not isinstance(e,Entry) or not isinstance(e.id,str) or not e.id.strip() or e.id in self._entries or type(e.sides) is not int or e.sides<2 or type(e.result) is not int or not 1<=e.result<=e.sides or type(e.secret) is not bool:
                raise ValueError("Entree invalide")
            self._entries[e.id]=e

    def resolve(self, id, sides=100, *, secret=False):
        if not isinstance(id,str) or not id.strip() or type(sides) is not int or sides<2 or type(secret) is not bool:
            raise ValueError("Jet invalide")
        if id in self._entries:
            e=self._entries[id]
            if (e.sides,e.secret)!=(sides,secret):
                raise ValueError("Identifiant deja utilise avec autres parametres")
            return e
        e=Entry(id,sides,roll(sides),secret)
        self._entries[id]=e
        return e

    def serialize(self):
        return json.dumps([asdict(e) for e in self._entries.values()],ensure_ascii=False)

    @classmethod
    def load(cls, data):
        return cls(Entry(**e) for e in json.loads(data))

    def public(self):
        return tuple(e for e in self._entries.values() if not e.secret)
