# ResearchLens submission version

**Team:** Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).

This is the main ResearchLens implementation with verified interface and setup fixes. Ali's alternative implementation is kept separate. The notebook, source listings and reported measurements in this version belong together.

Download the frozen full bundle and separate notebook/video from the [final submission release](https://github.com/ZiyadAzzaz/ResearchLens-NLP/releases/tag/v1.0-submission). The release includes data and pretrained model weights, which are excluded from ordinary Git clones.

## Required academic files

| Open | Purpose |
|---|---|
| [ResearchLens_Final.ipynb](ResearchLens_Final.ipynb) | Required Markdown-documented notebook, executed outputs and complete core implementation listings |
| [HTML notebook](reports/ResearchLens_Final.html) | Reading backup without Jupyter |
| [Demonstration video](demo/ResearchLens_Demo.webm) | Five-minute condensed real-app demonstration; waits omitted, silent captions |
| [Source](src/) and [interface](app/streamlit_app.py) | Actual executable implementation imported by the notebook |
| [Results](reports/RESULTS.md) and [software audit](reports/SUBMISSION_AUDIT.json) | Measurements, errors, checks and remaining human responsibilities |
| [Discussion route](docs/discussion/WHAT_TO_DO_NOW.md) | Exact files to open, demo order and explanations |
| [Course crosswalk](docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md) | Requirement-by-requirement evidence, bonus, dataset/index, files and discussion checklist |

The full archive also contains original QASPER data, pinned pretrained model snapshots and licenses, experiment manifests/predictions, agent traces, test evidence, setup scripts and dependencies. There are no project-trained or fine-tuned weights. Machine-specific environments and caches are intentionally excluded.

## Run after extraction

Use a writable folder on Windows with at least 8 GB free. On a new computer, install Conda/Python prerequisites and follow [README.md](README.md); dependency installation initially needs internet. The included local data and models support inference without an API key after setup. A copied Conda environment is not portable.

On the already prepared original project, run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\launch.ps1 -WarmModels
```

Wait for the local URL, then open <http://localhost:8501>. Run only one model session at a time on a 16 GB laptop. Free system-drive space and close other model sessions before rehearsing.

## What to submit and explain

The canonical generated delivery is `FINAL_SUBMISSION/ResearchLens_Final_Submission.zip`. It is a copy of the checked full asset bundle, with a direct notebook, HTML and video alongside it for portals requesting separate files. Regenerate it with `python -m scripts.finalize_submission` after rebuilding and verifying the full bundle. Do not submit a GitHub link or a notebook alone as the complete runnable project.

Explain the problem, official paper-disjoint splits, conservative preprocessing, 220-wordpiece windows/40 overlap, TF-IDF/BM25 baselines, MiniLM/FAISS/RRF, local Qwen RAG, and the bounded tool-using agent. Show actual evidence, a retry trace and an error case. The agent bonus is implemented as planning/tools/decisions/multi-step execution; multi-agent collaboration is not claimed.

**Quality limits:** QA F1 is 0.1334 and EM is 0.06 on 50 sampled questions. Generated comparison concept coverage was 0 on three developer cases. The paired agent ablation showed no answer-F1 gain. Valid source identifiers and retrieved-context references do not prove factual support. Software checks do not certify all model answers as correct.

The team must review the full video, record actual contributions, rehearse every module, verify registration and upload rules, and complete the university submission. The handout deadline was 19 December 2026 at 11:59 PM Cairo time; confirm current arrangements with the course. No automated check can guarantee a grade or certify attendance/submission.
