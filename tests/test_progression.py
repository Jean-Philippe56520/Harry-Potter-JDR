import unittest
from unittest.mock import patch
from engine.progression import learning, experience, school_period

class ProgressionTests(unittest.TestCase):
    def test_learning(self):
        for value,outcome in [(1,"critical"),(65,"success"),(66,"failure"),(100,"fumble")]:
            result=learning(16,15,value)
            self.assertEqual(result.threshold,65)
            self.assertEqual(result.outcome,outcome)

    def test_experience(self):
        with patch("engine.progression.d100",return_value=57), patch("engine.progression.roll",return_value=6):
            self.assertEqual(experience(56,16,90,eligible=True)["score"],63)
            self.assertEqual(experience(57,16,90,eligible=True)["gain"],0)
        with patch("engine.progression.d100",return_value=99), patch("engine.progression.roll",return_value=6):
            self.assertEqual(experience(88,16,90,eligible=True)["gain"],2)

    def test_high_score(self):
        with patch("engine.progression.d100",return_value=16):
            self.assertEqual(experience(90,16,100,eligible=True)["gain"],1)
        with patch("engine.progression.d100",return_value=17):
            self.assertEqual(experience(90,16,100,eligible=True)["gain"],0)

    def test_ineligible(self):
        with patch("engine.progression.d100",side_effect=AssertionError):
            self.assertIsNone(experience(50,16,90,eligible=False)["roll"])
            self.assertIsNone(experience(90,16,90,eligible=True)["roll"])

    def test_school(self):
        with patch("engine.progression.roll",side_effect=lambda sides:sides):
            self.assertEqual([school_period(y) for y in range(1,8)],[7,7,5,5,4,4,4])
