import unittest
from unittest.mock import patch
from engine.dice import roll, d100

class DiceTests(unittest.TestCase):
    def test_bounds(self):
        for sides in (4, 6, 10, 20, 100):
            for _ in range(100):
                self.assertTrue(1 <= roll(sides) <= sides)

    def test_endpoints(self):
        with patch("engine.dice.randbelow", return_value=0):
            self.assertEqual(d100(), 1)
        with patch("engine.dice.randbelow", return_value=99):
            self.assertEqual(d100(), 100)

    def test_invalid(self):
        for value in (0, 1, -1, True, 2.5):
            with self.assertRaises(ValueError):
                roll(value)

if __name__ == "__main__":
    unittest.main()
