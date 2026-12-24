import unittest
from unittest.mock import patch
from engine.mj_interface import resolve_for_mj, player_view

class MJInterfaceTests(unittest.TestCase):
    def call(self, request):
        return resolve_for_mj(request, expected_head="a", head=None, read=None,
                              tree=None, commit=None, move=None)

    @patch("engine.mj_interface.run_transaction", return_value=({"roll": 42}, "saved"))
    def test_public_and_private(self, run):
        for secret in (True, False):
            result = self.call({"id":"test", "action":"check", "secret":secret})
            self.assertEqual(player_view(result), None if secret else {"roll":42})
            self.assertEqual(result["saved"], "saved")

    @patch("engine.mj_interface.run_transaction")
    def test_reject_unsafe_requests(self, run):
        for req in ({"id":"test","action":"check"},
                    {"id":"npc-test","action":"check","secret":False},
                    {"id":"test","action":"plan_window","secret":False}):
            with self.assertRaises(ValueError):
                self.call(req)
        run.assert_not_called()

    @patch("engine.mj_interface.run_transaction", side_effect=RuntimeError("save failed"))
    def test_no_result_on_failed_save(self, run):
        with self.assertRaises(RuntimeError):
            self.call({"id":"test","action":"check","secret":False})

    @patch("engine.mj_interface.run_transaction")
    def test_stale_context(self, run):
        def simulate(prepare, **kwargs):
            return prepare("b", {}, "", {})
        run.side_effect = simulate
        with self.assertRaisesRegex(ValueError, "Stale"):
            self.call({"id":"test","action":"check","secret":False})
