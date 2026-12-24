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
