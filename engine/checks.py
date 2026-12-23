"""Jets ordinaires : Geek-It v1.12, section 1, p. 16-23.
Hors oppositions et règles spéciales.
"""
from dataclasses import dataclass
from .dice import d100

@dataclass(frozen=True)
class Check:
    threshold: int
    roll: int
    outcome: str

def resolve(threshold: int, value: int) -> Check:
    if type(threshold) is not int:
        raise ValueError("Seuil entier requis")
    if type(value) is not int or not 1 <= value <= 100:
        raise ValueError("d100 invalide")
    if value <= 5:
        outcome = "critical"
    elif value >= 96:
        outcome = "fumble"
    elif value <= threshold:
        outcome = "success"
    else:
        outcome = "failure"
    return Check(threshold, value, outcome)

def check(threshold: int) -> Check:
    if type(threshold) is not int:
        raise ValueError("Seuil entier requis")
    return resolve(threshold, d100())
