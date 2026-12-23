"""Table de resistance, Geek-It v1.12, section 1.5, p.17-18."""
from dataclasses import dataclass
from .dice import d100

@dataclass(frozen=True)
class Resistance:
    threshold: int
    roll: int | None
    success: bool

def resistance(active: int, passive: int, value: int | None = None) -> Resistance:
    if type(active) is not int or type(passive) is not int:
        raise ValueError("Caracteristiques entieres requises")
    if value is not None and (type(value) is not int or not 1 <= value <= 100):
        raise ValueError("d100 invalide")
    threshold = max(0, min(100, 50 + 5 * (active - passive)))
    if threshold in (0, 100):
        return Resistance(threshold, None, threshold == 100)
    result = d100() if value is None else value
    return Resistance(threshold, result, result <= threshold)
