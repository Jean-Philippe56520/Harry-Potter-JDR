import copy
import json
import unittest
from pathlib import Path
from engine.state_validation import validate

class StateValidationTests(unittest.TestCase):
    def setUp(self):
        self.state = json.loads((Path(__file__).resolve().parents[1] / "campaign/state_candidate.json").read_text(encoding="utf-8"))

    def test_candidate(self):
        self.assertEqual(validate(self.state), [])

    def test_invalid_states(self):
        for mutate in (
            lambda s: s["lucius"].update(fougue=999),
            lambda s: s["lucius"]["money"]["personal"].update(G=-1),
            lambda s: s["lucius"]["magic"]["spells"].append(copy.deepcopy(s["lucius"]["magic"]["spells"][0])),
            lambda s: s["slytherin"]["members"][0].update(superior=s["slytherin"]["members"][0]["name"]),
            lambda s: s["quidditch"]["roster"].pop(),
            lambda s: s["lucius"].update(rank="Primus"),
        ):
            candidate = copy.deepcopy(self.state)
            mutate(candidate)
            self.assertTrue(validate(candidate))

if __name__ == "__main__":
    unittest.main()
