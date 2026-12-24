import unittest
from unittest.mock import patch
from engine.ledger import Ledger
from engine.prodigies import plan_renewal

class RenewalTests(unittest.TestCase):
    def setUp(self):
        houses = ("Gryffondor", "Serpentard", "Serdaigle", "Poufsouffle")
        self.present = dict.fromkeys(houses, 0)
        self.eligible = {h: {1: [], 7: []} for h in houses}

    def plan(self, ledger, year=1984):
        return plan_renewal(ledger, school_year=year, present=self.present,
                            eligible=self.eligible, transition_confirmed=True)

    @patch("engine.ledger.roll", side_effect=lambda sides: sides)
    def test_secret_replay_and_capacity(self, roll):
        self.eligible["Serpentard"][7] = ["Fixture pupil"]
        ledger = Ledger()
        result = self.plan(ledger)
        self.assertEqual(result["Serpentard"]["slots"], [
            {"year": 7, "compatible_capacity": True},
            {"year": 7, "compatible_capacity": False}])
        self.assertEqual(ledger.public(), ())
        self.assertEqual(roll.call_count, 12)
        self.assertEqual(self.plan(Ledger.load(ledger.serialize())), result)
        self.assertEqual(roll.call_count, 12)

    @patch("engine.ledger.roll")
    def test_historical_and_invalid_rejected_before_roll(self, roll):
        with self.assertRaises(ValueError):
            self.plan(Ledger(), 1983)
        self.eligible["Serpentard"][7] = ["Same", "same"]
        with self.assertRaises(ValueError):
            self.plan(Ledger())
        roll.assert_not_called()

    @patch("engine.ledger.roll", return_value=1)
    def test_existing_retained(self, roll):
        self.present["Serpentard"] = 3
        result = self.plan(Ledger())
        self.assertEqual(result["Serpentard"]["present"], 3)
        self.assertEqual(result["Serpentard"]["slots"], [])
        self.assertEqual(roll.call_count, 4)
