"""Pure calculations for confirmed campaign arbitrations; no state writes."""
from fractions import Fraction
from .resistance import resistance

def nonnegative_gain(value):
    return max(0, value)

def rounded_gain(value, numerator=1, denominator=1):
    return max(0, Fraction(value * numerator, denominator).__floor__())

def glue_release_threshold(strength, *, extreme=False):
    return strength * (4 if extreme else 3)

def fog_effect(power, perception, hours, *, extreme=False):
    return {"radius": power * (3 if extreme else 2),
            "observation_threshold": perception * (1 if extreme else 2),
            "hours": hours + (2 if extreme else 0)}

def titillando(*, extreme=False):
    return {"damage": 3 if extreme else 2, "nonlethal": not extreme,
            "penalty": -70 if extreme else -60}

def charm_available(now, ended, duration):
    return now >= ended + duration

def resistance_interval(percent):
    if type(percent) is not int or not 0 <= percent <= 100:
        raise ValueError("Invalid percentage")
    return None if percent == 0 else (1, percent)

def duel_practice_bonus(years):
    if type(years) is not int or years < 0:
        raise ValueError("Invalid practice")
    return min(5, years)

def animagus_creation_cost():
    return 2
