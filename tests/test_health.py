import unittest
from engine.health import Health,damage,recover,shock_threshold,unconscious_duration

class HealthTests(unittest.TestCase):
    def test_serious(self):
        s,shock=damage(Health(9,9),5)
        self.assertEqual(s.hp,4)
        self.assertTrue(shock)
        self.assertFalse(damage(Health(9,9),4)[1])
    def test_nonlethal(self):
        s,_=damage(Health(9,9),9,nonlethal=True)
        self.assertEqual(s.status,"staggering")
        s,_=damage(s,1,nonlethal=True)
        self.assertEqual(s.status,"unconscious")
        self.assertEqual(damage(s,1)[0].status,"dead")
    def test_death(self):
        s,_=damage(Health(9,9),9)
        self.assertEqual(recover(s,magical_healing=9).status,"dead")
    def test_recovery(self):
        self.assertEqual(recover(Health(9,6,5),rest_hours=1,magical_healing=2),Health(9,8,2))
    def test_threshold(self):
        self.assertEqual(shock_threshold(15),75)
        self.assertEqual(shock_threshold(15,agony=True),45)
        self.assertEqual(unconscious_duration(15),6)

    def test_weekly(self):
        from unittest.mock import patch
        from engine.health import weekly_recovery
        with patch("engine.dice.roll",return_value=3):
            self.assertEqual(weekly_recovery(Health(9,2),"hospital").hp,8)
            self.assertEqual(weekly_recovery(Health(9,8),"bed").hp,9)
