import unittest
from unittest.mock import patch
from engine.magic import threshold, cast, innate

class MagicTests(unittest.TestCase):
    def test_thresholds(self):
        self.assertEqual(threshold(60,15),45)
        self.assertEqual(threshold(60,15,affinity=True),55)
        self.assertEqual(threshold(60,15,wand="borrowed"),15)
        self.assertEqual(threshold(60,15,wand="none"),-30)
        self.assertEqual(threshold(20,15,preschool_power=16),33)
        self.assertEqual(threshold(60,15,preschool_power=16),45)
    def test_cast(self):
        self.assertEqual(cast(60,15,value=45).outcome,"success")
        self.assertEqual(cast(60,15,value=46).outcome,"failure")
    def test_innate(self):
        with patch("engine.magic.d100",side_effect=AssertionError):
            self.assertEqual(innate(30),{"success":True,"roll":None,"margin":None})
        self.assertEqual(innate(30,opposed=True,value=20)["margin"],10)
        self.assertEqual(innate(30,opposed=True,value=90)["margin"],0)
        self.assertTrue(innate(30,opposed=True,value=100)["success"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            threshold(60,15,wand="invalid")
        with self.assertRaises(ValueError):
            innate(30,value=20)

    def test_silent(self):
        from engine.magic import silent_cast
        self.assertEqual(silent_cast(80,10,value=40).threshold,40)
        self.assertEqual(silent_cast(80,10,value=40,wand="none").threshold,-35)
