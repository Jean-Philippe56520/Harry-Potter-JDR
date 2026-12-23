import unittest
from unittest.mock import patch
from engine.fougue import reverse_d100, spend_and_roll, choose, award

class FougueTests(unittest.TestCase):
    def test_reverse(self):
        for a,b in [(71,17),(1,10),(10,1),(100,100),(99,99)]:
            self.assertEqual(reverse_d100(a),b)
        for a in range(1,101):
            self.assertEqual(reverse_d100(reverse_d100(a)),a)

    def test_spend(self):
        with patch("engine.fougue.d100",return_value=71):
            attempt=spend_and_roll(2)
            self.assertEqual(attempt.remaining,1)
            self.assertEqual(choose(attempt,35,True)[0].roll,17)
            self.assertEqual(choose(attempt,35,True)[0].outcome,"success")
            self.assertTrue(choose(attempt,35,False)[1])

    def test_empty(self):
        with patch("engine.fougue.d100",side_effect=AssertionError):
            with self.assertRaises(ValueError):
                spend_and_roll(0)

    def test_award(self):
        self.assertEqual(award(4,critical=True,passionate=True,combat=False),5)
        self.assertEqual(award(5,critical=True,passionate=True,combat=False),5)
        self.assertEqual(award(2,critical=True,passionate=True,combat=True),2)
        self.assertEqual(award(2,critical=True,passionate=False,combat=False),2)
        self.assertEqual(award(2,critical=False,passionate=True,combat=False),2)
