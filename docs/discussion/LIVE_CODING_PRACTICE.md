# Live coding rehearsal

Load the launcher environment first: `. .\scripts\environment.ps1`.

| Change | Where | Expected effect and check |
|---|---|---|
| Change `top_k` from 5 to 3 | `ResearchAgent(index, top_k=3)` or UI slider | Less context and lower latency; may miss evidence. Inspect returned chunk IDs and Recall@5 protocol before comparing results. |
| Change chunk size 220 → 180 | `chunk_paper(..., max_tokens=180, overlap=40)` | More windows, less context per chunk. Index cache key includes text, so vectors rebuild. Keep below MiniLM's 256-token limit. |
| Switch retrieval method | `.run(..., method='bm25')` | Exact-term ranking replaces semantic+lexical fusion. Try a paraphrased question. |
| Raise cosine threshold .25 → .40 | `ResearchAgent(..., threshold=.40)` | More evidence may be rejected; lexical overlap can still accept evidence. Explain this OR condition. |
| Add a comparison dimension | Add `'limitations': 'What limitations and future work are discussed?'` in `COMPARISON_FIELDS` | Adds one retrieval/check subtask per paper; inspect plan length and missing-field status. |
| Disable retries | `ResearchAgent(..., max_retries=0)` | Missing evidence leads directly to abstention. Compare trace with the one-retry version. |
| Change RRF constant 60 → 30 | `reciprocal_rank_fusion(..., constant=30)` | Gives top positions more relative influence. Re-run validation, not test tuning. |
| Change answer length | `LocalGenerator.generate(..., max_new_tokens=...)` | Longer outputs cost more CPU time and may introduce unsupported claims. |

## A small practice session

1. Explain raw paper → paragraph → chunk → vector → ranking → verification → answer.
2. Run `& $NlpPython -m pytest -m "not integration" -q`.
3. Make one change above, run an example and inspect the trace.
4. Explain a tradeoff and revert the practice change.

Do not claim that a valid citation proves a sentence is true. Point to the actual supporting text and explain any gap.
