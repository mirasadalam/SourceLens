import unittest
from model import Index


class SearchTests(unittest.TestCase):
    def test_ranking(self):
        index = Index("docs")
        for query, expected in [("refund invoice", "billing.md §1"), ("reset password", "access.md §1"),
                                ("file formats", "files.md §1"), ("code expiry verification", "access.md §2")]:
            with self.subTest(query=query):
                self.assertEqual(index.search(query)[0][1], expected)

    def test_abstention(self):
        self.assertFalse(Index("docs").search("what is superconductivity"))

    def test_limit(self):
        self.assertEqual(len(Index("docs").search("after", 1)), 1)
