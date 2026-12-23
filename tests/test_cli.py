import unittest
from unittest.mock import patch
from engine.cli import execute
from engine.ledger import Ledger

class CliTests(unittest.TestCase):
    def test_check(self):
        ledger=Ledger()
        with patch("engine.ledger.roll",return_value=42) as die:
            request={"action":"check","id":"test","threshold":50}
            self.assertEqual(execute(request,ledger)["outcome"],"success")
            self.assertEqual(execute(request,ledger)["roll"],42)
            die.assert_called_once_with(100)
    def test_spell(self):
        with patch("engine.ledger.roll",return_value=20):
            result=execute({"action":"spell","id":"spell","spell":{"skill":60,"penalty":30}},Ledger())
            self.assertEqual(result["threshold"],30)

    def test_registered_actions(self):
        ledger=Ledger()
        with patch("engine.ledger.roll",return_value=3) as die:
            self.assertTrue(execute({"action":"resistance","active":10,"passive":10,"id":"r"},ledger)["success"])
            self.assertTrue(execute({"action":"resistance","active":20,"passive":10,"id":"auto"},ledger)["success"])
            req={"action":"initiative","id":"i","initiative":{"dexterity":12,"kind":"silent"}}
            self.assertEqual(execute(req,ledger)["score"],18)
            self.assertEqual(execute(req,ledger)["die"],3)
            self.assertEqual(execute({"action":"learning","id":"l","learning":{"intelligence":16,"penalty":20}},ledger)["threshold"],60)
            self.assertEqual(die.call_count,3)

    def test_progression_and_fougue(self):
        ledger=Ledger()
        with patch("engine.ledger.roll",side_effect=[42,80,4,3]) as die:
            self.assertEqual(execute({"action":"fougue","id":"f","points":2},ledger),{"remaining":1,"original":42,"reversed":24})
            req={"action":"experience","id":"xp","score":50,"intelligence":16,"cap":80,"eligible":True}
            self.assertEqual(execute(req,ledger)["gain"],5)
            self.assertEqual(execute(req,ledger)["score"],55)
            self.assertEqual(execute({"action":"school_period","id":"school","years_taught":3},ledger)["gain"],4)
            self.assertEqual(die.call_count,4)

    def test_health_and_extreme(self):
        ledger=Ledger()
        with patch("engine.ledger.roll",return_value=3) as die:
            req={"action":"weekly_recovery","id":"heal","health":{"maximum":9,"hp":2},"mode":"hospital"}
            self.assertEqual(execute(req,ledger)["health"]["hp"],8)
            self.assertEqual(execute(req,ledger)["health"]["hp"],8)
            self.assertEqual(die.call_count,2)
            result=execute({"action":"extreme","id":"spell","formula":{"classic":40,"improved":30,"extreme":50},"mastery":{"mastered":True,"extreme":True},"spell":{"skill":70}},ledger)
            self.assertEqual(result["threshold"],20)
            self.assertEqual(execute({"action":"protection_duration","id":"shield","extreme":True},ledger)["hours"],7)

    def test_brawl_replay(self):
        ledger=Ledger()
        req={"action":"brawl_damage","id":"hit","combat":{"strength":12,"size":11,"critical":True}}
        with patch("engine.ledger.roll",side_effect=[4,3]) as die:
            self.assertEqual(execute(req,ledger)["damage"],3)
            self.assertEqual(execute(req,ledger)["damage"],3)
            self.assertEqual(die.call_count,2)

    def test_innate_and_silent(self):
        ledger=Ledger()
        with patch("engine.ledger.roll",return_value=42) as die:
            self.assertTrue(execute({"action":"innate","id":"i","skill":60},ledger)["success"])
            self.assertEqual(die.call_count,0)
            self.assertEqual(execute({"action":"innate","id":"io","skill":60,"opposed":True},ledger)["margin"],18)
            self.assertEqual(execute({"action":"silent","id":"s","spell":{"skill":80,"penalty":20}},ledger)["threshold"],30)

    def test_opposition_replay(self):
        from engine.operations import resolve_once
        ledger, ops = Ledger(), {}
        req = {"action":"opposition","id":"opp","first_threshold":58,"second_threshold":60}
        with patch("engine.ledger.roll",side_effect=[46,45]) as die:
            result = resolve_once(req,ledger,ops)
            self.assertEqual(result["winner"],"second")
            self.assertEqual(resolve_once(req,Ledger.load(ledger.serialize()),ops),result)
            self.assertEqual(die.call_count,2)
        self.assertEqual(len(ledger.public()),2)

    def test_invalid_opposition_no_roll(self):
        with patch("engine.ledger.roll") as die:
            with self.assertRaises(ValueError):
                execute({"action":"opposition","id":"opp","first_threshold":58,"second_threshold":60,"tie":"invalid"},Ledger())
            die.assert_not_called()
