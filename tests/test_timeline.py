import unittest
from engine.timeline import Event, plan_window, recurring_windows

class TimelineTests(unittest.TestCase):
    def test_stop_before_choice(self):
        events=[Event("later","1983-10-04T15:00","routine"),Event("choice","1983-10-04T14:00","choice",requires_player=True),Event("first","1983-10-04T13:00","routine")]
        planned,stop=plan_window("1983-10-04T12:00","1983-10-04T16:00",events,fougue=0)
        self.assertEqual([x.id for x in planned],["first"])
        self.assertEqual(stop.id,"choice")

    def test_fougue_and_unconfirmed(self):
        events=[Event("unknown","1983-10-04T12:00","deadline",confirmed=False),Event("roll","1983-10-04T13:00","check",important_roll=True)]
        for points in range(1,6):
            self.assertEqual(plan_window("1983-10-04T12:00","1983-10-04T16:00",events,fougue=points)[1].id,"roll")
        self.assertEqual(len(plan_window("1983-10-04T12:00","1983-10-04T16:00",events,fougue=0)[0]),1)

    def test_recurring(self):
        schedule=[{"activity":"fixture","days":[2],"start":"17:00","end":"18:00","status":"habitual_adjustable"}]
        result=recurring_windows(schedule,"1983-10-04T12:00","1983-10-11T18:00")
        self.assertEqual(len(result),2)
        self.assertEqual(result[0]["status"],"habitual_adjustable")


    def test_campaign_schedule_read_only(self):
        from engine.timeline import campaign_window
        from copy import deepcopy
        state = {"lucius":{"fougue":0},"schedule":{"recurring":[
            {"activity":"study","days":[2],"start":"17:00","end":"18:00","status":"habitual_adjustable"},
            {"activity":"club","days":[2],"start":"16:00","end":"17:00","status":"reconfirm"}],
            "deadlines":[{"relative":"next class","status":"pending"}]}}
        before = deepcopy(state)
        result = campaign_window(state,"1983-10-04T12:00","1983-10-04T19:00")
        self.assertEqual(result["stop"].at,"1983-10-04T17:00:00")
        self.assertEqual(len(result["pending"]),2)
        self.assertEqual(state,before)

    def test_simultaneous_stop_precedes_routine(self):
        events = [Event("a-routine","1983-10-04T14:00","routine"), Event("z-choice","1983-10-04T14:00","choice",requires_player=True)]
        planned, stop = plan_window("1983-10-04T12:00","1983-10-04T16:00",events,fougue=0)
        self.assertEqual(planned, [])
        self.assertEqual(stop.id, "z-choice")


    def test_calendar_and_quidditch_references_never_execute(self):
        import json
        from pathlib import Path
        from copy import deepcopy
        from engine.timeline import campaign_window
        root = Path(__file__).resolve().parents[1] / "campaign"
        state = json.loads((root / "state_candidate.json").read_text(encoding="utf-8"))
        calendar = json.loads((root / "school_calendar_reference.json").read_text(encoding="utf-8"))
        before = deepcopy((state, calendar))
        result = campaign_window(state,"1983-11-05T00:00","1983-12-23T23:59",calendar=calendar)
        refs = {item["id"]:item for item in result["pending"] if "kind" in item}
        self.assertEqual(refs["first-match"]["status"],"prepared_not_announced")
        self.assertEqual(refs["xp-16"]["status"],"requires_attested_closure")
        self.assertEqual(refs["christmas"]["status"],"planning_only")
        self.assertNotIn("xp-31",refs)
        self.assertTrue(all(event.kind not in ("quidditch","experience","holiday") for event in result["planned"]))
        self.assertEqual((state,calendar),before)


    def test_school_participation(self):
        import json
        from pathlib import Path
        from copy import deepcopy
        from engine.timeline import campaign_window
        state = json.loads((Path(__file__).resolve().parents[1] / "campaign/state_candidate.json").read_text(encoding="utf-8"))
        before = deepcopy(state)
        result = campaign_window(state, "1983-10-08T13:00", "1983-10-08T16:00")
        pending = {item["id"]: item for item in result["pending"] if "id" in item}
        self.assertEqual(pending["ordinary-classes"]["status"], "timetable_unattested")
        self.assertEqual(pending["mmm-membership"]["status"], "member_session_reconfirm")
        self.assertEqual(pending["duel-membership"]["status"], "not_admitted")
        self.assertTrue(any(item.get("activity") == "MMM" and item["status"] == "reconfirm" for item in result["pending"]))
        self.assertIsNone(result["stop"])
        self.assertEqual(result["planned"], [])
        self.assertEqual(state, before)


class StructuredSchoolParticipationTest(unittest.TestCase):
    def test_school_participation_uses_structured_data(self):
        from engine.timeline import school_participation
        state = {"schedule": {"school_participation": [{"id": "custom", "kind": "club", "status": "pending"}]}}
        result = school_participation(state)
        self.assertEqual(result, state["schedule"]["school_participation"])
        result[0]["status"] = "changed"
        self.assertEqual(state["schedule"]["school_participation"][0]["status"], "pending")
        self.assertEqual(school_participation({"schedule": {}}), [])


class LearningTimelineTests(unittest.TestCase):
    def test_candidate_learning_slots(self):
        import json
        from pathlib import Path
        from copy import deepcopy
        from engine.timeline import campaign_window
        state = json.loads((Path(__file__).resolve().parents[1] / "campaign/state_candidate.json").read_text(encoding="utf-8"))
        before = deepcopy(state)
        result = campaign_window(state, "1983-10-10T00:00", "1983-10-16T23:59")
        slots = result["learning"]
        for track, minutes in (("ancrage",240),("contre_maledictions",120),("nouveaux_sorts",120)):
            self.assertEqual(sum(x["available_minutes"] for x in slots if track in x["tracks"]), minutes)
        self.assertEqual(len({x["id"] for x in slots}),len(slots))
        self.assertTrue(all(x["requires_resolution"] for x in slots))
        self.assertEqual(state,before)

    def test_partial_slot_and_stop(self):
        from engine.timeline import campaign_window
        state = {"lucius":{"fougue":0},"schedule":{"deadlines":[],"recurring":[
            {"activity":"study","days":[2],"start":"17:00","end":"18:00",
             "status":"habitual_adjustable","learning_tracks":["study"]}]}}
        result = campaign_window(state,"1983-10-04T16:00","1983-10-04T17:30")
        self.assertEqual(result["stop"].kind,"learning")
        self.assertEqual(result["learning"][0]["available_minutes"],30)
