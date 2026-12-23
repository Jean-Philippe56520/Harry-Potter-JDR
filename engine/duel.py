"""Initiative des duels, Geek-It v1.12, sections 27.3 et 27.7."""
from dataclasses import dataclass
from .dice import roll

@dataclass(frozen=True)
class Initiative:
    priority: int
    score: int
    die: int

def initiative(dexterity: int, kind: str, bonus: int = 0, *, value: int | None = None) -> Initiative:
    kinds = {"innate": (1,0), "protection": (2,0), "silent": (3,3), "classic": (3,0), "extreme": (4,-3)}
    if kind not in kinds or type(dexterity) is not int or type(bonus) is not int:
        raise ValueError("Initiative invalide")
    if value is not None and (type(value) is not int or not 1 <= value <= 6):
        raise ValueError("d6 invalide")
    die = roll(6) if value is None else value
    priority, modifier = kinds[kind]
    return Initiative(priority, dexterity + die + bonus + modifier, die)

def order_key(result: Initiative):
    return result.priority, -result.score

def reroll_initiative(previous: Initiative, points: int) -> tuple[Initiative, int]:
    """Spend one point before rerolling; replace the original d6."""
    from .fougue import validate
    validate(points)
    if points == 0:
        raise ValueError("Fougue insuffisante")
    die = roll(6)
    return Initiative(previous.priority, previous.score - previous.die + die + 2, die), points - 1
