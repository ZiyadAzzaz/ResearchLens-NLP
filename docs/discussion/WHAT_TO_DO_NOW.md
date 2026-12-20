# What to do now

Use the main ResearchLens project as the presentation and submission base. Keep Ali's trial separate: its notebook, implementation and measurements describe a different answer policy. Do not replace one notebook with the other or combine their reported scores.

## Open and run

1. Open [ResearchLens_Final.ipynb](../../ResearchLens_Final.ipynb) in VS Code or Jupyter. Saved outputs are already included. Select the project's `.envs/NLP/python.exe` interpreter if rerunning it.
2. Keep [the HTML export](../../reports/ResearchLens_Final.html) available as an offline reading backup.
3. In a PowerShell terminal in the project root, run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\launch.ps1 -WarmModels
```

Wait for the local URL, then open <http://localhost:8501>. The execution-policy setting applies only to this terminal session. Leave the terminal running during the demonstration.

## Rehearse a short demonstration

| Order | Show | Explain |
|---|---|---|
| 1 | Notebook introduction and data audit | Scientific-paper QA; official paper-disjoint QASPER splits; pretrained models, no fine-tuning |
| 2 | Preprocessing and chunk example | Preserve numbers and negation; 220 wordpieces with 40 overlap; original paragraph metadata |
| 3 | Retrieval results | TF-IDF/BM25 baselines, MiniLM embeddings, FAISS cosine search, hybrid reciprocal rank fusion |
| 4 | One prepared QA example in the interface | Read the response type, then inspect the original evidence; an example may fail |
| 5 | Agent execution expander | Deterministic plan, actual retrieval, heuristic verification, bounded retry, answer or refusal |
| 6 | Section summary and comparison evidence table | Explain selected scope and missing evidence; generated comparison quality remains weak |
| 7 | Measured results and error cases | QA F1 0.1334 and EM 0.06 on 50 cases; no demonstrated agent answer-F1 gain |

Prepare examples before the meeting, retain at least one failure, and do not claim citation validity proves correctness. The condensed [video](../../demo/ResearchLens_Demo.webm) is a backup: it omits waits and is not a speed measurement. Review it fully and add your own explanation or narration.

## Explain the code when asked

- Data and preprocessing: `src/data_loader.py`, `src/preprocessing.py`, `src/chunking.py`.
- Representations and retrieval: `src/embeddings.py`, `src/retrieval.py`, `src/hybrid_retrieval.py`.
- Answers and bonus: `src/rag_pipeline.py`, `src/evidence_verifier.py`, `src/agent_workflow.py`.
- Evaluation: `src/evaluation.py`, `scripts/evaluate.py`, saved predictions and experiment manifest.
- Interface: `app/streamlit_app.py`.

FAISS is the vector search index; JSON metadata links hits to papers and locations. A relational SQL database is not a course requirement. TF-IDF and BM25 are retrieval baselines; this project does not include a separate no-retrieval generative QA control. A bounded tool-using agent is implemented, but bonus credit and grading are the professor's decision.

## Ali's trial: what to retain

The supplied trial has a clearer first-example notebook and explicit generated/extractive/refusal labels. It changes generation prompts, sentence selection and field checks, and uses extractive summaries/comparison cells. Saved QA F1 is 0.1111 and EM is 0.04, below the main project's 0.1334/0.06. The saved retrieval benchmark is unchanged. Its comparison keyword coverage is not an accuracy score, and selected retry examples do not establish a general improvement.

The main interface now clears stale answers after paper, task, section or retrieval-setting changes and labels the response type. Fresh data preparation creates its output folders. These improvements preserve the evaluated answer policy and existing measurements. Ali's original archive is kept separate and is not part of the public submission. The trial has not been independently rerun here; its saved outputs are evidence of its recorded run, not certification of a fresh installation.

## Student actions still required

- [ ] Review the names/IDs and enter actual contributions in [the team record](../submission/TEAM_AND_SUBMISSION.md).
- [ ] Each member practices explaining every stage and opening the relevant code.
- [ ] Watch the complete demonstration, check the ZIP contents, and test setup on a teammate's computer.
- [ ] Confirm idea registration, upload rules, size limits and submission status with the course.
- [ ] Upload the matching notebook, code/supporting assets and required demonstration through the university channel.

The handout deadline was **19 December 2026, 11:59 PM Cairo time**. As of **20 December 2026**, it has passed; confirm any late-submission arrangement directly. Software checks cannot certify registration, student contributions, university upload or a grade. Use [the full checklist](../submission/FINAL_CHECKLIST_AND_PRESENTATION.md) for the complete criteria crosswalk.
