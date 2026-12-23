"""Private prodigy planning: 09 section 17.1. No rolls or activation here."""
def target(house, roll):
    if house not in ("Gryffondor", "Serpentard", "Serdaigle", "Poufsouffle"):
        raise ValueError("Unknown house")
    if type(roll) is not int or not 1 <= roll <= 100:
        raise ValueError("Invalid d100")
    low, high = (45, 88) if house == "Gryffondor" else (50, 90)
    return 0 if roll <= low else 1 if roll <= high else 2

def vacancies(house, roll, present, *, transition_confirmed):
    if transition_confirmed is not True:
        raise ValueError("Transition not confirmed")
    if type(present) is not int or present < 0:
        raise ValueError("Invalid confirmed count")
    return max(0, target(house, roll) - present)

def candidate_year(roll):
    if type(roll) is not int or roll not in (1, 2):
        raise ValueError("Invalid d2")
    return 1 if roll == 1 else 7
