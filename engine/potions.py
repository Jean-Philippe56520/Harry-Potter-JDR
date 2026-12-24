"""Fabrication et apprentissage des potions, Geek-It v1.12 p. 94-95.
Calcul uniquement : aucune consommation, attribution ou sauvegarde.
"""
from .checks import check

def potion_check(skill, malus, modifier=0):
    """Malus signe du catalogue; modificateur contextuel valide par le MJ."""
    if any(type(v) is not int for v in (skill, malus, modifier)):
        raise ValueError("Competence et difficulte entieres requises")
    if malus > 0:
        raise ValueError("Malus positif interdit")
    return check(skill + malus + modifier)

def eternal_malus(level):
    if type(level) is not int or level < 1:
        raise ValueError("Niveau entier positif requis")
    return -20 * level
