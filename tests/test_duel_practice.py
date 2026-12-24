import unittest
from engine.school_transition import duel_practice_eligible

class DuelPracticeTests(unittest.TestCase):
    def test_eligibility(self):
        for year in range(1,8):
            args = dict(school_year=year, closed=True, personal_practice=False, official_club_practice=False, mj_confirmed=True)
            self.assertFalse(duel_practice_eligible(**args))
            self.assertTrue(duel_practice_eligible(**dict(args, personal_practice=True)))
            self.assertFalse(duel_practice_eligible(**dict(args, personal_practice=True, mj_confirmed=False)))
            self.assertFalse(duel_practice_eligible(**dict(args, personal_practice=True, closed=False)))
            if year < 3:
                with self.assertRaises(ValueError):
                    duel_practice_eligible(**dict(args, official_club_practice=True))
            else:
                self.assertTrue(duel_practice_eligible(**dict(args, official_club_practice=True)))
