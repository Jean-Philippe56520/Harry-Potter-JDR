import unittest
from unittest.mock import patch
from engine.potions import potion_check, eternal_malus

class PotionTests(unittest.TestCase):
    @patch("engine.checks.d100", return_value=45)
    def test_threshold(self, dice):
        result = potion_check(70, -30, 5)
        self.assertEqual(result.threshold, 45)
        self.assertEqual(result.outcome, "success")
        dice.assert_called_once()
    @patch("engine.checks.d100", return_value=96)
    def test_fumble(self, dice):
        self.assertEqual(potion_check(100, -10).outcome, "fumble")
    @patch("engine.checks.d100", return_value=1)
    def test_critical(self, dice):
        self.assertEqual(potion_check(30, -60).outcome, "critical")
    @patch("engine.checks.d100")
    def test_invalid(self, dice):
        for malus in (None, True, 10):
            with self.assertRaises(ValueError):
                potion_check(50, malus)
        dice.assert_not_called()
    def test_eternal(self):
        self.assertEqual(eternal_malus(3), -60)
        with self.assertRaises(ValueError):
            eternal_malus(0)

    def test_perfect_variable(self):
        from engine.potions import perfect_variable
        self.assertEqual(perfect_variable(1, 6, 2), 8)
        self.assertEqual(perfect_variable(2, 4, -2), 6)
        with self.assertRaises(ValueError):
            perfect_variable(0, 6)
