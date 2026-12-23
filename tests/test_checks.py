import unittest
from unittest.mock import patch
from engine.checks import resolve, check

class CheckTests(unittest.TestCase):
    def test_boundaries(self):
        for value, expected in [(1,"critical"),(5,"critical"),(6,"success"),(50,"success"),(51,"failure"),(95,"failure"),(96,"fumble"),(100,"fumble")]:
            with self.subTest(value=value):
                self.assertEqual(resolve(50,value).outcome,expected)

    def test_extreme_thresholds(self):
        self.assertEqual(resolve(0,5).outcome,"critical")
        self.assertEqual(resolve(100,96).outcome,"fumble")

    def test_invalid(self):
        for value in (0,101,True,2.5):
            with self.assertRaises(ValueError):
                resolve(50,value)

    def test_random_check(self):
        with patch("engine.checks.d100",return_value=42):
            result=check(50)
            self.assertEqual((result.threshold,result.roll,result.outcome),(50,42,"success"))

if __name__ == "__main__":
    unittest.main()
