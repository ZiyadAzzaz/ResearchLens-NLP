# ResearchLens - compact submission

**Team:** Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).

Read this first if you received `ResearchLens_Compact_Submission.zip`. It contains the same evaluated NLP implementation and saved notebook outputs as the main ResearchLens version. It is the small academic handoff, with first-time asset downloads required.

For a complete step-by-step learning route, open **[PROJECT_STUDY_MAP.md](PROJECT_STUDY_MAP.md)**. It explains the concepts, every core file/tool, actual results, practical checkpoints and the professor demonstration.

## Included

- `ResearchLens_Final.ipynb`: required documented notebook, all 9 code cells executed, no error outputs, saved results and 19 matching core source listings.
- `reports/ResearchLens_Final.html`: reading backup without Jupyter.
- `src/`, `app/`, `scripts/`, `tests/`, `launch.ps1`, `.streamlit/`: executable NLP pipeline, interface, setup, evaluation and checking tools.
- `requirements.txt` and `requirements/`: dependency specifications.
- `demo/ResearchLens_Demo.webm`: five-minute condensed real-app demonstration, silent captions and waits omitted; recording metadata and stills are retained.
- `outputs/`: retrieval/QA/evidence metrics, predictions, experiment manifests, agent traces, figures and the passing complete test log.
- `data/samples/`: real QASPER examples and comparison cases; dataset source links, license and archive provenance are retained.
- `models/manifest.json`: exact pretrained model revisions, file sizes and hashes, with model download instructions/license.
- `docs/`: supplied course criteria/proposal, requirement mapping, detailed walkthrough, discussion/viva/live-code guides and team/handoff checklists.

The large full QASPER download, pretrained weights, Python environment and caches are excluded. There are no project-trained or fine-tuned weights to attach. Saved outputs, HTML and video can be reviewed without downloading models. Running the app or rerunning the notebook requires the setup below. Reports describing installed assets refer to the original verified laptop, not assets bundled inside this compact ZIP.

## First-time setup on Windows

Extract the entire ZIP to a writable folder with at least 8 GB free. Use Python 3.11 through Conda, initial internet access, and your actual Conda installation path:

```powershell
Set-Location -LiteralPath 'YOUR_EXTRACTED_PROJECT_FOLDER'
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\setup.ps1 -Conda 'YOUR_CONDA_INSTALL\Scripts\conda.exe'
. .\scripts\environment.ps1
& $NlpPython -m pip check
.\launch.ps1 -WarmModels
```

Setup creates `.envs/NLP`, installs dependencies, downloads official QASPER data and the recorded MiniLM/Qwen revisions, and prepares project-local folders. Open <http://localhost:8501> after model warm-up. No inference API key is needed. Run one model session at a time on a 16 GB laptop.

To rerun the notebook after setup, use `.envs/NLP/python.exe` as the kernel, or run `& $NlpPython -m scripts.build_notebook --execute` from the project root. Preserve the submitted notebook/results before rerunning experiments. The setup has not been independently verified on a teammate's computer; test it before the discussion.

## Submit and discuss

Submit this ZIP and, if requested separately, its notebook and demonstration video. If the professor requires all runtime assets to be physically included or an offline asset bundle, use `ResearchLens_Final_Submission.zip` instead. This compact version needs data/model downloads and should not be described as a fully offline installation.

Open `docs/discussion/WHAT_TO_DO_NOW.md` for the presentation order. Demonstrate the notebook, interface, evidence passages, agent plan/tools/retry, summary scope, comparison evidence table, evaluation and an error case. Explain TF-IDF/BM25 baselines, MiniLM/FAISS/RRF, local Qwen RAG and the bounded workflow agent. Agent bonus credit is assessed by the professor.

Recorded verification: 29 tests passed, seven browser checks, a real-answer/response-label/stale-result check, matching source snapshots and verified model hashes on the original laptop. QA token F1 is 0.1334 and EM 0.06 on 50 questions. Generated comparisons remain weak; the paired agent ablation showed no answer-F1 gain. Citation identifiers do not prove factual correctness.

Before university upload, each member must record actual contributions, understand every module, review the complete video, rehearse and confirm registration/upload rules. The handout deadline was 19 December 2026 at 11:59 PM Cairo time; confirm current arrangements. No university submission, student understanding or mark is certified by the saved software checks.
