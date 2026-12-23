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

    def test_attested_gateway(self):
        from engine.campaign_progression import prepare_attested_progression, prepare_attested_npc
        row={"id":"school-1983-p1","start":"1983-09-01","end":"1983-12-21",
             "source":{"path":PATHS[1],"quote":"fixture"},"closure_source":{"path":PATHS[1],"quote":"fixture"},"status":"attested","closed":True}
        args=dict(records=[row],as_of="1983-12-22",period=row["id"],
                  evidence=[{"date":"1983-10-01","success":True,"source":"fixture"}])
        base=("a"*40,dict.fromkeys(PATHS,"fixture"),"[]",{})
        req={"action":"experience","id":"fixture","score":40,"intelligence":15,"cap":45,"eligible":True}
        npc=dict(npc_id="fixture",skill="skill",score=40,intelligence=15,cap=45)
        with patch("engine.ledger.roll",side_effect=AssertionError("premature roll")):
            with self.assertRaises(ValueError):
                prepare_attested_progression(req,*base,**{**args,"records":[]})
            with self.assertRaises(ValueError):
                prepare_attested_npc(*base,**{**args,"records":[]},**npc)
        with patch("engine.ledger.roll",side_effect=AssertionError("premature roll")):
            invalid={**args,"records":[{**row,"closure_source":{"path":PATHS[1],"quote":"absent"}}]}
            with self.assertRaises(ValueError):
                prepare_attested_progression(req,*base,**invalid)
            with self.assertRaises(ValueError):
                prepare_attested_npc(*base,**invalid,**npc)
        with patch("engine.ledger.roll",side_effect=[80,6]):
            result,_=prepare_attested_progression(req,*base,**args)
        self.assertEqual(result["score"],45)
        with patch("engine.ledger.roll",side_effect=[80,6]):
            _,result,_=prepare_attested_npc(*base,**args,**npc)
        self.assertEqual(result["score"],45)
