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
