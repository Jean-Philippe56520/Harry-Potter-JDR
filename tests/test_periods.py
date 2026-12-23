import unittest
from engine.periods import validate_period

class PeriodTests(unittest.TestCase):
    def setUp(self):
        self.calendar = {"p1": {"start":"1983-01-01","end":"1983-03-01","source":"synthetic fixture","closed":True}}
        self.evidence = [{"date":"1983-02-01","success":True,"source":"fixture"}]

    def test_closed_period(self):
        self.assertEqual(validate_period("p1",self.calendar,"1983-03-01",self.evidence),"p1")

    def test_invalid_periods(self):
        for period, now in [("unknown","1983-03-01"),("p1","1983-02-28")]:
            with self.subTest(period=period,now=now), self.assertRaises(ValueError):
                validate_period(period,self.calendar,now,self.evidence)
        for field,value in [("closed",False),("source",""),("start","1983-04-01")]:
            calendar={"p1":{**self.calendar["p1"],field:value}}
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_period("p1",calendar,"1983-03-01",self.evidence)

    def test_invalid_evidence(self):
        for evidence in [[],[{"date":"1982-12-31","success":True,"source":"fixture"}],[{"date":"1983-03-02","success":True,"source":"fixture"}],[{"date":"1983-02-01","success":False,"source":"fixture"}],[{"date":"1983-02-01","success":True,"source":""}]]:
            with self.subTest(evidence=evidence), self.assertRaises(ValueError):
                validate_period("p1",self.calendar,"1983-03-01",evidence)

    def test_transaction_checks_before_roll(self):
        from unittest.mock import patch
        from engine.npc_progression import prepare_calendar_resolution
        from engine.persistence import PATHS
        args=dict(calendar=self.calendar,as_of="1983-02-28",period="p1",evidence=self.evidence,npc_id="test",skill="fixture",score=40,intelligence=15,cap=45)
        docs=dict.fromkeys(PATHS,"synthetic")
        with patch("engine.ledger.roll",side_effect=AssertionError("premature roll")):
            with self.assertRaises(ValueError):
                prepare_calendar_resolution("a"*40,docs,"[]",{},**args)
        with patch("engine.ledger.roll",side_effect=[80,6]):
            _, result, _ = prepare_calendar_resolution("a"*40,docs,"[]",{},**{**args,"as_of":"1983-03-01"})
        self.assertEqual(result["score"],45)
