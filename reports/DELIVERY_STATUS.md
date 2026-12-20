# ResearchLens — actual delivery status

**Team:** Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).

## Observed software status

- Software audit ready: **True**.
- Final notebook: **ResearchLens_Final.ipynb**, at the project root.
- Executed notebook cells: **9/9**; error outputs: **0**.
- Source files mirrored in the notebook: **19**; source snapshot matches actual files: **True**.
- Core code: `src/`; web app: `app/streamlit_app.py`.
- Browser checks passed: **7**.
- All model SHA-256 checks passed: **True**.
- Final sample disjoint from the inspected first test sample: **True**.
- Actual videos found: **demo\ResearchLens_Demo.webm**.
- Recording fully decoded without errors: **True**; duration: **00:05:00.00**. Decode checks do not replace watching the whole video.

Test output:

```text
.............................                                            [100%]
29 passed in 75.59s (0:01:15)
```

## Implemented

Official QASPER ingestion/audit, PDF extraction, conservative preprocessing, tokenizer-based section windows, TF-IDF/BM25/MiniLM/FAISS/RRF retrieval, local Qwen RAG, explicit context provenance/source-ID checks, bounded agent plans/tools/retries, traces, summaries/comparison workflows, Streamlit UI, reproducible metrics, tests and a documented executed notebook with full core-source appendix.

## Quality limitations still present

- Final QA: **50** cases; Exact Match **0.0600**; token F1 **0.1334**. Generation remains weak.
- Separate generated comparison concept coverage: **0.0000** over **3** developer cases. Retrieval/table availability does not establish synthesis accuracy.
- The final paired agent ablation does not demonstrate an answer-F1 improvement.
- Context-reference validity is not claim entailment; heuristic relevance, OCR/tables/equations and small-sample evaluation remain limitations.
- CPU-only Torch is installed; CUDA inference is not claimed.

## Remaining human work

Review names/IDs and actual contribution record; confirm registration/idea form; study the whole system; rehearse live modifications; review the real video/add narration if needed; check upload limits; upload the chosen bundle through the university portal and attend discussion.

`submission_complete=False` in the JSON audit means these human/university obligations are not certified. It does not override the separately reported software status.

## Handoff and submission files

- `START_HERE.md` — orientation and exact locations.
- `docs/project/PROJECT_WALKTHROUGH.md` — detailed implementation and rationale.
- `docs/handoff/HANDOFF_CHECKLIST.md` — done/not-done, submission and discussion checklist.
- `docs/handoff/TEAMMATE_CONTINUATION_PROMPT.md` — human message plus AI continuation prompt.
- `docs/discussion/VIVA_PREPARATION.md` and `docs/discussion/LIVE_CODING_PRACTICE.md` — discussion preparation.
- `reports/RESULTS.md` — measured results and errors.
- `reports/ResearchLens_Submission.zip` — full bundle after packaging, including models.
- `reports/ResearchLens_Code_And_Notebook.zip` — smaller bundle after packaging, requiring model preparation.

Neither ZIP is automatically uploaded. The handout deadline was **19 December 2026, 11:59 PM Cairo time**. Confirm current submission arrangements with the course.
