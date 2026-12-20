# ResearchLens — handoff, submission and discussion checklist

Use this if Ziyad cannot continue. Do not assume that a file existing proves it ran successfully. The generated audit is `reports/SUBMISSION_AUDIT.json`; the measured report is `reports/RESULTS.md`.

## A. Implemented work

- [x] Reviewed the course handout and proposal; documented the requirement map.
- [x] Created project-local Conda prefix environment `NLP` on E:, with project-local caches.
- [x] Downloaded all official QASPER v0.3 splits, audited counts/schema/missing data and paper separation, and retained attribution.
- [x] Downloaded local MiniLM and Qwen snapshots; stored revisions, sizes and SHA-256 hashes.
- [x] Implemented PDF extraction, scientific normalization and lexical tokenization.
- [x] Implemented actual-tokenizer section windows, overlap and paragraph/page provenance.
- [x] Implemented TF-IDF, BM25, dense MiniLM/FAISS and hybrid RRF retrieval.
- [x] Implemented local evidence-conditioned generation, abstention and source-ID checks.
- [x] Explicitly distinguished context provenance from semantic claim support.
- [x] Implemented task planning, real retrieval/verification tools, bounded retry and saved traces.
- [x] Implemented QA, section-summary and multi-paper workflows and a local Streamlit interface.
- [x] Ran the original engineering experiment and preserved it under `outputs/metrics/baseline_v1/`.
- [x] Ran final seed-43 evaluation on a disjoint 60-question sample; saved 50 answers and 12 paired ablations.
- [x] Ran separate developer-curated comparison checks; reported weak results.
- [x] Prepared viva guidance, live coding practice, a detailed walkthrough and teammate continuation prompt.

Execution-sensitive deliverables must be checked in the generated audit: notebook cells/errors, latest tests, browser checks, video presence and verified model hashes. Do not manually tick those as complete based only on this document.

## B. Important limitations — implemented does not mean high accuracy

| Area | Current observed status | What teammates should do |
|---|---|---|
| Answer quality | Final answer token F1 ≈ .133; EM .06 on 50 questions | Read failure examples and explain them. A stronger generator/context-selection study remains future work. |
| Generated comparisons | Expected-concept coverage is 0 on the three final developer cases | Inspect the actual response and per-field evidence table. Do not claim accurate comparison synthesis. |
| Citation labels | Software may provide explicit Retrieved context IDs when Qwen omits them | Explain provenance versus claim support. Identifier validity is not factual accuracy. |
| Agent ablation | No measured answer-F1 gain in the paired final sample | Do not claim verification improved answer quality; show its decisions and scope honestly. |
| Evidence checker | Similarity/lexical heuristic, not entailment | Inspect real source passages and disclose false positives/negatives. |
| PDF content | Text/page extraction; incomplete OCR, complex equations, charts/table cells | Use readable text PDFs and disclose unsupported content. |
| Evaluation | Small project-specific samples; not official leaderboard scores | Report exact sample sizes, exclusions and version history. |
| Hardware | CPU Torch build; 4 GB NVIDIA GPU exists but is not used | Do not claim CUDA inference. |

## C. Human tasks still required

- [ ] All three students review their recorded names and IDs.
- [ ] Add an honest contribution record to `docs/submission/TEAM_AND_SUBMISSION.md`; suggested review ownership is not proof of work.
- [ ] Confirm the project-idea form was submitted and the team is registered.
- [ ] Each student runs the notebook/application and explains every module.
- [ ] Each student practices one live code change and explains its tradeoff.
- [ ] Review the actual demo video from start to finish; add the students' narration if desired/required.
- [ ] Check the professor's upload size limit and choose the appropriate bundle.
- [ ] Confirm current submission arrangements and upload through the university's channel. The handout deadline was **19 December 2026, 11:59 PM Cairo time**.
- [ ] Keep a backup of the submitted ZIP and verify that the uploaded file opens.
- [ ] Attend the online project discussion.

## D. What exactly to submit

Recommended: the generated **full `reports/ResearchLens_Submission.zip`**, after the audit is checked. It should contain:

1. `ResearchLens_Final.ipynb`, executed with Markdown and real outputs.
2. `src/`, `app/`, `scripts/`, `tests/`, `launch.ps1`, `.streamlit/`.
3. `requirements.txt`, `requirements/lock.txt`, optional `requirements/dev.txt` and `pytest.ini`.
4. `START_HERE.md`, `README.md`, detailed walkthrough, criteria map, viva/live coding and team documents.
5. Original QASPER files, samples, audit/license/provenance and experiment outputs.
6. Local model files/cards/license/manifest for offline use, if using the full bundle.
7. Actual agent traces and test/browser artifacts.
8. `reports/RESULTS.md` and `reports/SUBMISSION_AUDIT.json`.
9. `demo/ResearchLens_Demo.webm` or the reviewed MP4 equivalent, plus demo guide/recording manifest.

The smaller **`reports/ResearchLens_Code_And_Notebook.zip`** excludes pretrained weights. Use it only when the upload limit requires it and model download instructions are acceptable. There are no project fine-tuned weights; both models are pretrained. Keep the full bundle available for the discussion.

Do not send `.envs/`, `cache/`, temporary partial downloads, or raw failed recording attempts. They waste space and a copied Conda environment is not a portable installation. Do not remove source modules because “everything is in the notebook”: the notebook imports them.

## E. Setup on a teammate's Windows computer

1. Extract the selected bundle into a writable folder, preferably on a drive with at least 8 GB free. Keep its structure intact.
2. Locate Conda with `where.exe conda`; use the actual installation path, not Ziyad's D: path by assumption.
3. Read `README.md`, `scripts/setup.ps1` and `scripts/environment.ps1`.
4. Create/reuse a project-local Python 3.11 environment. The setup script creates `.envs/NLP` and installs CPU Torch and dependencies. Review before running:

```powershell
Set-Location -LiteralPath 'YOUR_EXTRACTED_PROJECT_FOLDER'
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\setup.ps1 -Conda 'YOUR_CONDA_PATH\Scripts\conda.exe'
. .\scripts\environment.ps1
& $NlpPython -m pip check
& $NlpPython -m pytest -q
.\launch.ps1
```

The full bundle already has data/models. Preparation should reuse existing complete files. The smaller bundle requires model downloads. Internet is needed for initial dependency/download preparation, not for model inference after preparation. Never install globally or into Conda base.

The saved notebook can be read without rerunning. To execute it, use the project environment, prepare assets, then `& $NlpPython -m scripts.build_notebook --execute`. Its generated kernel explicitly uses the project interpreter.

The supplied setup scripts have not been independently verified on a second teammate's computer. Test the extracted bundle there before uploading; a working original machine is not proof of a fresh installation elsewhere. The optional browser tests/recorder use a Windows Chrome path that may need changing.

## F. Baselines and experiments to explain

| Question | Correct project answer |
|---|---|
| What are the classical baselines? | TF-IDF and BM25. |
| What is the transformer baseline? | MiniLM dense retrieval using normalized embeddings and FAISS cosine search. |
| What is the proposed fusion comparison? | RRF combining BM25 and dense ranks. Hybrid is evaluated, not assumed superior. |
| What is the agent baseline? | The same agent questions with verification/retry disabled. |
| Is the first test run another baseline model? | No; it is a preserved earlier engineering run with a different source-format policy and sample. |
| Did we fine-tune an LLM? | No. We use pretrained MiniLM and Qwen weights. |
| Did hybrid win? | Read each metric in the final table. It has the highest final retrieval values, while dense remained the QA default chosen on validation. |
| Did the agent improve answer F1? | Not in the measured paired final sample. |
| Did we prove RAG beats an LLM without retrieval? | No. A no-retrieval LLM QA control was not measured; do not claim that comparison. |
| Does 100% citation-ID validity mean factual correctness? | No. It establishes identifier membership/context provenance, not entailment. |
| Are the scores official QASPER scores? | No; they are disclosed project-specific preliminary metrics. |

## G. Final verification sequence

```powershell
. .\scripts\environment.ps1
& $NlpPython -m pip check
& $NlpPython -m pytest -q
& $NlpPython -m scripts.check_web
& $NlpPython -m scripts.build_report
& $NlpPython -m scripts.build_notebook --execute
& $NlpPython -m scripts.check_video
& $NlpPython -m scripts.verify_submission
& $NlpPython -m scripts.write_status
& $NlpPython -m scripts.package_submission --include-models
& $NlpPython -m scripts.package_submission
```

`scripts.check_web` needs the running app and optional Playwright/Chrome. Do not rerun expensive benchmark generation just to read the saved results. If code affecting predictions changes, use training/validation for development and plan an honest new evaluation; preserve earlier artifacts.

## H. If development must continue

Read `docs/handoff/TEAMMATE_CONTINUATION_PROMPT.md`. First inspect the actual audit/logs/notebook; do not restart from scratch. Prioritize real blocking failures, then generation/comparison quality. Document model/hardware constraints and evaluate changes honestly. Never invent successful runs, references, metrics, student contributions or a demo recording.
