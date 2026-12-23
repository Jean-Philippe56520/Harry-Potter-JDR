"""Combat physique, Geek-It v1.12, sections 2.5-2.7."""
from .dice import roll
from .opposition import compare

def damage_bonus(strength: int, size: int):
    total = strength + size
    if not 2 <= total <= 60:
        raise ValueError("FOR+TAI hors table")
    if total <= 24:
        return 0
    if total <= 32:
        return roll(3)
    if total <= 40:
        return roll(6)
    return roll(6)+roll(6)

def brawl_damage(strength: int, size: int, *, armor: int = 0, critical: bool = False):
    if type(armor) is not int or armor < 0:
        raise ValueError("Protection invalide")
    raw=max(0,roll(4)-2+damage_bonus(strength,size))
    return max(0,raw*(2 if critical else 1)-armor)

def dodge(attack, defense):
    return compare(attack,defense)

def knockout_threshold(hp: int, damage: int):
    if type(hp) is not int or type(damage) is not int or hp <= 0 or damage <= 0:
        raise ValueError("Valeurs invalides")
    return max(0,min(100,50+5*(damage-(hp-damage))))
