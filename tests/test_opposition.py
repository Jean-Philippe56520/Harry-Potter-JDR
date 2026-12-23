import unittest
from engine.checks import resolve
from engine.opposition import compare

class OppositionTests(unittest.TestCase):
    def test_margin(self):
        self.assertEqual(compare(resolve(58,46),resolve(60,45)),"second")
    def test_critical(self):
        self.assertEqual(compare(resolve(58,5),resolve(53,7)),"first")
    def test_failure(self):
        self.assertEqual(compare(resolve(30,40),resolve(30,50)),"neither")
        self.assertEqual(compare(resolve(30,30),resolve(30,50)),"first")
    def test_tie(self):
        a,b=resolve(40,20),resolve(50,30)
        self.assertEqual(compare(a,b),"unresolved")
        self.assertEqual(compare(a,b,tie="first"),"first")
