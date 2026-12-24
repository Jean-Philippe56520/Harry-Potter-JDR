import unittest
import json
from engine.campaign_learning import prepare_study_hours
from engine.persistence import PATHS
from engine.complete_save import OPERATIONS_PATH
from engine.save import LEDGER_PATH

class StudyHoursTests(unittest.TestCase):
    def test_record_once_without_roll(self):
        state = {"lucius":{"fougue":2},"schedule":{"deadlines":[],"recurring":[
            {"activity":"study","days":[2],"start":"17:00","end":"18:00",
             "status":"habitual_adjustable","learning_tracks":["theory"]}]}}
        args = dict(slot_id="routine-1983-10-04-0",track="theory",minutes=60,
                    attendance_confirmed=True,state_before="1 hour",
                    state_after="2 hours",consequences="Theory only",
                    old_ledger="[]",old_operations={})
        docs = dict.fromkeys(PATHS,"1 hour")
        def run(**changes):
            return prepare_study_hours(state,"1983-10-04T17:00","1983-10-04T18:00",
                "a"*40,docs,**{**args,**changes})
        tx = run(private_consequences="PRIVATE_TEST_MARKER")
        self.assertNotIn("PRIVATE_TEST_MARKER", tx.files[PATHS[0]])
        self.assertNotIn("PRIVATE_TEST_MARKER", tx.files[PATHS[1]])
        self.assertIn("PRIVATE_TEST_MARKER", tx.files[PATHS[2]])
        self.assertEqual(tx.files[PATHS[0]],"2 hours")
        self.assertEqual(json.loads(tx.files[LEDGER_PATH]),[])
        ops = json.loads(tx.files[OPERATIONS_PATH])
        self.assertTrue(ops["learning-routine-1983-10-04-0"]["applied"])
        for changes in ({"old_operations":ops},{"minutes":61},{"attendance_confirmed":False}):
            with self.assertRaises(ValueError):
                run(**changes)
