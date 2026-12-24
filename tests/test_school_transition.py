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


    def test_integrated_new_year(self):
        import json
        from itertools import combinations
        from engine.school_transition import prepare_annual_transition, prepare_new_year
        from engine.persistence import PATHS
        from engine.complete_save import OPERATIONS_PATH
        from engine.state_validation import HOUSES
        docs = dict.fromkeys(PATHS,"Closure fixture")
        docs[PATHS[0]] += "\nFougue 4/5"
        ref = {"path":PATHS[1],"quote":"Closure fixture"}
        closure = dict(kind="annual",closed=True,date="1984-06-30",school_year=1983,source=ref,closure_source=ref)
        mid = {k:v+"\nPromotion fixture" for k,v in docs.items()}
        attrs = dict(FOR=8,CON=11,TAI=7,INT=16,POU=16,PER=13,APP=15,DEX=12)
        promoted, tx = prepare_annual_transition({"a":{"name":"Test","school_year":2,"attributes":attrs}},decisions={"a":"promote"},closure=closure,as_of="1984-07-01",expected_head="a"*40,documents=docs,updated_documents=mid,old_ledger="[]",old_operations={})
        self.assertEqual(promoted["a"]["max_hp"],10)
        ops = json.loads(tx.files[OPERATIONS_PATH])
        mid[PATHS[1]] += "\nStart fixture"
        ref2 = {"path":PATHS[1],"quote":"Start fixture"}
        start = dict(kind="scenario_start",started=True,date="1984-09-01",school_year=1984,source=ref2,closure_source=ref2)
        updated = {**mid,PATHS[0]:mid[PATHS[0]].replace("4/5","1/5"),PATHS[1]:mid[PATHS[1]]+"\nAllocation and sports fixture"}
        roster = [dict(name=h+str(i),house=h,reserve=i>=7,captain=i==0,year=3) for h in HOUSES for i in range(10)]
        args = dict(closure=closure,start=start,as_of="1984-09-01",expected_head="b"*40,documents=mid,updated_documents=updated,old_ledger="[]",old_operations=ops,cup=dict.fromkeys(HOUSES,42),old_sports={"results":[150]},roster=roster,fixtures=list(combinations(sorted(HOUSES),2)),skills={"library":{"score":50,"cap":60}},allocation=dict(budget=3,allocations={"library":3},unlocks=[],confirmed=True,eligible=["library"]),points=4)
        result, saved = prepare_new_year(**args)
        self.assertEqual(result["allocation"]["skills"]["library"]["score"],53)
        self.assertEqual(result["sports"]["archive"]["quidditch"]["results"],[150])
        self.assertEqual(result["fougue"],1)
        final = json.loads(saved.files[OPERATIONS_PATH])
        self.assertTrue(final["new-year-1984"]["applied"])
        self.assertEqual(final["annual-transition-1983"],ops["annual-transition-1983"])
        for invalid in ({},final):
            with self.assertRaises(ValueError):
                prepare_new_year(**{**args,"old_operations":invalid})

        from unittest.mock import patch
        from engine.ledger import Ledger
        prodigies = dict(present=dict.fromkeys(HOUSES,0),
                        eligible={h:{1:[],7:[]} for h in HOUSES},
                        continuing={h:[] for h in HOUSES}, source=ref2)
        from engine.npc_registry import NPCRegistry, load_active_registry
        registry = load_active_registry(args['expected_head'], lambda path, sha: self.fail('Unexpected read'), [])
        with patch('engine.ledger.roll') as roll:
            for invalid_registry in (NPCRegistry(), load_active_registry('c'*40, lambda path, sha: None, [])):
                with self.assertRaises(ValueError):
                    prepare_new_year(**args, prodigies=prodigies, npc_registry=invalid_registry)
            roll.assert_not_called()
        with self.assertRaises(ValueError):
            prepare_new_year(**args, prodigies=prodigies)
        with patch("engine.ledger.roll", return_value=1):
            result, saved = prepare_new_year(**args, prodigies=prodigies, npc_registry=registry)
        self.assertNotIn("prodigies", result)
        final = json.loads(saved.files[OPERATIONS_PATH])
        private = final["new-year-1984"]["result"]
        self.assertEqual(set(private["prodigies"]), set(HOUSES))
        self.assertEqual({k:v for k,v in private.items() if k != "prodigies"}, result)
        self.assertEqual(final["annual-transition-1983"],ops["annual-transition-1983"])
        with self.assertRaises(ValueError):
            prepare_new_year(**{**args,"old_operations":final},prodigies=prodigies)


    def test_continuing_prodigies(self):
        from engine.prodigies import validate_present
        path = "campaign/09_CHRONIQUE_MJ.md"
        source = {"path":path,"quote":"Synthetic roster"}
        docs = {path:source["quote"]}
        records = {"pj":{"name":"Fixture PJ","house":"Serpentard","school_year":3,"prodigy":True},
                   "old":{"name":"Graduate","house":"Serpentard","school_year":None,"prodigy":True}}
        present = {"Serpentard":1}
        continuing = {"Serpentard":["Fixture PJ"]}
        eligible = {"Serpentard":{1:[],7:[]}}
        self.assertTrue(validate_present(present,continuing,eligible,records,source=source,documents=docs))
        for counts, names, candidates in (({"Serpentard":0},{"Serpentard":[]},eligible),
            (present,continuing,{"Serpentard":{1:["Fixture PJ"],7:[]}}),
            (present,{"Serpentard":["Graduate"]},eligible)):
            with self.assertRaises(ValueError):
                validate_present(counts,names,candidates,records,source=source,documents=docs)


    def test_known_prodigy_omission(self):
        from engine.npc_registry import NPCRegistry
        from engine.prodigies import verify_known_prodigies
        registry = NPCRegistry()
        npc = registry.register("fixture", "Fixture", "C")
        for key, value in (("prodigy", True), ("school_year", 3), ("house", "Serpentard")):
            npc.establish(key, value, as_of="1984-09-01", source="fixture")
        record = {"name":"Fixture", "prodigy":True, "school_year":3, "house":"Serpentard"}
        self.assertTrue(verify_known_prodigies(registry, {"fixture":record}))
        for invalid in ({}, {"fixture":{**record,"prodigy":False}}, {"fixture":{**record,"school_year":2}}):
            with self.assertRaises(ValueError):
                verify_known_prodigies(registry, invalid)
