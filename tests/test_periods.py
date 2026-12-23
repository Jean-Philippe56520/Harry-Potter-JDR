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

    def test_projected_weeks_never_close(self):
        from engine.periods import week_bounds, project_experience_deadlines
        self.assertEqual(week_bounds("1983-09-01",1),("1983-09-01","1983-09-07"))
        self.assertEqual(week_bounds("1983-09-01",16),("1983-12-15","1983-12-21"))
        rows=project_experience_deadlines("1983-09-01",{"experience_weeks":[16,31,46]},source="fixture")
        self.assertEqual([x["week"] for x in rows],[16,31,46])
        self.assertTrue(all(x["closed"] is False for x in rows))
        for week in (0,53,True):
            with self.assertRaises(ValueError):
                week_bounds("1983-09-01",week)

    def test_attested_loader(self):
        from engine.periods import load_attested_periods
        row={"id":"school-1983-p1","start":"1983-09-01","end":"1983-12-21",
             "source":"fixture","closure_source":"fixture","status":"attested","closed":True}
        self.assertEqual(load_attested_periods([row],"1983-12-22")[row["id"]],row)
        self.assertEqual(load_attested_periods([],"1983-10-04"),{})
        for records in ([{**row,"status":"planning_only"}],[{**row,"closure_source":""}],
                        [row,row],[row,{**row,"id":"school-1983-p2"}]):
            with self.assertRaises(ValueError):
                load_attested_periods(records,"1983-12-22")
        with self.assertRaises(ValueError):
            load_attested_periods([row],"1983-10-04")

    def test_documentary_sources(self):
        from engine.periods import verify_documentary_sources
        path="campaign/06_JOURNAL.md"
        ref={"path":path,"quote":"fixture closure"}
        row={"source":ref,"closure_source":ref}
        self.assertEqual(verify_documentary_sources([row],{path:"fixture closure"}),[row])
        for bad in ({}, {path:"different text"}):
            with self.assertRaises(ValueError):
                verify_documentary_sources([row],bad)
        with self.assertRaises(ValueError):
            verify_documentary_sources([{**row,"closure_source":"fixture"}],{path:"fixture closure"})
