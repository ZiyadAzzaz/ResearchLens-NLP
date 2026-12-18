# ResearchLens — start here

**Team:** Ziyad Azzaz — 231002972; Ali Bassem — 231000323; Abdelrahman Rowehil — 231002537.

**Before submission or meeting the professor, use [FINAL_CHECKLIST_AND_PRESENTATION.md](docs/FINAL_CHECKLIST_AND_PRESENTATION.md):** completed/pending work, exact criteria, bonus evidence, dataset/database explanation, submission files and the live presentation order.

This folder is the project. Its current location is `E:\Azzaz CAI\AI TERM 7\Natural Language Processing\project-nlp`. Paths inside Python are resolved relative to the project, so the source/data/model bundle can be moved together.

## Where is the final notebook?

For exact opening instructions and the section-by-section discussion order, read **[DISCUSSION_GUIDE.md](docs/DISCUSSION_GUIDE.md)**. **[ResearchLens_Final.html](ResearchLens_Final.html)** is the browser reading copy with saved outputs; **[the public GitHub repository](https://github.com/ZiyadAzzaz/ResearchLens-NLP)** lets teammates clone/pull the source and notebook.

**[ResearchLens_Final.ipynb](ResearchLens_Final.ipynb)** is at the project root. It is the academic walkthrough, with Markdown, actual examples, architecture, retrieval, RAG, agent traces, metrics, error analysis and saved execution outputs. Check [the submission audit](reports/SUBMISSION_AUDIT.json) for the observed execution count and any errors. Do not submit a notebook containing error outputs.

The notebook imports the readable implementation from `src/`; that is intentional. It also contains a **complete source appendix** mirroring every core NLP module, the web app, experiments and tests for reading inside the notebook. **Submit the notebook together with the code and supporting files.** The notebook is not a replacement for those executable modules.

## Where is the code?

| Location | Purpose |
|---|---|
| `src/` | Dataset adapter, normalization/PDF extraction, chunking, embeddings, TF-IDF/BM25/FAISS/RRF, RAG, evidence checks, agent and metrics |
| `app/streamlit_app.py` | The web interface |
| `scripts/` | Setup, downloading, experiments, report/notebook building, browser checks, audit and ZIP creation |
| `tests/` | Unit and real-model integration tests |
| `demo/record_demo.py` | Records real app interactions; no mock answers |
| `data/raw/qasper/` | Original official dataset files and archives |
| `models/` | Local pretrained weights, tokenizers, cards and revision/hash manifest |
| `outputs/metrics/` | Real aggregates, individual predictions and experiment manifests |
| `outputs/agent_traces/` | Real plans, tool calls, decisions and responses |

## Reading order

1. This page and [README.md](README.md): orientation and commands.
2. [Detailed walkthrough](docs/PROJECT_WALKTHROUGH.md): what we built, step by step, and why.
3. [Final notebook](ResearchLens_Final.ipynb): run the technical demonstration.
4. [Measured results](reports/RESULTS.md): real scores, exclusions and limitations.
5. [Handoff checklist](docs/HANDOFF_CHECKLIST.md): what is done, what needs review and what to submit.
6. [Viva preparation](docs/VIVA_PREPARATION.md) and [live coding practice](docs/LIVE_CODING_PRACTICE.md).
7. [Teammate message and continuation prompt](docs/TEAMMATE_CONTINUATION_PROMPT.md).

## Run on the current computer

```powershell
Set-Location -LiteralPath 'E:\Azzaz CAI\AI TERM 7\Natural Language Processing\project-nlp'
. .\scripts\environment.ps1
.\launch.ps1 -WarmModels
```

Open `http://localhost:8501`. If the app is already running, open that URL directly. The interpreter is `.envs\NLP\python.exe`, Python 3.11.18. This installed Torch build uses CPU, although the laptop has an RTX 3050.

## Important status distinction

Implemented features, passing software checks, answer quality, and university submission are different things. The implementation has working retrieval/RAG/agent/UI components, but the small generator has weak measured answer and comparison quality. Context source IDs are not proof that every claim is supported. Read the actual scores and the limitations before the discussion.

Read [the current delivery status](reports/DELIVERY_STATUS.md) for a plain-English summary. The authoritative generated checks are in `reports/SUBMISSION_AUDIT.json`. A local ZIP is not a university submission. Actual student contributions, registration, discussion preparation, video review/narration and university upload still require the team.
