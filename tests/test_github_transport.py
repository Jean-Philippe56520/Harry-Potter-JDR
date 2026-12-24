import unittest
from unittest.mock import Mock
from engine.github_transport import GitHubTransport

class TransportTests(unittest.TestCase):
    def setUp(self):
        self.git = GitHubTransport("owner/repo", "test", "dummy")
        self.git._call = Mock()

    def test_tree_uses_parent_tree(self):
        self.git._call.side_effect = [{"tree":{"sha":"base"}},{"sha":"new"}]
        self.assertEqual(self.git.tree("parent", []), "new")
        self.git._call.assert_called_with("POST","/git/trees",{"base_tree":"base","tree":[]})

    def test_conflict(self):
        self.git._call.return_value = {"object":{"sha":"other"}}
        self.assertFalse(self.git.move("new","old"))
        self.assertEqual(self.git._call.call_count,1)

    def test_nonforced_move(self):
        self.git._call.side_effect = [{"object":{"sha":"old"}},{"parents":[{"sha":"old"}]},{"object":{"sha":"new"}}]
        self.assertTrue(self.git.move("new","old"))
        self.git._call.assert_called_with("PATCH","/git/refs/heads/test",{"sha":"new","force":False})

    def test_read(self):
        self.git._call.return_value = {"encoding":"base64","content":"YWJj"}
        self.assertEqual(self.git.read("sha","a/b"),"abc")
