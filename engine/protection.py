"""Effets de Protego, chapitre 11, Geek-It v1.12.
Le MJ valide le lancement, la duree restante et les exceptions.
"""
from .dice import roll

def duration(*, extreme: bool = False) -> int:
    return roll(8) + (4 if extreme else 2)

def physical_damage(damage: int, *, extreme: bool = False) -> int:
    if type(damage) is not int or damage < 0:
        raise ValueError("Degats invalides")
    return max(0, damage - (3 if extreme else 2))

def magical_protection(attacker_power: int, *, killing_curse: bool = False):
    if type(attacker_power) is not int or attacker_power < 0:
        raise ValueError("POU invalide")
    # Preserve exact halves until the rounding rule is established.
    return {"attacker_power": attacker_power if killing_curse else attacker_power / 2,
            "extra_power_save": not killing_curse}
