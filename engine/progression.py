"""Calculs d'apprentissage et d'experience, Geek-It v1.12, p.64 et 142.
Le MJ valide les prerequis, le temps, les coches et les plafonds.
"""
from .checks import resolve
from .dice import roll, d100

def learning(intelligence: int, penalty: int, value: int):
    if type(intelligence) is not int or intelligence < 0 or type(penalty) is not int or penalty < 0:
        raise ValueError("Parametres invalides")
    return resolve(intelligence * 5 - penalty, value)

def experience(score: int, intelligence: int, cap: int, *, eligible: bool):
    if any(type(x) is not int for x in (score,intelligence,cap)) or not 0 <= score <= cap <= 100 or not 0 <= intelligence <= 100:
        raise ValueError("Parametres invalides")
    if not eligible or score == cap:
        return {"roll": None, "gain": 0, "score": score}
    value = d100()
    success = value <= intelligence if score >= 90 else value > score
    gain = min(cap-score, (1 if score >= 90 else roll(6)+1)) if success else 0
    return {"roll": value, "gain": gain, "score": score+gain}

def school_period(years_taught: int) -> int:
    if type(years_taught) is not int or not 1 <= years_taught <= 7:
        raise ValueError("Annee invalide")
    return roll(6)+1 if years_taught <= 2 else roll(4)+int(years_taught <= 4)
