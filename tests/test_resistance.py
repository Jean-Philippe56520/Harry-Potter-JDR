import unittest
from unittest.mock import patch
from engine.resistance import resistance

class ResistanceTests(unittest.TestCase):
    def test_thresholds(self):
        for a,p,t in [(16,12,70),(16,16,50),(14,18,30),(45,53,10),(19,10,95),(10,19,5)]:
            self.assertEqual(resistance(a,p,50).threshold,t)

    def test_automatic(self):
        with patch("engine.resistance.d100",side_effect=AssertionError("No roll expected")):
            for a,p,expected in [(20,10,True),(30,10,True),(10,20,False),(10,30,False)]:
                result=resistance(a,p)
                self.assertEqual(result.success,expected)
                self.assertIsNone(result.roll)

    def test_boundaries(self):
        self.assertTrue(resistance(16,12,70).success)
        self.assertFalse(resistance(16,12,71).success)
        self.assertTrue(resistance(10,19,5).success)
        self.assertFalse(resistance(10,19,6).success)

    def test_invalid(self):
        for value in (0,101,True,2.5):
            with self.assertRaises(ValueError):
                resistance(16,12,value)

if __name__ == "__main__":
    unittest.main()
