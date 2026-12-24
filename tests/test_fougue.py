import unittest
from unittest.mock import patch
from engine.fougue import reverse_d100, spend_and_roll, choose, award

class FougueTests(unittest.TestCase):
    def test_reverse(self):
        for a,b in [(71,17),(1,10),(10,1),(100,100),(99,99)]:
            self.assertEqual(reverse_d100(a),b)
        for a in range(1,101):
            self.assertEqual(reverse_d100(reverse_d100(a)),a)

    def test_spend(self):
        with patch("engine.fougue.d100",return_value=71):
            attempt=spend_and_roll(2)
            self.assertEqual(attempt.remaining,1)
            self.assertEqual(choose(attempt,35,True)[0].roll,17)
            self.assertEqual(choose(attempt,35,True)[0].outcome,"success")
            self.assertTrue(choose(attempt,35,False)[1])

    def test_empty(self):
        with patch("engine.fougue.d100",side_effect=AssertionError):
            with self.assertRaises(ValueError):
                spend_and_roll(0)

    def test_award(self):
        self.assertEqual(award(4,critical=True,passionate=True,combat=False),5)
        self.assertEqual(award(5,critical=True,passionate=True,combat=False),5)
        self.assertEqual(award(2,critical=True,passionate=True,combat=True),2)
        self.assertEqual(award(2,critical=True,passionate=False,combat=False),2)
        self.assertEqual(award(2,critical=False,passionate=True,combat=False),2)

    def test_attested_scenario_reset(self):
        from engine.fougue import scenario_start_reserve
        path="campaign/06_JOURNAL.md"
        ref={"path":path,"quote":"Closure fixture"}
        next_ref={"path":path,"quote":"Start fixture"}
        closure={"kind":"annual","closed":True,"school_year":1983,"date":"1984-07-01","source":ref,"closure_source":ref}
        start={"kind":"scenario_start","started":True,"school_year":1984,"date":"1984-09-01","source":next_ref,"closure_source":next_ref}
        args=dict(closure=closure,start=start,documents={path:"Closure fixture\nStart fixture"},as_of="1984-09-01")
        for points in range(6):
            self.assertEqual(scenario_start_reserve(points,**args),1)
        for changes in ({"closure":{**closure,"kind":"secondary"}},{"start":{**start,"started":False}},{"as_of":"1984-08-31"},{"documents":{path:"Closure fixture"}},{"start":{**start,"school_year":1985}}):
            with self.assertRaises(ValueError):
                scenario_start_reserve(3,**{**args,**changes})

    def test_scenario_reset_transaction_once(self):
        import json
        from engine.fougue import prepare_scenario_reset
        from engine.persistence import PATHS
        from engine.complete_save import OPERATIONS_PATH
        ref={"path":PATHS[1],"quote":"Closure fixture"}
        next_ref={"path":PATHS[1],"quote":"Start fixture"}
        closure={"kind":"annual","closed":True,"school_year":1983,"date":"1984-07-01","source":ref,"closure_source":ref}
        start={"kind":"scenario_start","started":True,"school_year":1984,"date":"1984-09-01","source":next_ref,"closure_source":next_ref}
        docs=dict.fromkeys(PATHS,"Closure fixture\nStart fixture")
        docs[PATHS[0]] += "\nFougue4/5"
        updated={k:v+"\nFougue: 1" for k,v in docs.items()}
        updated[PATHS[0]]=docs[PATHS[0]].replace("Fougue4/5","Fougue1/5")
        args=dict(closure=closure,start=start,as_of="1984-09-01",expected_head="a"*40,documents=docs,updated_documents=updated,old_ledger="[]",old_operations={})
        result,tx=prepare_scenario_reset(4,**args)
        self.assertEqual(result,1)
        ops=json.loads(tx.files[OPERATIONS_PATH])
        self.assertEqual(ops["scenario-fougue-1984"]["result"],{"fougue":1})
        self.assertTrue(ops["scenario-fougue-1984"]["applied"])
        with self.assertRaises(ValueError):
            prepare_scenario_reset(0,**{**args,"old_operations":ops})
        with self.assertRaises(ValueError):
            prepare_scenario_reset(4,**{**args,"updated_documents":docs})
        self.assertEqual(args["old_operations"],{})
        with self.assertRaises(ValueError):
            prepare_scenario_reset(4,**{**args,"updated_documents":{**updated,PATHS[0]:docs[PATHS[0]]}})
