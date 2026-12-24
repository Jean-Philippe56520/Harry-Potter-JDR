import unittest
from engine.prodigies import target, vacancies, candidate_year

class ProdigyTests(unittest.TestCase):
    def test_boundaries(self):
        for house, low, high in [("Gryffondor",45,88),("Serpentard",50,90),("Serdaigle",50,90),("Poufsouffle",50,90)]:
            self.assertEqual([target(house,x) for x in (1,low,low+1,high,high+1,100)], [0,0,1,1,2,2])
    def test_existing(self):
        self.assertEqual(vacancies("Serpentard",1,2,transition_confirmed=True),0)
        self.assertEqual(vacancies("Serpentard",100,1,transition_confirmed=True),1)
        with self.assertRaises(ValueError):
            vacancies("Serpentard",100,0,transition_confirmed=False)
    def test_year(self):
        self.assertEqual((candidate_year(1),candidate_year(2)),(1,7))
        with self.assertRaises(ValueError):
            candidate_year(3)
    def test_invalid_inputs(self):
        for house, roll in [("unknown",50),("Serpentard",0),("Serpentard",101),("Serpentard",True)]:
            with self.assertRaises(ValueError):
                target(house,roll)
        with self.assertRaises(ValueError):
            vacancies("Serpentard",50,-1,transition_confirmed=True)


class RegistryEligibilityTests(unittest.TestCase):
    def test_active_cohort_required(self):
        from engine.npc_registry import NPCRegistry
        from engine.prodigies import validate_eligible_registry
        registry = NPCRegistry()
        eligible = {"Gryffondor": {7: ["Fixture"]}}
        with self.assertRaises(ValueError):
            validate_eligible_registry(eligible, registry)
        npc = registry.register("fixture", "Fixture", "C")
        with self.assertRaises(ValueError):
            validate_eligible_registry(eligible, registry)
        npc.establish("house", "Gryffondor", as_of="1984-09-01", source="fixture")
        npc.establish("school_year", 7, as_of="1984-09-01", source="fixture")
        with self.assertRaises(ValueError):
            validate_eligible_registry(eligible, registry)
        npc.establish("prodigy_eligible", True, as_of="1984-09-01", source="fixture")
        self.assertTrue(validate_eligible_registry(eligible, registry))
        with self.assertRaises(ValueError):
            validate_eligible_registry({"Gryffondor": {1: ["Fixture"]}}, registry)
