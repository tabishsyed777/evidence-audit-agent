import unittest
import core

class DomainTests(unittest.TestCase):
    def test_corroboration(self):
        rows=core.read(core.DEFAULT)[:1]
        rows.append({**rows[0],"id":"corroboration"})
        got=core.answer(rows,"audit archive window = 30 days @ r1")
        self.assertEqual(got["answer"],"supported")
        self.assertEqual(len(got["citations"]),2)

    def test_invalid_claim(self):
        self.assertIsNone(core.answer(core.read(core.DEFAULT),"audit archive window @ r1")["answer"])

    def test_challenge_queries(self):
        rows=core.validate(core.read(core.DEFAULT))
        for query,expected in core.read(core.DEFAULT.parent.parent/"qa/challenge.json"):
            with self.subTest(query=query):
                self.assertEqual(core.answer(rows,query)["answer"],expected)
