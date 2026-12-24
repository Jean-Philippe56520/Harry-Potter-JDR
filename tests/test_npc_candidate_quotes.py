import unittest
from engine.npc_candidate import verify_candidate_quotes

class CandidateQuoteTests(unittest.TestCase):
    def test_exact_quote_required(self):
        blob="a"*40
        path="campaign/05_ETAT_ACTUEL.md"
        fact={"value":"fixture","as_of":"1983-10-04","source":{"path":path,"quote":"attested"}}
        doc={"schema_version":1,"status":"candidate_not_authoritative","source":{"path":path,"blob":blob,"revision":40},"records":[{"name":"Fixture","depth":"B","facts":{"objective:test":fact}}]}
        self.assertIn("fixture",verify_candidate_quotes(doc,"attested",source_blob=blob))
        with self.assertRaises(ValueError):
            verify_candidate_quotes(doc,"absent",source_blob=blob)

    def test_private_chronicle_quote(self):
        blob="a"*40
        path="campaign/05_ETAT_ACTUEL.md"
        fact={"value":"fixture","as_of":"1983-10-04","source":{"path":"campaign/09_CHRONIQUE_MJ.md","quote":"private fixture"}}
        doc={"schema_version":1,"status":"candidate_not_authoritative","source":{"path":path,"blob":blob,"revision":40},"records":[{"name":"Fixture","depth":"B","facts":{"continuity":fact}}]}
        self.assertIn("fixture",verify_candidate_quotes(doc,"state",source_blob=blob,chronicle_text="private fixture"))
        for text in (None,"absent"):
            with self.assertRaises(ValueError):
                verify_candidate_quotes(doc,"private fixture",source_blob=blob,chronicle_text=text)
