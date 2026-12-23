"""Combat physique, Geek-It v1.12, sections 2.5-2.7."""
from .dice import roll
from .opposition import compare

def damage_bonus(strength: int, size: int, *, roller=None):
    roller = roll if roller is None else roller
    if type(strength) is not int or type(size) is not int or min(strength,size)<1:
        raise ValueError("Caracteristiques invalides")
    total = strength + size
    if not 2 <= total <= 60:
        raise ValueError("FOR+TAI hors table")
    if total <= 24:
        return 0
    if total <= 32:
        return roller(3)
    if total <= 40:
        return roller(6)
    return roller(6)+roller(6)

def brawl_damage(strength: int, size: int, *, armor: int = 0, critical: bool = False, roller=None):
    if type(armor) is not int or armor < 0:
        raise ValueError("Protection invalide")
    roller = roll if roller is None else roller
    if type(critical) is not bool or type(strength) is not int or type(size) is not int or min(strength,size)<1 or not 2<=strength+size<=60:
        raise ValueError("Parametres invalides")
    raw=sum(max(0,roller(4)-2+damage_bonus(strength,size,roller=roller)) for _ in range(2 if critical else 1))
    return max(0,raw-armor)

def dodge(attack, defense):
    return compare(attack,defense)

def knockout_threshold(hp: int, damage: int):
    if type(hp) is not int or type(damage) is not int or hp <= 0 or damage <= 0:
        raise ValueError("Valeurs invalides")
    return max(0,min(100,50+5*(damage-(hp-damage))))
