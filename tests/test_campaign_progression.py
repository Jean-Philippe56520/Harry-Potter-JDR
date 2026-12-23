import unittest
from unittest.mock import patch
from engine.campaign_progression import prepare_campaign_progression
from engine.persistence import PATHS

class CampaignProgressionTests(unittest.TestCase):
    def test_open_period_blocks_both_actions(self):
        for action in ("experience", "school_period"):
            with self.subTest(action=action), patch("engine.ledger.roll", side_effect=AssertionError("premature roll")):
                with self.assertRaises(ValueError):
                    prepare_campaign_progression({"action":action,"id":"fixture"}, "a"*40,
                        dict.fromkeys(PATHS,"fixture"), "[]", {},
                        calendar={"p1":{"start":"1983-09-01","end":"1983-12-21","source":"fixture","closed":False}},
                        as_of="1983-12-22",period="p1",
                        evidence=[{"date":"1983-10-01","success":True,"source":"fixture"}])
