# Verified CLI example

Run the bundled synthetic case from the repository root.

```sh
python evaluate.py example.json --k 3
```

## Output

```json
{
  "k": 3,
  "means": {
    "baseline": {
      "recall": 0.5,
      "rr": 0.5,
      "ndcg": 0.36089352909568095
    },
    "candidate": {
      "recall": 1.0,
      "rr": 0.8333333333333334,
      "ndcg": 0.8769765845238192
    }
  },
  "regressions": [
    "scope-exception"
  ],
  "queries": [
    {
      "query": "filing-deadline",
      "baseline": {
        "recall": 0.5,
        "rr": 0.5,
        "ndcg": 0.08268058728704288
      },
      "candidate": {
        "recall": 1.0,
        "rr": 1.0,
        "ndcg": 1.0
      },
      "ndcg_delta": 0.9173194127129571
    },
    {
      "query": "reporting-format",
      "baseline": {
        "recall": 0.0,
        "rr": 0.0,
        "ndcg": 0.0
      },
      "candidate": {
        "recall": 1.0,
        "rr": 1.0,
        "ndcg": 1.0
      },
      "ndcg_delta": 1.0
    },
    {
      "query": "scope-exception",
      "baseline": {
        "recall": 1.0,
        "rr": 1.0,
        "ndcg": 1.0
      },
      "candidate": {
        "recall": 1.0,
        "rr": 0.5,
        "ndcg": 0.6309297535714575
      },
      "ndcg_delta": -0.36907024642854247
    }
  ]
}
```

## Automation

`--fail-on-regression` — Exit with status 1 when any query loses nDCG.
