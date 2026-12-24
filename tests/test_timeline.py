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
