"""Human-readable status derived from the actual audit and measured artifacts."""
import json
from src.config import ROOT, OUTPUTS


def main():
    audit = json.loads((ROOT/'reports/SUBMISSION_AUDIT.json').read_text(encoding='utf-8'))
    qa = json.loads((OUTPUTS/'metrics/qa_summary.json').read_text(encoding='utf-8'))
    comparisons = json.loads((OUTPUTS/'metrics/comparison_results.json').read_text(encoding='utf-8'))['summary']
    nb = audit['notebook']
    test_summary = audit['tests_summary'].replace('\r\n','\n').replace('\r','\n')
    status = f'''# ResearchLens — actual delivery status

**Team:** Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).

## Observed software status

- Software audit ready: **{audit['software_ready']}**.
- Final notebook: **ResearchLens_Final.ipynb**, at the project root.
- Executed notebook cells: **{nb['executed_cells']}/{nb['code_cells']}**; error outputs: **{len(nb['errors'])}**.
- Source files mirrored in the notebook: **{audit.get('source_files_in_notebook',0)}**; source snapshot matches actual files: **{audit.get('notebook_source_snapshot_matches_files',False)}**.
- Core code: `src/`; web app: `app/streamlit_app.py`.
- Browser checks passed: **{audit['browser_checks_passed']}**.
- All model SHA-256 checks passed: **{audit['all_model_sha256_verified']}**.
- Final sample disjoint from the inspected first test sample: **{audit['experiment_integrity'].get('disjoint_from_inspected_first_test_sample')}**.
- Actual videos found: **{', '.join(audit['demo_videos']) or 'None — recording still required'}**.
- Recording fully decoded without errors: **{audit.get('demo_decode_verified',False)}**; duration: **{audit.get('demo_duration') or 'not verified'}**. Decode checks do not replace watching the whole video.

Test output:

```text
{test_summary.strip()}
```

## Implemented

Official QASPER ingestion/audit, PDF extraction, conservative preprocessing, tokenizer-based section windows, TF-IDF/BM25/MiniLM/FAISS/RRF retrieval, local Qwen RAG, explicit context provenance/source-ID checks, bounded agent plans/tools/retries, traces, summaries/comparison workflows, Streamlit UI, reproducible metrics, tests and a documented executed notebook with full core-source appendix.

## Quality limitations still present

- Final QA: **{qa['n_questions']}** cases; Exact Match **{qa['exact_match']:.4f}**; token F1 **{qa['f1']:.4f}**. Generation remains weak.
- Separate generated comparison concept coverage: **{comparisons['mean_concept_coverage']:.4f}** over **{comparisons['n_cases']}** developer cases. Retrieval/table availability does not establish synthesis accuracy.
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
'''
    (ROOT/'reports/DELIVERY_STATUS.md').write_text(status,encoding='utf-8',newline='\n')
    print('Wrote reports/DELIVERY_STATUS.md')


if __name__ == '__main__': main()
