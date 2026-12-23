import unittest
from unittest.mock import patch
from engine.protection import duration, physical_damage, magical_protection

class ProtectionTests(unittest.TestCase):
    def test_duration(self):
        with patch("engine.protection.roll",return_value=8):
            self.assertEqual(duration(),10)
            self.assertEqual(duration(extreme=True),12)
    def test_damage(self):
        self.assertEqual(physical_damage(5),3)
        self.assertEqual(physical_damage(5,extreme=True),2)
        self.assertEqual(physical_damage(1),0)
    def test_magic(self):
        self.assertEqual(magical_protection(15),{"attacker_power":7.5,"extra_power_save":True})
        self.assertEqual(magical_protection(16,killing_curse=True),{"attacker_power":16,"extra_power_save":False})
