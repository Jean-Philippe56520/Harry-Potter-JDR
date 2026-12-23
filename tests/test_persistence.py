import unittest
from engine.persistence import PATHS,prepare,fingerprint

class PersistenceTests(unittest.TestCase):
    def test_prepare(self):
        old=dict(zip(PATHS,("etat","journal","secret")))
        new=dict(zip(PATHS,("etat2","journal\nappend","secret2")))
        tx=prepare("op1","a"*40,old,new)
        new[PATHS[0]]="changed"
        self.assertEqual(tx.files[PATHS[0]],"etat2")
        with self.assertRaises(TypeError):
            tx.files[PATHS[0]]="changed"
    def test_reject(self):
        old=dict.fromkeys(PATHS,"old")
        with self.assertRaises(ValueError):
            prepare("op1","a"*40,old,dict.fromkeys(PATHS,"new"))
        with self.assertRaises(ValueError):
            prepare("op1","a"*40,old,{})
    def test_hash(self):
        self.assertNotEqual(fingerprint("a"),fingerprint("b"))
