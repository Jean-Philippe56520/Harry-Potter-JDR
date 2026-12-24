import unittest
from engine.campaign_learning import learning_request
from engine.operations import resolve_once, mark_applied
from engine.ledger import Ledger

class CampaignLearningTests(unittest.TestCase):
    def setUp(self):
        self.state = {"lucius":{"fougue":0},"schedule":{"deadlines":[],"recurring":[
            {"activity":"study","days":[2],"start":"17:00","end":"18:00",
             "status":"habitual_adjustable","learning_tracks":["study"]}]}}
        self.options = dict(slot_id="routine-1983-10-04-0",track="study",minutes=60,
                            intelligence=16,penalty=15,prerequisites_confirmed=True,
                            attendance_confirmed=True,important_roll=True)

    def request(self, **changes):
        return learning_request(self.state,"1983-10-04T17:00","1983-10-04T18:00",
                                **{**self.options, **changes})

    def test_replay_and_application(self):
        ledger, operations = Ledger(), {}
        request = self.request()
        result = resolve_once(request,ledger,operations)
        original = ledger.serialize()
        self.assertEqual(resolve_once(request,ledger,operations),result)
        self.assertEqual(ledger.serialize(),original)
        with self.assertRaises(ValueError):
            resolve_once(self.request(minutes=30),ledger,operations)
        mark_applied(request["id"],operations)
        with self.assertRaises(ValueError):
            mark_applied(request["id"],operations)

    def test_guards(self):
        for changes in ({"minutes":61},{"prerequisites_confirmed":False},
                        {"attendance_confirmed":False},{"track":"unknown"}):
            with self.assertRaises(ValueError):
                self.request(**changes)
        self.state["lucius"]["fougue"]=1
        with self.assertRaises(ValueError):
            self.request()


    def test_document_application(self):
        import json
        from unittest.mock import patch
        from engine.campaign_learning import prepare_learning_application
        from engine.persistence import PATHS
        from engine.complete_save import OPERATIONS_PATH
        from engine.save import LEDGER_PATH
        from engine.session import prepare_resolution
        docs = dict.fromkeys(PATHS, "old state")
        req = self.request()
        with patch("engine.ledger.roll", return_value=42) as die:
            result, tx = prepare_resolution(req, "a"*40, docs, "[]", {})
            ops = json.loads(tx.files[OPERATIONS_PATH])
            ledger = tx.files[LEDGER_PATH]
            args = dict(state_before="old state", state_after="new state",
                        consequences="Validated fictional study", old_ledger=ledger,
                        old_operations=ops)
            applied = prepare_learning_application(req, "b"*40, docs, **args)
            self.assertEqual(applied.files[PATHS[0]], "new state")
            self.assertTrue(applied.files[PATHS[1]].startswith(docs[PATHS[1]]))
            self.assertIn(req["id"], applied.files[PATHS[2]])
            self.assertEqual(applied.files[LEDGER_PATH], ledger)
            self.assertFalse(ops[req["id"]]["applied"])
            new_ops = json.loads(applied.files[OPERATIONS_PATH])
            self.assertTrue(new_ops[req["id"]]["applied"])
            with self.assertRaises(ValueError):
                prepare_learning_application(req, "c"*40, docs,
                    **{**args, "old_operations":new_ops})
            with self.assertRaises(ValueError):
                prepare_learning_application(self.request(minutes=30), "b"*40, docs, **args)
            with self.assertRaises(ValueError):
                prepare_learning_application(req, "b"*40, docs,
                    **{**args, "state_before":"absent"})
            die.assert_called_once_with(100)

    def test_a6_delegation(self):
        from unittest.mock import patch
        for points in (1, 2, 3):
            self.state["lucius"]["fougue"] = points
            with self.assertRaises(ValueError):
                self.request(accelerated=True, fougue_decision=True, fougue_authority="mj")
        for points in (4, 5):
            self.state["lucius"]["fougue"] = points
            for changes in ({"accelerated":False}, {"risky":True}, {"important_roll":False}):
                with self.assertRaises(ValueError):
                    self.request(**{**dict(accelerated=True, fougue_decision=True,
                                           fougue_authority="mj"), **changes})
            req = self.request(accelerated=True, fougue_decision=True, fougue_authority="mj")
            ledger, ops = Ledger(), {}
            with patch("engine.ledger.roll", return_value=82) as die:
                result = resolve_once(req, ledger, ops)
                self.assertEqual(result, {"remaining":points-1,"original":82,"reversed":28})
                self.assertEqual(resolve_once(req, ledger, ops), result)
                with self.assertRaises(ValueError):
                    resolve_once(self.request(accelerated=True, fougue_decision=False,
                                              fougue_authority="mj"), ledger, ops)
                die.assert_called_once_with(100)
            self.assertEqual(self.request(accelerated=True, fougue_decision=False,
                                          fougue_authority="mj")["action"], "learning")

    def test_a6_application(self):
        import json
        from unittest.mock import patch
        from engine.campaign_learning import prepare_learning_application
        from engine.persistence import PATHS
        from engine.complete_save import OPERATIONS_PATH
        from engine.save import LEDGER_PATH
        from engine.session import prepare_resolution
        self.state["lucius"]["fougue"] = 4
        req = self.request(accelerated=True, fougue_decision=True, fougue_authority="mj")
        docs = dict.fromkeys(PATHS, "Fougue 4/5")
        with patch("engine.ledger.roll", return_value=82) as die:
            _, tx = prepare_resolution(req, "a"*40, docs, "[]", {})
            args = dict(state_before="Fougue 4/5", state_after="Fougue 3/5",
                        consequences="Validated fictional study",
                        old_ledger=tx.files[LEDGER_PATH],
                        old_operations=json.loads(tx.files[OPERATIONS_PATH]))
            with self.assertRaises(ValueError):
                prepare_learning_application(req, "b"*40, docs, **args)
            with self.assertRaises(ValueError):
                prepare_learning_application(req, "b"*40, docs, invert=True,
                    **{**args, "state_after":"Fougue 2/5"})
            applied = prepare_learning_application(req, "b"*40, docs, invert=True, **args)
            self.assertIn("d100 28", applied.files[PATHS[1]])
            self.assertIn("aggravated False", applied.files[PATHS[1]])
            self.assertEqual(applied.files[PATHS[0]], "Fougue 3/5")
            self.assertEqual(applied.files[LEDGER_PATH], tx.files[LEDGER_PATH])
            with self.assertRaises(ValueError):
                prepare_learning_application(req, "c"*40, docs, invert=False,
                    **{**args, "old_operations":json.loads(applied.files[OPERATIONS_PATH])})
            die.assert_called_once_with(100)
