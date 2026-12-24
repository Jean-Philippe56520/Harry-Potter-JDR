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
