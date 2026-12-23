"""Dés uniformes, sans dépendance externe."""
from secrets import randbelow

def roll(sides: int = 100) -> int:
    if type(sides) is not int or sides < 2:
        raise ValueError("Nombre de faces invalide")
    return randbelow(sides) + 1

def d100() -> int:
    return roll(100)
