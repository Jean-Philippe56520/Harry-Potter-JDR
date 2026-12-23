import unittest
from engine.cohorts import cohort_members

class CohortTests(unittest.TestCase):
    def test_known_only(self):
        records = [{"name": "A", "facts": {"school_year": {"value": 2}, "house": {"value": "X"}}},
                   {"name": "B", "facts": {}},
                   {"name": "C", "facts": {"school_year": {"value": 2}}}]
        self.assertEqual(cohort_members(records, school_year=2), ("A", "C"))
        self.assertEqual(cohort_members(records, school_year=2, house="X"), ("A",))
    def test_invalid_year(self):
        with self.assertRaises(ValueError):
            cohort_members([], school_year=8)
