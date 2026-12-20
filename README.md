# ResearchLens

[![Repository checks](https://github.com/ZiyadAzzaz/ResearchLens-NLP/actions/workflows/checks.yml/badge.svg)](https://github.com/ZiyadAzzaz/ResearchLens-NLP/actions/workflows/checks.yml)

A local research-paper assistant with inspectable NLP retrieval, evidence-conditioned generation and bounded agent workflows. Built for the AAST Natural Language Processing final project.

**[Executed notebook](ResearchLens_Final.ipynb)** | **[Documentation](docs/README.md)** | **[Presentation checklist](docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md)** | **[Measured results](reports/RESULTS.md)**

![ResearchLens desktop workspace](outputs/figures/app_desktop.png)

## Start here

| Your task | Entry point |
|---|---|
| Download the complete submission with data and model weights | [Final submission release](https://github.com/ZiyadAzzaz/ResearchLens-NLP/releases/tag/v1.0-submission): full ZIP, notebook, HTML, video and checksums |
| Review the complete academic project | [Final notebook](ResearchLens_Final.ipynb): saved outputs and complete core-source listings |
| Learn the project from beginning to discussion | [Complete study map](PROJECT_STUDY_MAP.md): concepts, code/files, actual results and practice checkpoints |
| Learn the project from beginning to discussion | [Complete study map](PROJECT_STUDY_MAP.md): concepts, code/files, actual results and practice checkpoints |
| Read without Python | Download [the HTML notebook](reports/ResearchLens_Final.html) and open it in a browser |
| Understand the implementation | [Project walkthrough](docs/project/PROJECT_WALKTHROUGH.md) |
| Check requirements, bonus and submission | [Final checklist](docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md) |
| Prepare the professor demonstration | [Discussion guide](docs/discussion/DISCUSSION_GUIDE.md) and [viva preparation](docs/discussion/VIVA_PREPARATION.md) |
| Continue with teammates | [Contributing](CONTRIBUTING.md) and [handoff prompt](docs/handoff/TEAMMATE_CONTINUATION_PROMPT.md) |

## Run locally

Windows / Python 3.11. From an already prepared project folder:

```powershell
. .\scripts\environment.ps1
.\launch.ps1 -WarmModels
```

Wait for **Models ready and the local URL**, then open **http://localhost:8501**. Stop with Ctrl+C. The app supports paper QA, section summaries, comparisons, text-PDF uploads, evidence inspection, agent traces and measured results. Inference runs locally without an API key.

For a fresh computer with Conda installed:

```powershell
git clone https://github.com/ZiyadAzzaz/ResearchLens-NLP.git
cd ResearchLens-NLP
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\setup.ps1 -Conda 'YOUR_CONDA_INSTALL\Scripts\conda.exe'
. .\scripts\environment.ps1
.\launch.ps1 -WarmModels
```

Initial setup requires internet and at least 8 GB free space. It creates `.envs/NLP`, downloads QASPER and pinned model revisions, and keeps caches inside the project. A teammate should verify setup on their own computer. The installed build on the original laptop uses CPU.

## Method and measured results

`Paper/PDF -> normalize -> section chunks/index -> plan -> retrieve/check/retry -> Qwen -> source-ID checks -> answer + trace`

- **Data:** QASPER v0.3; 888 train, 281 validation and 416 test papers.
- **Representations:** TF-IDF, BM25 and normalized 384-dimensional MiniLM vectors; 220-wordpiece section windows with 40 overlap.
- **Retrieval:** exact FAISS cosine search and BM25/dense reciprocal rank fusion.
- **Generation:** pretrained Qwen2.5-0.5B-Instruct with evidence-conditioned prompts, abstention and explicit context provenance. No fine-tuning.
- **Agent:** deterministic task planning, real tools, evidence-dependent checks and at most one retry per missing subtask.

Final retrieval used 60 sampled questions (58 with mapped text evidence); QA used 50; the paired agent ablation used 12. See [the report](reports/RESULTS.md) for definitions, exclusions, predictions and limitations.

| Final measurement | Observed result |
|---|---:|
| Hybrid Recall@10 / MRR@10 | 0.7747 / 0.4861 |
| QA token F1 / Exact Match | 0.1334 / 0.0600 |

**Generation remains weak.** Generated comparison concept coverage was 0 on three developer cases, and the agent ablation showed no answer-F1 gain. Valid source IDs/context attribution do not prove claim support. These are preliminary project metrics, not official QASPER leaderboard scores. Earlier experiments remain preserved under `outputs/metrics/baseline_v1/`.

## Repository layout

```text
ResearchLens_Final.ipynb   executed academic notebook and source appendix
app/                      Streamlit interface
src/                      NLP, retrieval, RAG, agent and metric implementation
scripts/                  setup, experiments, verification and packaging
tests/                    unit and real-model integration tests
requirements/             development, CI and recorded dependency versions
docs/                     project / discussion / submission / handoff / references
reports/                  HTML notebook, measured report and readiness audit
outputs/                  saved metrics, figures and real agent traces
data/                     samples, attribution and local corpus storage
models/                   revision/hash manifest; downloaded weights stay local
demo/                     walkthrough, captured views and recorder
```

Public Git excludes raw downloads, generated indexes, model weights, environments, caches and ZIPs. See the [documentation index](docs/README.md), [script index](scripts/README.md) and [artifact index](outputs/README.md). There is no SQL server or hosted deployment.

## Verify and submit

```powershell
. .\scripts\environment.ps1
& $NlpPython -m scripts.check_repository
& $NlpPython -m pytest tests/test_core.py -q
```

CI runs repository integrity and model-free unit checks. Full local integration tests use `& $NlpPython -m pytest -q` and require prepared assets. See [CONTRIBUTING.md](CONTRIBUTING.md).

Use the [submission checklist](docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md) before packaging. The full local ZIP includes data and pretrained weights; the smaller ZIP requires model downloads. The five-minute video is a clearly labeled condensed walkthrough of real captured views, with waits omitted and silent captions. Contributions, registration, video review, university upload and discussion attendance remain team responsibilities. GitHub publication is not university submission.

## Team and attribution

Ziyad Azzaz ? 231002972 ? Ali Bassem ? 231000323 ? Abdelrahman Rowehil ? 231002537. Record actual contributions in [the team file](docs/submission/TEAM_AND_SUBMISSION.md).

QASPER: Dasigi et al., NAACL 2021 ([paper](https://aclanthology.org/2021.naacl-main.365/), [dataset](https://huggingface.co/datasets/allenai/qasper), CC BY 4.0). Pretrained [MiniLM](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) and [Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct): Apache-2.0. Licenses/manifests are retained in `data/` and `models/`.
