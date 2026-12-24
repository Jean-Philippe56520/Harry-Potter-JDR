"""Fabrication et apprentissage des potions, Geek-It v1.12 p. 94-95.
Calcul uniquement : aucune consommation, attribution ou sauvegarde.
"""
from .checks import check, resolve

def potion_threshold(skill, malus, modifier=0):
    """Malus signe du catalogue; modificateur contextuel valide par le MJ."""
    if any(type(v) is not int for v in (skill, malus, modifier)):
        raise ValueError("Competence et difficulte entieres requises")
    if malus > 0:
        raise ValueError("Malus positif interdit")
    return skill + malus + modifier

def potion_check(skill, malus, modifier=0, *, value=None):
    target = potion_threshold(skill, malus, modifier)
    return check(target) if value is None else resolve(target, value)

def eternal_malus(level):
    if type(level) is not int or level < 1:
        raise ValueError("Niveau entier positif requis")
    return -20 * level


def perfect_variable(count, sides, offset=0):
    """Maximum d'une expression additive NdM+K, meme pour un effet negatif."""
    if any(type(v) is not int for v in (count, sides, offset)) or count < 1 or sides < 1:
        raise ValueError("Expression de des invalide")
    return count * sides + offset
