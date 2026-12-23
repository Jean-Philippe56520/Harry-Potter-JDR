"""Fougue ordinaire, Geek-It v1.12, sections 8.1-8.3.
Les variantes combat, initiative et poursuite sont distinctes.
"""
from dataclasses import dataclass
from .dice import d100
from .checks import resolve, Check

def validate(points: int) -> None:
    if type(points) is not int or not 0 <= points <= 5:
        raise ValueError("Reserve de fougue invalide")

def reverse_d100(value: int) -> int:
    if type(value) is not int or not 1 <= value <= 100:
        raise ValueError("d100 invalide")
    n = value % 100
    return (n % 10 * 10 + n // 10) or 100

@dataclass(frozen=True)
class FougueRoll:
    remaining: int
    original: int
    reversed: int

def spend_and_roll(points: int) -> FougueRoll:
    validate(points)
    if points == 0:
        raise ValueError("Fougue insuffisante")
    remaining = points - 1
    value = d100()
    return FougueRoll(remaining, value, reverse_d100(value))

def choose(attempt: FougueRoll, threshold: int, invert: bool) -> tuple[Check, bool]:
    if type(invert) is not bool:
        raise ValueError("Choix explicite requis")
    result = resolve(threshold, attempt.reversed if invert else attempt.original)
    return result, result.outcome in ("failure", "fumble")

def award(points: int, *, critical: bool, passionate: bool, combat: bool) -> int:
    validate(points)
    return min(5, points + int(critical and passionate and not combat))
