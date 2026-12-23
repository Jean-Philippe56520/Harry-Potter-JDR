"""Formules extremes, Geek-It v1.12, chapitre 12."""
from dataclasses import dataclass
from .magic import cast

@dataclass(frozen=True)
class Formula:
    classic: int
    improved: int | None = None
    extreme: int | None = None

    def penalty(self, *, mastered: bool = False, extreme: bool = False):
        if extreme and not mastered:
            raise ValueError("Formule extreme non maitrisee")
        if mastered and (self.improved is None or self.extreme is None):
            raise ValueError("Formule extreme indisponible")
        return self.extreme if extreme else self.improved if mastered else self.classic

def cast_formula(skill: int, formula: Formula, *, mastered: bool = False, extreme: bool = False, **options):
    return cast(skill,formula.penalty(mastered=mastered,extreme=extreme),**options)

def exposure_remaining(total: int, remaining: int, *, successful: bool):
    """Section 12.5: time units must be consistent; no automatic learning."""
    if type(total) is not int or type(remaining) is not int or not 0 <= remaining <= total:
        raise ValueError("Temps invalide")
    return max(0,remaining-total/2) if successful else remaining
