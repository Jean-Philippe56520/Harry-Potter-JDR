import unittest
from engine.school_transition import plan_transition

class TransitionTests(unittest.TestCase):
    def test_explicit_transition(self):
        old = {"a": {"school_year": 2, "rank": "x"}, "b": {"school_year": 7}}
        new = plan_transition(old, closed=True, decisions={"a": "promote", "b": "graduate"})
        self.assertEqual(new["a"], {"school_year": 3, "rank": "x"})
        self.assertIsNone(new["b"]["school_year"])
        self.assertEqual(old["a"]["school_year"], 2)

    def test_guards(self):
        old = {"a": {"school_year": 7}}
        for closed, decisions in [(False, {"a": "graduate"}), (True, {}), (True, {"a": "promote"})]:
            with self.assertRaises(ValueError):
                plan_transition(old, closed=closed, decisions=decisions)

    def test_unknown_year(self):
        with self.assertRaises(ValueError):
            plan_transition({"a": {}}, closed=True, decisions={"a": "retain"})

    def test_attested_annual_closure(self):
        from engine.school_transition import plan_attested_transition
        path="campaign/06_JOURNAL.md"
        ref={"path":path,"quote":"Annual closure fixture"}
        closure={"kind":"annual","closed":True,"date":"1984-06-30","source":ref,"closure_source":ref}
        args=dict(decisions={"a":"promote"},documents={path:ref["quote"]},as_of="1984-07-01")
        old={"a":{"school_year":2}}
        self.assertEqual(plan_attested_transition(old,closure=closure,**args)["a"]["school_year"],3)
        for invalid in ({"kind":"secondary"},{"closed":False},{"date":"1984-07-02"},{"closure_source":{"path":path,"quote":"absent"}}):
            with self.assertRaises(ValueError):
                plan_attested_transition(old,closure={**closure,**invalid},**args)
        self.assertEqual(old["a"]["school_year"],2)

    def test_annual_transaction_once(self):
        import json
        from engine.school_transition import prepare_annual_transition
        from engine.persistence import PATHS
        from engine.complete_save import OPERATIONS_PATH
        docs=dict.fromkeys(PATHS,"Annual closure fixture")
        ref={"path":PATHS[1],"quote":"Annual closure fixture"}
        closure={"kind":"annual","closed":True,"date":"1984-06-30","school_year":1983,"source":ref,"closure_source":ref}
        updated={k:v+"\nTransition fixture" for k,v in docs.items()}
        args=dict(decisions={"a":"promote"},closure=closure,as_of="1984-07-01",expected_head="a"*40,documents=docs,updated_documents=updated,old_ledger="[]",old_operations={})
        old={"a":{"name":"Test","school_year":2}}
        result,tx=prepare_annual_transition(old,**args)
        self.assertEqual(result["a"]["school_year"],3)
        ops=json.loads(tx.files[OPERATIONS_PATH])
        self.assertTrue(ops["annual-transition-1983"]["applied"])
        with self.assertRaises(ValueError):
            prepare_annual_transition(old,**{**args,"old_operations":ops})
        self.assertEqual(old["a"]["school_year"],2)

    def test_roster_consistency(self):
        from engine.school_transition import verify_transition_rosters, documented_school_years
        before="| Identité | Année | Rang actuel |\n|---|---|---|\n| Test | 2e | Initié |"
        after=before.replace("2e","3e")
        old={"a":{"name":"Test","school_year":2}}
        new={"a":{"name":"Test","school_year":3}}
        self.assertEqual(verify_transition_rosters(old,new,before,after),new)
        for records, updated in ((old,before),({},after)):
            with self.assertRaises(ValueError):
                verify_transition_rosters(records,new,before,updated)
        with self.assertRaises(ValueError):
            documented_school_years(before+"\n\n| Maison | Poste | Élève | Année |\n| S | P | Test | 4e |")

    def test_continuing_roster_omission(self):
        from engine.school_transition import verify_transition_rosters
        before = "| Identité | Année | Rang actuel |\n|---|---|---|\n| Test | 2e | Initié |"
        old = {"a":{"name":"Test","school_year":2}}
        new = plan_transition(old, closed=True, decisions={"a":"promote"})
        with self.assertRaises(ValueError):
            verify_transition_rosters(old,new,before,"")
        self.assertEqual(verify_transition_rosters(old,new,before,"",documented_removals=["test"]),new)
        departed = plan_transition(old, closed=True, decisions={"a":"leave"})
        self.assertEqual(verify_transition_rosters(old,departed,before,""),departed)

    def test_annual_growth(self):
        from engine.school_transition import annual_growth
        attrs = dict(FOR=12,CON=11,TAI=11,INT=16,POU=15,PER=13,APP=12,DEX=12)
        for year in range(1,8):
            result = annual_growth(attrs, completed_year=year, closed=True)
            self.assertEqual(result["attributes"]["FOR"],12+int(year<=5))
            self.assertEqual(result["max_hp"],11+int(year<=5))
            self.assertEqual(result["damage_bonus"],"1d3" if year<=5 else "0")
            self.assertEqual(result["idea"],80)
            self.assertEqual(result["luck"],75)
        with self.assertRaises(ValueError):
            annual_growth(attrs, completed_year=2, closed=False)
        old = {"a":{"school_year":5,"attributes":attrs,"hp":8}}
        new = plan_transition(old, closed=True, decisions={"a":"promote"})
        self.assertEqual(new["a"]["max_hp"],12)
        self.assertEqual(new["a"]["hp"],8)
        self.assertEqual(attrs["FOR"],12)

    def test_annual_allocation(self):
        from engine.progression import annual_allocation, evolving_cap
        skills = {"library":{"score":50,"cap":60},"potions":{"score":20,"cap":45}}
        args = dict(budget=8, allocations={"library":3}, unlocks=["Latin"], confirmed=True, eligible=["library"])
        result = annual_allocation(skills, **args)
        self.assertEqual(result["spent"],8)
        self.assertEqual(result["remaining"],0)
        self.assertEqual(result["skills"]["library"]["score"],53)
        self.assertEqual(skills["library"]["score"],50)
        for change in ({"budget":7},{"confirmed":False},{"allocations":{"potions":1}},{"allocations":{"library":11}},{"unlocks":["Latin","Latin"]}):
            with self.assertRaises(ValueError):
                annual_allocation(skills, **{**args,**change})
        self.assertEqual(evolving_cap(35,3),55)
        self.assertEqual(evolving_cap(70,7),100)

    def test_sports_season(self):
        from engine.school_transition import prepare_sports_season
        from engine.state_validation import HOUSES
        from itertools import combinations
        path = "campaign/06_JOURNAL.md"
        ref = {"path":path,"quote":"Closure and start fixture"}
        closure = dict(kind="annual",closed=True,date="1984-06-30",school_year=1983,source=ref,closure_source=ref)
        start = dict(kind="scenario_start",started=True,date="1984-09-01",school_year=1984,source=ref,closure_source=ref)
        roster = [dict(name=h+str(i),house=h,reserve=i>=7,captain=i==0,year=3) for h in HOUSES for i in range(10)]
        fixtures = list(combinations(sorted(HOUSES),2))
        cup = dict.fromkeys(HOUSES,42)
        old = {"results":[{"score":150}]}
        args = dict(closure=closure,start=start,documents={path:ref["quote"]},as_of="1984-09-01")
        result = prepare_sports_season(cup,old,roster,fixtures,**args)
        self.assertEqual(result["archive"]["quidditch"],old)
        self.assertEqual(result["cup"],dict.fromkeys(HOUSES,0))
        self.assertEqual(result["quidditch"]["results"],[])
        self.assertEqual(cup,dict.fromkeys(HOUSES,42))
        for team, games in ((roster[:-1],fixtures),(roster,fixtures[:-1])):
            with self.assertRaises(ValueError):
                prepare_sports_season(cup,old,team,games,**args)
        with self.assertRaises(ValueError):
            prepare_sports_season(cup,old,roster,fixtures,**{**args,"as_of":"1984-08-31"})
