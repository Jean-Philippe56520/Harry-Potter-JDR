"""Magie ordinaire, Geek-It v1.12, sections 11.6-11.11.
Le MJ valide la connaissance du sort, la cible et les bonus applicables.
"""
from .checks import resolve
from .dice import d100

def threshold(skill: int, penalty: int, *, wand: str = "own", affinity: bool = False, preschool_power: int | None = None, modifier: int = 0) -> int:
    if wand not in ("own", "borrowed", "none"):
        raise ValueError("Baguette invalide")
    if any(type(x) is not int for x in (skill, penalty, modifier)) or skill < 0 or penalty < 0:
        raise ValueError("Parametres invalides")
    base = skill
    if preschool_power is not None:
        if type(preschool_power) is not int or preschool_power < 0:
            raise ValueError("POU invalide")
        base = max(base, preschool_power * 3)
    if wand == "borrowed":
        base //= 2
    return base - penalty + modifier + (10 if wand == "own" and affinity else 0) - (75 if wand == "none" else 0)

def cast(skill: int, penalty: int, *, value: int | None = None, **options):
    target = threshold(skill, penalty, **options)
    return resolve(target, d100() if value is None else value)

def innate(skill: int, *, opposed: bool = False, value: int | None = None):
    if type(skill) is not int or skill < 0:
        raise ValueError("Maitrise invalide")
    if not opposed:
        if value is not None:
            raise ValueError("Aucun jet requis")
        return {"success": True, "roll": None, "margin": None}
    result = d100() if value is None else value
    if type(result) is not int or not 1 <= result <= 100:
        raise ValueError("d100 invalide")
    return {"success": True, "roll": result, "margin": max(0, skill-result)}

def silent_cast(skill: int, penalty: int, *, value: int | None = None, modifier: int = 0, **options):
    """Ordinary spell without incantation; eligibility checked by GM."""
    return cast(skill,penalty,value=value,modifier=modifier-30,**options)
