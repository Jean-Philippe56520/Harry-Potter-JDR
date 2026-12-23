"""Comparaison de jets deja resolus, Geek-It v1.12, p.17, 36, 205.
Le contexte determine le departage et les defenses autorisees.
"""
from .checks import Check

def compare(first: Check, second: Check, *, tie: str = "unresolved") -> str:
    if tie not in ("first", "second", "unresolved"):
        raise ValueError("Departage invalide")
    def rank(check):
        if check.outcome == "critical":
            return (2, 0)
        if check.outcome == "success":
            return (1, check.threshold - check.roll)
        return (0, 0)
    a, b = rank(first), rank(second)
    if a[0] == b[0] == 0:
        return "neither"
    if a > b:
        return "first"
    if b > a:
        return "second"
    return tie
