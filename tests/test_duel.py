import unittest
from unittest.mock import patch
from engine.duel import initiative, order_key

class DuelTests(unittest.TestCase):
    def test_priority(self):
        kinds=["extreme","classic","silent","protection","innate"]
        results={k:initiative(12,k,value=3) for k in kinds}
        self.assertEqual(sorted(kinds,key=lambda k:order_key(results[k])),["innate","protection","silent","classic","extreme"])
    def test_modifiers(self):
        self.assertEqual(initiative(15,"silent",2,value=5).score,25)
        self.assertEqual(initiative(15,"extreme",2,value=5).score,19)
    def test_random(self):
        with patch("engine.duel.roll",return_value=6):
            self.assertEqual(initiative(12,"classic").score,18)
    def test_invalid(self):
        for v in (0,7,True):
            with self.assertRaises(ValueError):
                initiative(12,"classic",value=v)
    def test_tie(self):
        self.assertEqual(order_key(initiative(12,"classic",value=4)),order_key(initiative(13,"classic",value=3)))

    def test_fougue_initiative(self):
        from engine.duel import reroll_initiative
        initial = initiative(12,"classic",value=5)
        with patch("engine.duel.roll",return_value=1):
            result, remaining = reroll_initiative(initial,2)
            self.assertEqual((result.score,result.die,remaining),(15,1,1))
        with patch("engine.duel.roll",side_effect=AssertionError):
            with self.assertRaises(ValueError):
                reroll_initiative(initial,0)
