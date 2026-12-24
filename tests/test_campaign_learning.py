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
