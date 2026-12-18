# Open the notebook and prepare the discussion

The main academic file is **[ResearchLens_Final.ipynb](../../ResearchLens_Final.ipynb)** at the project root. It has saved execution outputs. Its source appendix mirrors the actual implementation, so you can read all core code in the same notebook. The executable modules remain in `src/`, `app/`, `scripts/` and `tests/` and must accompany it.

## Read without installing or executing anything

- On GitHub, click `ResearchLens_Final.ipynb` to preview its Markdown, code and saved outputs. If GitHub's notebook preview is temporarily unavailable, download the repository and open the notebook in VS Code.
- On your computer, open **[reports/ResearchLens_Final.html](../../reports/ResearchLens_Final.html)** in a browser for a static copy of the same saved outputs and source listings. Download an HTML file from GitHub before opening it; GitHub's file page shows its source rather than hosting it as a website.
- In VS Code, open the project folder and then `ResearchLens_Final.ipynb`. Use the Jupyter extension if VS Code requests it. Reading saved outputs does not require rerunning the notebook.

The HTML is a reading copy. It cannot run Python or replace the web application. Keep the `.ipynb` as the academic notebook.

## Run on Ziyad's current computer

1. Open the whole project folder, not an isolated notebook copied elsewhere.
2. In VS Code, select the notebook kernel/interpreter `.envs\NLP\python.exe` under this folder.
3. The existing prepared data and models are on E:. Use **Run All** only when you actually want to execute the examples again. Saved benchmark scores are read from their artifacts; the notebook does not silently rerun the full benchmark.
4. Alternatively, use the known local interpreter and generated kernel from PowerShell:

```powershell
. .\scripts\environment.ps1
& $NlpPython -m scripts.build_notebook --execute
```

This rebuilds and executes the notebook, so preserve your own manual notebook edits first. To refresh only the source appendix while preserving executed outputs, use `--refresh-source-appendix` instead of `--execute`.

## Suggested discussion order

| Notebook section | Show on screen | What you should explain |
|---|---|---|
| Introduction and environment | Problem, team, objectives and actual interpreter/hardware | Research-paper QA needs traceable evidence. We use pretrained models; CPU inference is installed. |
| 1. Dataset and integrity | QASPER split counts, a real question/answer/evidence example | Official paper-disjoint splits; gold answers are evaluation targets and never enter generation prompts. |
| 2. Preprocessing and chunking | Original text and actual chunks | NFC/whitespace cleanup preserves scientific facts. Why 220 wordpieces and 40 overlap? MiniLM has a 256-token limit. |
| 3. Representations/retrieval | Vectors and ranked source passages | TF-IDF and BM25 are lexical baselines; MiniLM gives normalized 384-dimensional vectors; FAISS uses exact inner-product search. |
| Retrieval comparison | Different ranking results | RRF combines reciprocal ranks with constant 60; it does not average incompatible raw scores. Dense was selected on validation, before final test reporting. |
| Local RAG | Prompt, actual response and evidence IDs | Retrieval supplies context to Qwen2.5-0.5B-Instruct. No fine-tuning. A context reference is not proof that every generated claim follows from the source. |
| Agent workflow | Plan, tool calls, decisions and actual JSON trace | Deterministic task planning, evidence-dependent checks, at most one retry per missing subtask, synthesis and citation validation. Show an actual decision. |
| Multi-paper comparison | Response and per-paper/per-field evidence table | Different tasks/metrics cannot justify a universal ranking. Retrieved fields and generated synthesis have separate quality limitations. |
| 7. Quantitative evaluation | Retrieval chart, QA scores and paired agent ablation | Explain Recall@K, MRR, evidence P/R/F1, answer EM/token F1, sample sizes and excluded unmapped evidence. |
| 8. Error analysis/tests | Low- and high-scoring examples; test log | Passing software tests does not mean accurate answers. Show failures instead of claiming perfect performance. |
| 9. Conclusions | Limitations and next experiments | Better generation/context selection, stronger evidence verification, OCR/tables and larger evaluations remain future work. |
| 10. Source appendix | Open a module's complete listing | Trace the explanation to the executable file and be ready to modify that file. |

Use the actual headings in the notebook; the table above groups related cells for presentation.

## Baselines and numbers you must know

- Classical retrieval: **TF-IDF and BM25**.
- Dense retrieval: **MiniLM + FAISS**.
- Fusion comparison: **BM25/dense RRF**.
- Agent ablation: the same 12 final questions with verification/retry enabled versus disabled.
- Final retrieval sample: 60 questions, 58 with mapped text evidence. Hybrid Recall@10 is approximately **0.775**, MRR@10 **0.486**.
- Final QA: 50 questions, token F1 approximately **0.133**, Exact Match **0.06**. The generator is a known weakness.
- Generated comparison expected-concept coverage is **0** on three developer cases. The field-evidence table is a separate output.
- The paired final agent experiment does **not** demonstrate an answer-F1 improvement.
- No no-retrieval LLM QA control was measured. Do not claim RAG beat that unmeasured baseline.
- The preserved seed-42 engineering run and final seed-43 sample are different samples, so score differences are not a paired improvement estimate.

Read [RESULTS.md](../../reports/RESULTS.md) for precise values and definitions, [VIVA_PREPARATION.md](VIVA_PREPARATION.md) for detailed questions/answers and [LIVE_CODING_PRACTICE.md](LIVE_CODING_PRACTICE.md) for modifications to rehearse.

## Move from notebook to live application

```powershell
. .\scripts\environment.ps1
.\launch.ps1 -WarmModels
```

Wait for the local URL, then open `http://localhost:8501`. Demonstrate one paper question, its evidence, the agent trace, a selected-section summary, a two-paper comparison and a PDF upload. Inspect an unsupported question honestly. The five-minute video is a condensed walkthrough of real captured views, with waits omitted; it is not an inference-speed measurement.

## Friends cloning the public repository

```powershell
git clone https://github.com/ZiyadAzzaz/ResearchLens-NLP.git
cd ResearchLens-NLP
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\setup.ps1 -Conda 'YOUR_CONDA_PATH\Scripts\conda.exe'
. .\scripts\environment.ps1
.\launch.ps1 -WarmModels
```

The repository includes source, executed notebook/HTML, saved results, traces, guides and the demo. It excludes model weights, raw downloads, generated indexes and machine-specific environments/caches. Initial setup downloads the official dataset and pinned model revisions and needs internet/free disk space. Afterwards inference runs locally. Read [HANDOFF_CHECKLIST.md](../handoff/HANDOFF_CHECKLIST.md) before submission. The local full submission ZIP also contains the downloaded data and weights; GitHub is not a university submission.

For subsequent updates, first commit or otherwise preserve your own changes, then use `git pull --ff-only`. Public visibility lets friends clone/pull; pushing changes requires the repository owner's collaborator permission.
