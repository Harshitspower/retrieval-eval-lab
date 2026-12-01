import unittest
from evaluate import compare, scores


class Metrics(unittest.TestCase):
    def test_perfect(self):
        self.assertEqual(scores(["a", "b"], {"a": 3, "b": 1}, 2),
                         {"rr": 1, "ndcg": 1, "recall": 1})

    def test_cutoff_and_unjudged(self):
        result = scores(["unknown", "a", "b"], {"a": 3, "b": 1}, 2)
        self.assertEqual(result["recall"], 0.5)
        self.assertEqual(result["rr"], 0.5)

    def test_known_discount(self):
        from math import log2
        self.assertAlmostEqual(scores(["x", "a"], {"a": 3}, 2)["ndcg"], 1 / log2(3))

    def test_missing_query_counts(self):
        case = {"judgments": {"q": {"d": 1}}, "baseline": {"q": ["d"]}, "candidate": {}}
        report = compare(case, 3)
        self.assertEqual(report["regressions"], ["q"])
        self.assertEqual(report["means"]["candidate"]["recall"], 0)

    def test_bad_input(self):
        for docs, judgments, k in [(["a", "a"], {"a": 1}, 2), ([], {"a": 0}, 1),
                                  ([], {"a": True}, 1), ([], {"a": 1}, 0)]:
            with self.subTest(docs=docs, k=k), self.assertRaises(ValueError):
                scores(docs, judgments, k)
