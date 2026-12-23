import unittest
from engine.save import prepare_save,LEDGER_PATH
from engine.persistence import PATHS
from engine.ledger import Ledger

class SaveTests(unittest.TestCase):
    def test_joint(self):
        docs=dict.fromkeys(PATHS,"old")
        l=Ledger()
        l.resolve("one",secret=True)
        tx=prepare_save("op","a"*40,docs,docs,"[]",l)
        self.assertEqual(len(tx.files),4)
        self.assertEqual(Ledger.load(tx.files[LEDGER_PATH]).public(),())
        with self.assertRaises(ValueError):
            prepare_save("op","a"*40,docs,docs,l.serialize(),Ledger())
