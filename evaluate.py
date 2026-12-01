"""Compare two ranked retrieval runs on the same labeled queries."""
import argparse
import json
from math import log2
from pathlib import Path
from statistics import mean


def scores(ranking, judgments, k):
    if type(k) is not int or k < 1:
        raise ValueError("k must be a positive integer")
    if not isinstance(ranking, list) or any(not isinstance(x, str) or not x for x in ranking):
        raise ValueError("rankings must contain document IDs")
    if len(set(ranking)) != len(ranking):
        raise ValueError("duplicate document in ranking")
    if not isinstance(judgments, dict) or any(type(g) is not int or g not in (0, 1, 2, 3)
                                              for g in judgments.values()):
        raise ValueError("relevance grades must be integers from 0 to 3")
    positive = sum(g > 0 for g in judgments.values())
    if not positive:
        raise ValueError("each query needs at least one relevant document")
    grades = [judgments.get(doc, 0) for doc in ranking[:k]]
    hits = [rank for rank, grade in enumerate(grades, 1) if grade > 0]

    def dcg(values):
        return sum((2 ** grade - 1) / log2(rank + 1) for rank, grade in enumerate(values, 1))

    ideal = sorted(judgments.values(), reverse=True)[:k]
    return {"recall": len(hits) / positive, "rr": 1 / hits[0] if hits else 0.0,
            "ndcg": dcg(grades) / dcg(ideal)}


def compare(case, k):
    labels = case["judgments"]
    if not labels:
        raise ValueError("no labeled queries")
    runs = [case[name] for name in ("baseline", "candidate")]
    if any(set(run) - set(labels) for run in runs):
        raise ValueError("run contains an unknown query")
    rows = []
    for query, judgments in sorted(labels.items()):
        old, new = (scores(run.get(query, []), judgments, k) for run in runs)
        rows.append({"query": query, "baseline": old, "candidate": new,
                     "ndcg_delta": new["ndcg"] - old["ndcg"]})
    summary = {run: {metric: mean(r[run][metric] for r in rows)
                     for metric in ("recall", "rr", "ndcg")} for run in ("baseline", "candidate")}
    return {"k": k, "means": summary, "regressions": [r["query"] for r in rows if r["ndcg_delta"] < 0],
            "queries": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("--k", type=int, default=3)
    parser.add_argument("--fail-on-regression", action="store_true", help="Exit 1 if any query loses nDCG")
    args = parser.parse_args()
    try:
        report = compare(json.loads(args.case.read_text(encoding="utf-8")), args.k)
        print(json.dumps(report, indent=2))
        if args.fail_on_regression and report["regressions"]:
            raise SystemExit(1)
    except (ValueError, KeyError, OSError, TypeError) as exc:
        parser.exit(2, f"Invalid evaluation case: {exc}\n")
