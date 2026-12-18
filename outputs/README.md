# Saved experiment evidence

Start with [the measured report](../reports/RESULTS.md) for interpretation. These folders contain artifacts rather than application source.

| Location | Contents |
|---|---|
| `metrics/retrieval_summary.csv` | Same-sample retrieval baseline aggregates |
| `metrics/qa_summary.json`, `qa_predictions.json` | Final answer metrics and per-question predictions |
| `metrics/experiment_manifest.json` | Seed, sampled IDs, settings and exclusions |
| `metrics/agent_ablation_*.csv` | Paired agent comparison; no demonstrated answer-F1 gain |
| `metrics/comparison_results.json` | Separate developer-case comparison rubric and weak results |
| `metrics/baseline_v1/` | Preserved earlier engineering run; do not overwrite |
| `metrics/discussion_examples.json` | Real trace examples for inspection, not an accuracy estimate |
| `agent_traces/` | Actual plans, tool outputs, decisions, sources and responses |
| `figures/` | Measured charts and actual interface/video screenshots |
| `logs/` | Local logs; only saved test output and Torch provenance are tracked |

Only clearly identified final aggregates should be reported as final results. Source-ID validity, correctness and claim support differ. The [local submission audit](../reports/SUBMISSION_AUDIT.json) also checks downloaded assets intentionally absent from a fresh clone.
