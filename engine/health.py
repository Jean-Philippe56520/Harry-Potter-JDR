"""Blessures et recuperation, Geek-It v1.12, sections 1.8-1.11."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Health:
    maximum: int
    hp: int
    nonlethal: int = 0
    dead: bool = False

    def __post_init__(self):
        if any(type(x) is not int for x in (self.maximum,self.hp,self.nonlethal)) or not 0 <= self.hp <= self.maximum or self.maximum < 1 or self.nonlethal < 0:
            raise ValueError("Etat invalide")

    @property
    def status(self):
        if self.dead or self.hp == 0:
            return "dead"
        if self.nonlethal > self.hp:
            return "unconscious"
        if self.nonlethal == self.hp:
            return "staggering"
        return "agony" if self.hp == 1 else "active"

def damage(state: Health, amount: int, *, nonlethal: bool = False):
    if type(amount) is not int or amount < 0:
        raise ValueError("Degats invalides")
    if state.status == "dead" or amount == 0:
        return state, False
    if state.status == "unconscious":
        return replace(state,dead=True), False
    if nonlethal:
        return replace(state,nonlethal=state.nonlethal+amount), False
    hp=max(0,state.hp-amount)
    return replace(state,hp=hp,dead=hp==0), hp>0 and amount*2>=state.hp

def shock_threshold(constitution: int, *, agony: bool = False):
    return constitution * (3 if agony else 5)

def unconscious_duration(constitution: int):
    """Minutes for serious injury; hours for agony."""
    return max(0,21-constitution)

def recover(state: Health, *, rest_hours: int = 0, magical_healing: int = 0):
    if any(type(x) is not int or x<0 for x in (rest_hours,magical_healing)):
        raise ValueError("Soins invalides")
    if state.status == "dead":
        return state
    return replace(state,hp=min(state.maximum,state.hp+magical_healing),
                   nonlethal=max(0,state.nonlethal-rest_hours-magical_healing))

def weekly_recovery(state: Health, mode: str):
    from .dice import roll
    if mode not in ("normal","bed","hospital"):
        raise ValueError("Mode de soins invalide")
    if state.status == "dead" or state.hp == state.maximum:
        return state
    gain = roll(3) if mode == "normal" else roll(6) if mode == "bed" else roll(3)+roll(3)
    return replace(state,hp=min(state.maximum,state.hp+gain))
