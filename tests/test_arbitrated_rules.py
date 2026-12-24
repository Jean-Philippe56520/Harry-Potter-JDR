import unittest
from engine.arbitrated_rules import *

class ArbitrationRulesTests(unittest.TestCase):
    def test_gain(self):
        self.assertEqual(nonnegative_gain(-1), 0)
        self.assertEqual(rounded_gain(5, 2, 3), 3)
    def test_glue_fog(self):
        self.assertEqual(glue_release_threshold(12), 36)
        self.assertEqual(glue_release_threshold(12, extreme=True), 48)
        self.assertEqual(fog_effect(16, 13, 2, extreme=True), {"radius":48,"observation_threshold":13,"hours":4})
    def test_effects(self):
        self.assertEqual(titillando(extreme=True), {"damage":3,"nonlethal":False,"penalty":-70})
        self.assertFalse(charm_available(9, 5, 5))
        self.assertTrue(charm_available(10, 5, 5))
        self.assertEqual(resistance_interval(80), (1,80))
        self.assertIsNone(resistance_interval(0))
        self.assertEqual(duel_practice_bonus(7), 5)
        self.assertEqual(animagus_creation_cost(), 2)
