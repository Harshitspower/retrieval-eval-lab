# Retrieval Eval Lab

A retrieval change can improve average performance while making a specific question harder to answer. This offline evaluation compares two ranked lists against the same relevance judgments and names every query whose ranking got worse.

## Try it

```sh
python evaluate.py example.json --k 3
python -m unittest -v
```

In the fictional example, the candidate finds the current circular and the reporting format. It also moves the scope exception from first to second place. Mean recall improves from **0.50 to 1.00**, while the report flags `scope-exception` for review. A team can use that query to inspect exactly what a ranking change traded away.

## How it works

| Input or metric | Interpretation |
| --- | --- |
| `judgments` | Query ID -> document ID -> relevance grade from 0 to 3. |
| `baseline` and `candidate` | Ordered document IDs for each query. A missing query receives an empty ranking. |
| Recall@k | Fraction of all known relevant documents returned in the first k positions. |
| RR@k | Reciprocal rank of the first relevant result in the cutoff. The aggregate is MRR@k. |
| nDCG@k | Discounted graded relevance relative to the best ordering of the labeled documents. |

The evaluator scores the same query set on both sides and gives each query equal weight. Unjudged documents receive grade zero, which can understate quality when the labels are incomplete. The included rankings and judgments are synthetic. Measuring a deployed RAG system requires held-out questions, independently reviewed labels and recorded retrieval outputs.

Python 3.11+ and the standard library. [Harshit's engineering portfolio](https://github.com/Harshitspower)

[View the verified CLI example and its output](docs/example-output.md).
