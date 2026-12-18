# Message to teammates and AI continuation prompt

## Message Ziyad can send with the ZIP

> Hi Ali and Abdelrahman — this is our ResearchLens NLP project folder. Extract the ZIP and open `START_HERE.md` first. The final notebook is `ResearchLens_Final.ipynb`; Python implementation is in `src/`, and the web app is `app/streamlit_app.py`. Read `docs/project/PROJECT_WALKTHROUGH.md` for every step and why we chose it, `reports/RESULTS.md` for actual scores, and `docs/handoff/HANDOFF_CHECKLIST.md` for submission/discussion tasks. Check `reports/SUBMISSION_AUDIT.json` for the observed final execution status. The full ZIP includes data and pretrained models; it excludes the machine-specific environment/cache. We must still review the demo, record our real contributions, understand the full code and submit through the university portal. The main technical weakness is answer/comparison quality, so do not claim that passing tests or valid context IDs means all answers are correct. If I cannot continue, follow the checklist and give your coding assistant the prompt below. Preserve the existing work and results.

## Ready-to-paste prompt for a coding assistant

```text
You are continuing an existing university NLP project called ResearchLens. Work from the extracted folder, not from memory of a prior conversation. Inspect the files and actual execution artifacts before changing anything. Implement/fix and verify the remaining authorized work; do not merely propose a plan or restart the project.

TEAM
- Ziyad Azzaz — 231002972
- Ali Bassem — 231000323
- Abdelrahman Rowehil — 231002537

COURSE
- AAST College of Artificial Intelligence, Natural Language Processing.
- Lecturer Dr. Hany Hanafy; TA Eng. Belal Sameh.
- The supplied “NLP - Final Project.pdf” is the source of truth.
- Deadline: 19 December 2026, 11:59 PM Africa/Cairo.
- Exactly three students; all must contribute and explain/modify the full system.
- Advanced NLP + appropriate preprocessing/representation/evaluation.
- No basic chatbot/API-only wrapper.
- Complete documented executed notebook, supporting files and a real demo video.
- Agent bonus: meaningful planning, evidence-dependent decisions, real tools and bounded multi-step execution. Independent agents/LangGraph are not mandatory.

FIRST READ
1. START_HERE.md and README.md.
2. docs/project/PROJECT_WALKTHROUGH.md.
3. docs/project/REQUIREMENTS_AND_DESIGN.md.
4. docs/handoff/HANDOFF_CHECKLIST.md and docs/submission/TEAM_AND_SUBMISSION.md.
5. reports/SUBMISSION_AUDIT.json and reports/RESULTS.md.
6. ResearchLens_Final.ipynb: inspect code-cell execution counts and error outputs.
7. Latest outputs/logs/pytest.txt, outputs/logs/notebook-final.txt and outputs/metrics/web_checks.json.
8. src/, app/, scripts/, tests/, and demo/RECORDING_MANIFEST.json if present.

EXISTING IMPLEMENTATION
- Official QASPER v0.3 raw JSON, preserving 888 train / 281 validation / 416 test papers and 2,593 / 1,005 / 1,451 questions.
- Direct official-archive adapter, not remote dataset-script execution.
- Conservative scientific normalization, lexical tokens, PDF extraction with real page numbers.
- Section windows of 220 MiniLM wordpieces, overlap 40, stable paragraph provenance.
- TF-IDF, BM25, all-MiniLM-L6-v2 embeddings, FAISS IndexFlatIP and RRF.
- Local Qwen2.5-0.5B-Instruct generation; no model fine-tuning.
- Explicit planner/tool workflow, per-field/per-paper evidence checks, at most one retry per subtask, traces and abstention.
- Streamlit QA, selected-section summary, comparison, PDF upload, evidence/source links, trace and measured-results views.
- Unit/integration tests, actual Chrome checks, notebook/report/audit/packaging scripts.

CRITICAL HONESTY AND CURRENT QUALITY
- Read actual current results; do not invent better scores.
- Final QA F1 is about .133 and EM .06 on 50 questions in the current final run. The generator is a known weakness.
- Three generated comparison cases have 0 expected-concept coverage in the current run; per-field retrieved evidence is a separate output.
- The final agent ablation does not establish an answer-F1 improvement.
- Context provenance is NOT claim entailment. Python may append an explicitly labeled “Retrieved context” list when Qwen omits IDs. Results then record citation_mode=context_provenance and claim_support_verified=False.
- Unknown model-generated IDs still fail closed to exact evidence excerpts. Never silently relabel supplied context as verified support for each sentence.
- Citation-ID validity, gold-evidence alignment, answer correctness and scientific truth are different.
- Do not claim official QASPER leaderboard scores, fine-tuning, CUDA inference, completed student contributions or a video that was not actually recorded/reviewed.

EXPERIMENT HISTORY — PRESERVE IT
- Original seed-42 test experiment is retained in outputs/metrics/baseline_v1/.
- It exposed frequent missing citation labels. A synthetic format example checked on train/validation did not solve this.
- Context attribution was then made software-owned.
- Final seed-43 sample excludes ALL 60 inspected original test IDs. It has 60 retrieval questions, 50 QA cases, 12 paired agent-ablation cases; inspect manifest for text-evaluable count/exclusions.
- These are different samples; score changes are not a paired causal improvement claim.
- Dense remained QA default selected from a small validation smoke run. Do not tune on final test outcomes or switch the reported retriever after viewing them.

ENVIRONMENT
- Original computer used Windows and this E: folder:
  E:\Azzaz CAI\AI TERM 7\Natural Language Processing\project-nlp
- Project-local Conda prefix .envs/NLP, Python 3.11.18; activate by full path or use scripts/environment.ps1.
- Original hardware: i7-11370H, 4 cores/8 threads, 15.79 GiB RAM, RTX 3050 4 GiB.
- Installed Torch is 2.13.0+cpu. GPU presence does not mean CUDA works.
- Keep the project, data, models, outputs, temporary files and caches under the extracted project root, preferably on E: if available.
- Do not copy/use the original machine-specific Conda environment. Locate a compatible environment or create the project-local one with the teammate's authorization; never install into base/globally.
- Use scripts/setup.ps1 with the ACTUAL Conda path on the current computer. Do not assume D:\Anaconda exists there.
- Preserve unrelated files and environments. Do not delete/move C: files, publish, push GitHub, send messages or upload anything without explicit authorization.

KNOWN WINDOWS FIXES — DO NOT UNDO BLINDLY
- Standard memory-mapped Qwen weight conversion stalled/crashed. Current loader reads verified safetensor bytes and assigns them to the published architecture, using init_empty_weights(include_buffers=False).
- PowerShell native redirection can create UTF-16 logs. src/artifacts.py reads UTF-16 BOM or UTF-8 for notebook/report/audit.
- Notebook builder creates an explicit project-local researchlens kernel pointing to this NLP interpreter.
- CPU thread limits are also applied inside embedding/generation calls because Streamlit workers can reuse models warmed on the main thread. Keep the real worker-thread integration test.
- Streamlit results rendering guards files that may not yet exist during an experiment.
- Test/browser logs must be read in their actual encoding; do not fabricate clean summaries.

WORK ORDER
1. Inspect current audit/notebook/logs and identify any actual blocking errors.
2. Verify the interpreter, local data and model hashes, then pip check.
3. Fix blocking errors narrowly; run relevant tests and real integration checks.
4. Ensure the final notebook executes completely and has no error outputs.
5. Verify the real web app including PDF upload, QA, summary, comparison, evidence, trace and results.
6. Verify a playable actual demonstration video; if absent, record one using demo/record_demo.py or the team's screen recorder and demo/DEMO_SCRIPT.md. Do not present a script as a video.
7. Update the detailed walkthrough, README, result report and checklist to the actual final state.
8. Run submission audit and create local ZIP(s), including all imported source and required assets, excluding .envs/cache.
9. Report exact paths, actual test/metric/notebook/video status, remaining quality limitations and human tasks.

IF IMPROVING QUALITY
- Keep the measured final version and its artifacts intact first.
- Develop on training/validation, inspect actual failure cases, and document any model/prompt/context-selection change.
- A stronger suitable model/provider is optional, but must fit available hardware and should not make an external API mandatory.
- Never replace real datasets/results with invented demos.
- Use a fresh, explicitly documented evaluation after changes. Do not rewrite prior scores as if the same experiment produced better results.

HUMAN TASKS STILL REQUIRED
- Actual contribution record, registration/form confirmation, all-three-member understanding/live coding rehearsal, review/narration of video, upload-size check and university submission.
- Suggested responsibilities in the docs are not proof of completed student work.

Explain changes in simple English that all three students can defend. Prefer clear modular functions and actual evidence over unnecessary frameworks or complexity. End with an honest done/not-done checklist and exact run/submission instructions.
```
