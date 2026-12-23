import unittest
from unittest.mock import patch
from engine.combat import damage_bonus,brawl_damage,dodge,knockout_threshold
from engine.checks import resolve

class CombatTests(unittest.TestCase):
    def test_bonus(self):
        with patch("engine.combat.roll",return_value=3):
            self.assertEqual([damage_bonus(n,1) for n in (23,24,32,40)],[0,3,3,6])
    def test_brawl(self):
        with patch("engine.combat.roll",return_value=4):
            self.assertEqual(brawl_damage(12,11,critical=True,armor=1),3)
        with patch("engine.combat.roll",return_value=1):
            self.assertEqual(brawl_damage(12,11),0)
    def test_dodge(self):
        self.assertEqual(dodge(resolve(58,46),resolve(60,45)),"second")
    def test_knockout(self):
        self.assertEqual(knockout_threshold(7,3),45)

    def test_independent_critical(self):
        with patch("engine.combat.roll",side_effect=[4,3]) as die:
            self.assertEqual(brawl_damage(12,11,critical=True),3)
            self.assertEqual(die.call_count,2)
