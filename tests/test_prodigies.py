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
