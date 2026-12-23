import unittest
from engine.extreme import Formula,cast_formula,exposure_remaining

class ExtremeTests(unittest.TestCase):
    def test_penalties(self):
        f=Formula(40,30,50)
        self.assertEqual(f.penalty(),40)
        self.assertEqual(f.penalty(mastered=True),30)
        self.assertEqual(cast_formula(70,f,mastered=True,extreme=True,value=20).threshold,20)
        with self.assertRaises(ValueError):
            f.penalty(extreme=True)
        with self.assertRaises(ValueError):
            Formula(25).penalty(mastered=True)
    def test_exposure(self):
        self.assertEqual(exposure_remaining(8,5,successful=True),1)
        self.assertEqual(exposure_remaining(8,3,successful=True),0)
        self.assertEqual(exposure_remaining(8,5,successful=False),5)
