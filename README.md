# ResearchLens

An evidence-grounded research-paper assistant for an NLP course: local transformer retrieval and generation, explainable baselines, bounded agent decisions, and a Streamlit interface.

**[Public repository](https://github.com/ZiyadAzzaz/ResearchLens-NLP)** · **[Executed notebook](ResearchLens_Final.ipynb)** · **[HTML reading copy](ResearchLens_Final.html)** · **[How to open and discuss it](docs/DISCUSSION_GUIDE.md)**

**[Final checklist and professor presentation](docs/FINAL_CHECKLIST_AND_PRESENTATION.md)** maps every course requirement to its evidence, explains the agent bonus and data/index storage, and lists exactly what to submit and open during the discussion.

The notebook includes saved outputs and complete core-source listings. You can read it on GitHub or download the HTML and open it in a browser. No execution is needed to review the saved work. The public repository excludes pretrained weights, raw dataset downloads, indexes, local environments/caches and submission ZIPs. Setup downloads the dataset and the model revisions recorded in `models/manifest.json`; see the discussion guide for clone/setup/pull commands.

**Team:** Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).

**Start with [START_HERE.md](START_HERE.md).** For the complete step-by-step rationale, read [PROJECT_WALKTHROUGH.md](docs/PROJECT_WALKTHROUGH.md). Teammates should use [HANDOFF_CHECKLIST.md](docs/HANDOFF_CHECKLIST.md) and the ready-to-send [continuation prompt](docs/TEAMMATE_CONTINUATION_PROMPT.md).

The course requirements and design decisions are mapped in [docs/REQUIREMENTS_AND_DESIGN.md](docs/REQUIREMENTS_AND_DESIGN.md). Actual measured results, sample sizes and limitations are in [reports/RESULTS.md](reports/RESULTS.md). Start the academic review with **ResearchLens_Final.ipynb**.

## Run on this computer

Open PowerShell in this project folder on E:.

```powershell
. .\scripts\environment.ps1
& $NlpPython -m pip check
.\launch.ps1
```

Open **http://localhost:8501**. The launcher selects `.envs\NLP\python.exe`, applies all cache paths on E:, and starts the local application. Stop with Ctrl+C. If PowerShell blocks scripts, use a process-scoped policy for this terminal:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\launch.ps1
```

On a memory-constrained computer, `./launch.ps1 -WarmModels` loads MiniLM and Qwen before the browser connects. Wait for **Models ready** and the local URL before opening Chrome. The default launcher loads models when the first task needs them.

The environment is named **NLP** and lives at `PROJECT_ROOT\.envs\NLP`; it is a Conda prefix environment. Activation by full path works even when `conda activate NLP` is not registered by name:

```powershell
& 'D:\Anaconda\shell\condabin\conda-hook.ps1'
conda activate "$PWD\.envs\NLP"
```

The application runs offline after preparation. It requires no API key and sends no questions or uploaded paper text to an inference API. Downloading models/data initially requires internet access.

## Features

- Select QASPER training papers or upload text PDFs (up to 30 MB / 200 pages).
- Single-paper QA and selected-section summaries.
- Compare two or three papers across methodology, dataset, model, metrics and reported results.
- Inspect actual evidence, source section, chunk and paragraph IDs; real PDF pages are preserved.
- View task plans, tool calls, evidence decisions, bounded retries and citation validation.
- Download the answer, evidence and trace as JSON; inspect benchmark tables and charts.

## Architecture and folder map

```text
ResearchLens_Final.ipynb     documented, executed academic walkthrough
src/
  config.py                 project-local paths and caches
  data_loader.py            official QASPER JSON and answer adapters
  preprocessing.py          scientific normalization + PDF extraction
  chunking.py               actual-tokenizer section windows + paragraph provenance
  embeddings.py             local MiniLM encoder
  retrieval.py              TF-IDF, BM25, FAISS cosine, paper filtering
  hybrid_retrieval.py        reciprocal rank fusion
  evidence_verifier.py       metadata + heuristic relevance check
  rag_pipeline.py            local Qwen prompts, generation and citation checks
  agent_workflow.py          plans, tools, state decisions, retries and traces
  evaluation.py              retrieval / evidence / answer metrics
app/streamlit_app.py         web interface
scripts/                    preparation, experiments, notebook, audit, packaging
tests/                      isolated unit tests and actual-model integration tests
data/raw/qasper/             official archives and original JSON splits
data/processed/              JSONL and FAISS indexes
data/samples/                five real records and curated comparison cases
models/minilm/              local embedding weights/config/tokenizer
models/qwen/                local instruction weights/config/tokenizer
models/manifest.json         model revisions and hashes
outputs/metrics/             manifests, aggregates and per-question results
outputs/figures/             charts and review screenshots
outputs/agent_traces/        actual execution records
docs/                       criteria mapping, viva and live coding preparation
demo/DEMO_SCRIPT.md          5–7 minute recording guide
reports/                    results, audit and submission ZIP
.envs/NLP/                  project Python environment (exclude from submission)
cache/                      download/runtime caches (exclude from submission)
```

The flow is `paper → normalize → section windows → sparse/dense retrieval → RRF → plan/verify/retry → local Qwen → source checks → answer + evidence + trace`.

## Rebuild or prepare another computer

Use Python 3.11 and a CPU PyTorch distribution, then install the project dependencies. The initial build on this computer reused a compatible local CPU PyTorch package inside NLP to avoid a very slow CUDA download; the source and ABI are recorded in `outputs/logs/local_torch_provenance.json`. The source environment was left intact. The NVIDIA GPU is present but this installed build runs on **CPU**.

```powershell
.\scripts\setup.ps1 -Conda 'D:\Anaconda\Scripts\conda.exe'
. .\scripts\environment.ps1
& $NlpPython -m scripts.prepare --data-only
& $NlpPython -m scripts.download_models
```

`requirements.txt` gives supported dependency ranges; `requirements-lock.txt` records the installed versions. To reproduce that exact environment, install its Torch build from the official CPU index before applying the lock file. Pretrained models are MiniLM-L6-v2 and Qwen2.5-0.5B-Instruct (Apache-2.0). Model snapshots are pinned by revision/hash in `models/manifest.json`.

## Reproduce experiments and notebook

```powershell
. .\scripts\environment.ps1
& $NlpPython -m pytest -q
& $NlpPython -m scripts.evaluate --split validation --sample-size 12 --qa-size 0 --ablation-size 0
& $NlpPython -m scripts.evaluate --sample-size 60 --qa-size 50 --ablation-size 12 --seed 43 --exclude-manifest outputs/metrics/baseline_v1/experiment_manifest.json
& $NlpPython -m scripts.evaluate_comparison
& $NlpPython -m scripts.build_report
& $NlpPython -m scripts.build_notebook --execute
& $NlpPython -m scripts.verify_submission
```

The notebook can also be opened in VS Code/Jupyter with `.envs\NLP\python.exe` selected as interpreter. Execute from the project root. The CLI notebook runner writes the executed notebook back to disk, preserving any error outputs if execution fails so failure is visible.

## Evaluation protocol

Preserve the official paper-disjoint splits: **888 train / 281 validation / 416 test papers**; **2,593 / 1,005 / 1,451 questions**. No model fine-tuning occurs. Use training for examples and validation for initial checks; do not tune on test outcomes.

The fixed-seed test sample evaluates TF-IDF, BM25, dense and hybrid retrieval on the same cases. Paragraph Recall@5/@10 and MRR@10 assess coverage/rank. Evidence precision/recall/F1 use original paragraph IDs; mapping exclusions and table/figure cases are disclosed. QA uses normalized EM/token precision/recall/F1 against human references. Agent ablation compares the same questions with and without verification/retry. Task-success and cited-source gold alignment are explicit proxies.

Dense retrieval is the default for answers, selected before test reporting from the 12-question validation smoke sample (10 text-evaluable cases). Hybrid remains available and is evaluated fairly alongside the other methods. Final test settings are not changed to improve reported test scores.

These are **project-specific preliminary metrics**, not official QASPER leaderboard scores. The original seed-42 run is preserved under `outputs/metrics/baseline_v1`. It exposed a citation-format problem; after development checks, context attribution was moved into Python. Final reporting uses seed 43 and excludes all 60 inspected test questions. These are different samples, so their scores are not a paired causal improvement estimate. QA scores evaluate answer bodies, excluding citation/context metadata. QASPER alone does not validate multi-paper comparisons; separate source-checked developer cases are stored with their rubric and limitations. Every score must be traced to real per-question outputs.

## Limitations

The small CPU model can be slow and can generate unsupported text. When it omits citation labels, software adds an explicitly marked **Retrieved context** list. This records passages supplied to generation; it does not assert that every passage supports every claim. Unknown model citation IDs trigger exact-excerpt fallback. Citation checks establish source-ID membership, not semantic entailment. The verifier uses lexical overlap or cosine similarity, so it can reject useful passages or accept irrelevant ones. Table cells, diagrams, complex equations and OCR are not fully supported. Uploaded PDFs use page-based sections rather than guessed semantic headings. Long sections may be summarized from selected passages rather than every sentence. Comparisons across different tasks, metrics or datasets do not establish a universal winner.

## Submission and discussion

Read [VIVA_PREPARATION.md](docs/VIVA_PREPARATION.md), [LIVE_CODING_PRACTICE.md](docs/LIVE_CODING_PRACTICE.md) and [TEAM_AND_SUBMISSION.md](docs/TEAM_AND_SUBMISSION.md). The names/IDs are supplied. The team must record actual contributions and **review the real demo video**, adding its narration if needed. See [DEMO_SCRIPT.md](demo/DEMO_SCRIPT.md).

```powershell
& $NlpPython -m scripts.package_submission --include-models
& $NlpPython -m scripts.package_submission
```

The first command builds `reports/ResearchLens_Submission.zip` with pretrained weights; the second builds `reports/ResearchLens_Code_And_Notebook.zip` without weights. Both include source, notebook, data, docs and measured artifacts, excluding the environment/cache. Each archive gets a content manifest, CRC check and SHA-256 file. No files are published/uploaded. The university deadline is **19 December 2026, 11:59 PM Cairo time**. Inspect the audit for remaining requirements; a script or checklist is not proof of a student's contribution or video recording.

## Attribution

QASPER: Dasigi, Lo, Beltagy, Cohan, Smith & Gardner (NAACL 2021), [paper](https://aclanthology.org/2021.naacl-main.365/), [dataset](https://huggingface.co/datasets/allenai/qasper), CC BY 4.0. MiniLM: [model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2). Qwen: [model card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct). Retain original model cards and dataset archive README files when redistributing the submission.
