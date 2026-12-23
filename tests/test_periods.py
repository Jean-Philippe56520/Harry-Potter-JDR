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
