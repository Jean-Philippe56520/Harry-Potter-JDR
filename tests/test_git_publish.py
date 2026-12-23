import unittest
from unittest.mock import Mock
from engine.persistence import PATHS,prepare
from engine.git_publish import publish

class PublishTests(unittest.TestCase):
    def test_publish(self):
        old=dict.fromkeys(PATHS,"old")
        tx=prepare("op1","a"*40,old,old)
        move=Mock(return_value=True)
        result=publish(tx,head=lambda:"a"*40,tree=lambda h,e:"tree",commit=lambda *a:"b"*40,move=move,read=lambda c,p:old[p])
        self.assertEqual(result,"b"*40)
        move.assert_called_once_with("b"*40,"a"*40)
    def test_conflict(self):
        old=dict.fromkeys(PATHS,"old")
        tx=prepare("op1","a"*40,old,old)
        tree=Mock()
        with self.assertRaises(RuntimeError):
            publish(tx,head=lambda:"b"*40,tree=tree,commit=None,move=None,read=None)
        tree.assert_not_called()
