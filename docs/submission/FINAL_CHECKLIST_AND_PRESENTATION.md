# ResearchLens: final checklist and professor presentation

This is the main readiness checklist for Ziyad Azzaz (231002972), Ali Bassem (231000323), and Abdelrahman Rowehil (231002537). It maps the supplied course handout to actual files and measured evidence. The authoritative course document is [NLP - Final Project.pdf](../references/NLP%20-%20Final%20Project.pdf). The proposal contains our design intentions; it does not add mandatory course requirements.

**Current conclusion:** the software and academic artifacts are prepared and checked. Answer generation/comparison quality remains weak. Student contribution records, registration, individual understanding, video review, portal upload and attendance still require the team. Passing software checks cannot certify those obligations or guarantee a mark.

## 1. Finished software and deliverables

- [x] Read the course handout and reviewed the ResearchLens proposal.
- [x] Supplied names/IDs for exactly three students are recorded.
- [x] Project-local Python 3.11 environment `.envs/NLP` and caches on E:.
- [x] Downloaded original official QASPER v0.3 train/validation/test files; audited schema, counts, missing text and paper separation.
- [x] Downloaded pretrained MiniLM and Qwen models; saved revisions and file SHA-256 hashes. Download scripts preserve the recorded revisions.
- [x] Scientific-text normalization, lexical tokenization and text-PDF extraction with actual page numbers.
- [x] Section-aware windows of 220 MiniLM wordpieces with 40 overlap and paragraph provenance.
- [x] TF-IDF, BM25, dense MiniLM/FAISS and hybrid RRF retrieval.
- [x] Local Qwen RAG, evidence-only instructions, abstention, source-ID checks and explicit context attribution.
- [x] Bounded task planner, real retrieval/verification tools, conditional retry and saved execution traces.
- [x] QA, selected-section summary, two/three-paper comparison and PDF upload workflows.
- [x] Streamlit interface with evidence passages, source metadata, agent trace and results views.
- [x] Actual retrieval/QA/evidence evaluation, paired agent ablation and separate comparison checks.
- [x] Preserved the earlier engineering run and documented the final disjoint question sample.
- [x] [Final notebook](../../ResearchLens_Final.ipynb): 9/9 code cells executed, zero error outputs; source appendix mirrors 19 core files.
- [x] [HTML reading copy](../../reports/ResearchLens_Final.html): actual saved notebook outputs and source listings; checked offline in Chrome.
- [x] Latest saved test run: 29 passing tests. Browser checks: 7 passed. Model hashes/source snapshots verified.
- [x] [Five-minute video](../../demo/ResearchLens_Demo.webm): fully decoded without errors; real captured app views, condensed with waits omitted and silent captions.
- [x] Public [GitHub repository](https://github.com/ZiyadAzzaz/ResearchLens-NLP), notebook, code, results and handoff documents.
- [x] Packaging scripts create full and smaller ZIPs and verify their CRC/content. Use freshly rebuilt bundles after subsequent edits.

These are observed checks, not an accuracy guarantee. See [the generated audit](../../reports/SUBMISSION_AUDIT.json) and [delivery status](../../reports/DELIVERY_STATUS.md).

## 2. Course requirements: satisfied evidence versus human confirmation

| Actual handout requirement | What we implemented / where to show it | Status |
|---|---|---|
| Exactly 3 students | Names/IDs in notebook and [team file](TEAM_AND_SUBMISSION.md) | Names supplied; each student must review them |
| Unique, advanced real-world NLP application | Evidence-based scientific-paper assistant; local retrieval, RAG, comparison and tools | Implemented; originality is assessed by the professor, not an automated check |
| One or more advanced NLP techniques | Transformer MiniLM, local Qwen LLM and RAG | Implemented; the handout does not require all listed model families |
| Appropriate preprocessing and representations | `src/preprocessing.py`, `src/chunking.py`, TF-IDF/BM25 and embeddings | Implemented |
| Appropriate performance evaluation | Saved manifests/predictions; Recall@K, MRR, evidence P/R/F1, answer EM/F1 and ablation | Completed on disclosed small samples; quality limitations remain |
| Meaningful technical implementation beyond an API wrapper | Own ingestion/chunking/ranking/RRF/provenance/orchestration/evaluation; local models | Implemented; no inference API key required |
| All members actively contribute | Honest dated contribution entries in `TEAM_AND_SUBMISSION.md` | Team must complete; suggested ownership is not proof of work |
| Markdown-documented complete `.ipynb` | `ResearchLens_Final.ipynb`: objectives, data, preprocessing, methodology, architecture, implementation, results and agent | Prepared and executed |
| Relevant execution outputs inside the notebook | Data/chunk/retrieval/model/agent/results/error-analysis outputs | Included; reading does not require rerunning |
| Additional files required to run, weights where applicable | Source, requirements, scripts, raw data, local pretrained models, manifests/licenses | Present locally/full ZIP; Git clone needs setup downloads |
| Demonstration video | `demo/ResearchLens_Demo.webm` and its recording manifest | Prepared; team must watch it and judge/add narration or record a continuous version if preferred |
| Online discussion: every member explains/justifies every part | This guide, viva questions and live-coding exercises | Rehearsal and attendance remain required |
| Idea-form and final submission deadlines | Team registration/portal records | Cannot be verified from project files; team must confirm |

The handout requires a demonstration video but does not specify a duration, narration, SQL database, deployment, CNN+RNN+LSTM together, or fine-tuning as mandatory. Do not describe optional choices as missing mandatory requirements. Final deadline stated in the supplied handout: **19 December 2026, 11:59 PM**; use Cairo time for the team. Idea-form deadline stated there: **5 December 2026, 11:59 PM**. Confirm actual registration and the announced discussion appointment with the course staff.

## 3. Agentic AI bonus: what we have and how to prove it

The bonus mentions meaningful capabilities such as decision-making, planning, tool use, multi-step execution **or** multi-agent collaboration. Our implementation is an explicit **bounded workflow agent**; it is not a multi-agent system. The handout does not require independent agents or a particular framework.

| Capability | Actual implementation | Evidence to open |
|---|---|---|
| Task planning | Routes QA/summary/comparison; creates per-paper/per-field jobs | `make_plan()` in `src/agent_workflow.py`; UI plan JSON |
| Tool utilisation | Calls retrieval and heuristic evidence verification on real paper text | UI tool steps; `ResearchIndex.search()` and `verify_evidence()` |
| Evidence-dependent decision | Checks whether sources are sufficient; records missing fields | `verify` states and coverage entries |
| Bounded retry | Expands a missing subtask's query and retrieval pool at most once | A real `retry` state; maximum is per subtask, not one total for an entire comparison |
| Multi-step execution | Plan → retrieve → verify → optional retry → synthesize → validate IDs | Ordered trace states and JSON execution files |
| Meaningful purpose | Requests evidence for comparison dimensions and discloses missing sources | Comparison evidence table and coverage/missing-field messages |

**Open this real example:** [comparison trace with one retry](../../outputs/agent_traces/6c67649f79f9.json). Search for `"state": "retry"`, inspect its input query, retrieved IDs and sufficiency result, then follow synthesis and citation validation. [discussion_examples.json](../../outputs/metrics/discussion_examples.json) lists real QA, summary and comparison executions. These examples demonstrate execution, not benchmark accuracy.

What to say: “We implemented a deterministic planner with evidence-dependent tool decisions and bounded retries. It makes the workflow inspectable and handles missing comparison fields. Our paired experiment did not show an answer-F1 improvement, so we do not claim one.”

- [x] Bonus component implemented and observable in code/UI/traces.
- [x] Its paired ablation is measured and saved.
- [ ] Each student can explain a real decision and its limitation.
- [ ] Professor assesses bonus eligibility and marks. We cannot certify awarded bonus marks.

The evidence checker uses similarity/lexical heuristics, not a semantic-entailment model. Valid source IDs and context attribution do not prove that every generated claim is supported.

## 4. Dataset, database and storage: use the correct terms

**Dataset:** QASPER is the scientific-paper question-answering dataset, not a SQL database. The local app also accepts text PDFs. Official split counts:

| Split | Papers | Questions | Use in this project |
|---|---:|---:|---|
| Train | 888 | 2,593 | Development/library demonstrations; pretrained models are not fitted on these answer labels |
| Validation | 281 | 1,005 | Small validation smoke run for configuration choice |
| Test | 416 | 1,451 | Source of the fixed final evaluation sample |
| Total | 1,585 | 5,049 | Original official paper-disjoint splits |

**Actual evaluation is sampled:** 60 final retrieval questions, 58 with mapped textual evidence, 50 QA questions and 12 paired agent-ablation questions. The three developer-curated comparison cases are a separate experiment. Do not say we evaluated every test question. Gold answers/evidence are scoring references, never generation inputs. The available paper text is the retrieval corpus at inference time.

| Storage | Exact location | What it is |
|---|---|---|
| Original dataset | `data/raw/qasper/` | Official JSON and archives; train/dev/test JSON files |
| Processed corpus | `data/processed/*.jsonl` | One paper record per line; rebuildable files |
| Vector search index | `data/processed/indexes/*.faiss` | Local FAISS `IndexFlatIP` indexes over normalized MiniLM vectors; exact inner product equals cosine for normalized vectors |
| Lexical representations | `ResearchIndex` in `src/retrieval.py` | TF-IDF sparse matrix and BM25 object built in memory for selected text |
| Model snapshots | `models/minilm/`, `models/qwen/` | Pretrained local weights/tokenizers/configs; revisions/hashes in `models/manifest.json` |
| Measurements | `outputs/metrics/` | CSV/JSON aggregates, predictions and experiment manifests |
| Agent records | `outputs/agent_traces/` | JSON plans, retrieved sources, decisions and responses |
| Uploaded PDFs | Streamlit upload/session and extracted paper objects | Used by the current app session; no persistent account/document-library database is implemented |

There is **no SQL/MongoDB server, user-account database, persistent annotation service or hosted vector database**. Those are not course-handout requirements. If the professor asks “Where is your database?”, explain the dataset, local index and metadata storage separately, then show the actual files. FAISS is the local vector-search component, not a relational database with users/tables/transactions.

Example answer: “We store the official corpus as JSON/JSONL and persist local FAISS indexes. Chunk metadata preserves paper, section, paragraph and real PDF-page provenance. We did not need an external database server for the current single-machine prototype.”

## 5. What is unfinished or limited

### Technical quality limits still present

- [ ] Improve generation quality in a future measured experiment. Final QA token F1 is **0.1334**, EM **0.0600** on 50 cases; abstention rate **0.36**.
- [ ] Improve generated comparison synthesis. Current expected-concept coverage is **0** on three developer cases. Displaying a field-evidence table does not fix the generated answer's accuracy.
- [ ] Demonstrate an answer-quality benefit from agent verification/retry. The current paired experiment shows no answer-F1 gain.
- [ ] Add stronger claim-support verification if needed. Current source-ID checks/context provenance are not entailment.
- [ ] OCR, robust figure/table/equation interpretation, persistent multi-user storage and hosted deployment remain future scope.
- [ ] Independently test setup on a teammate's machine. Mocked pinned-download checks and success on this computer do not prove every fresh installation works.

These limitations do not mean ingestion/retrieval/UI/agent code is absent. They mean functionality and answer quality must be evaluated separately. Do not tune against the final test sample or overwrite its saved results while trying improvements. There was no fine-tuning, no measured no-retrieval LLM QA control, and no CUDA inference in the installed CPU Torch build.

### Human tasks to finish before submission/discussion

- [ ] Confirm all names/IDs and actual three-member registration.
- [ ] Confirm the idea form was submitted; do not invent a registration record.
- [ ] Add dated, honest actual contributions to [TEAM_AND_SUBMISSION.md](TEAM_AND_SUBMISSION.md).
- [ ] Every member reads the entire notebook and core modules, not just their suggested review area.
- [ ] Every member rehearses the full live demo and one code modification.
- [ ] Watch the complete video, review its condensed/silent format and add narration or record a team-led version if desired/requested.
- [ ] Check portal upload limits and the announced discussion time.
- [ ] Confirm current submission arrangements and upload the selected complete package through the official channel.
- [ ] Reopen the uploaded/downloaded ZIP and keep a backup of the submitted version.
- [ ] All three students attend the discussion.

## 6. Exact files to submit

Use the latest **[full submission ZIP](../../reports/ResearchLens_Submission.zip)** after checking the audit. It includes:

- [x] `ResearchLens_Final.ipynb` — the required notebook with saved outputs and Markdown.
- [x] `reports/ResearchLens_Final.html` — convenient additional reading copy; the `.ipynb` remains the required academic file.
- [x] `src/`, `app/`, `scripts/`, `tests/`, `.streamlit/`, `launch.ps1` — implementation and reproducible tools.
- [x] `requirements.txt`, `requirements/lock.txt`, `requirements/dev.txt`, `pytest.ini` — dependencies and test configuration.
- [x] `data/raw/qasper/`, samples, data attribution/license and metadata.
- [x] `models/` with the local pretrained weights, tokenizer/config files, manifest and license. There are no project-trained/fine-tuned weights to supply.
- [x] `outputs/metrics/`, `outputs/agent_traces/`, relevant test logs and figures — measured evidence.
- [x] `demo/ResearchLens_Demo.webm`, captured views, recording manifest and demo guide.
- [x] `reports/RESULTS.md`, `reports/SUBMISSION_AUDIT.json`, `reports/DELIVERY_STATUS.md`.
- [x] README/start page and the requirement, walkthrough, checklist, team, viva, live-coding and discussion documents.

The smaller `reports/ResearchLens_Code_And_Notebook.zip` excludes pretrained weights and needs model downloads. Check whether that is acceptable under the professor's upload rules before using it as the sole submission. GitHub likewise excludes weights/raw downloads/indexes/environments. **A public GitHub link or notebook alone is not the full offline runnable bundle.**

ZIPs exclude `.envs/`, `cache/` and failed/raw recording attempts. Friends should create their own environment using `scripts/setup.ps1`; copying this machine's Conda environment is not a portable setup method.

## 7. What to open before screen sharing

Open these and keep them ready:

1. **[ResearchLens_Final.ipynb](../../ResearchLens_Final.ipynb)** in VS Code, with saved outputs visible. Select `.envs/NLP/python.exe` if you will execute cells.
2. **[reports/ResearchLens_Final.html](../../reports/ResearchLens_Final.html)** in a browser as a read-only backup requiring no Python execution.
3. **The running interface at `http://localhost:8501`**, after model warm-up.
4. **[RESULTS.md](../../reports/RESULTS.md)** and the notebook evaluation/error-analysis cells.
5. VS Code files: `src/chunking.py`, `src/retrieval.py`, `src/rag_pipeline.py`, `src/agent_workflow.py`, and `app/streamlit_app.py`.
6. **[The real retry trace](../../outputs/agent_traces/6c67649f79f9.json)** and the final experiment manifest.
7. **[The demo video](../../demo/ResearchLens_Demo.webm)** as a clearly labeled backup, not as a claim that the live app is currently executing.

Start the interface from the project-root PowerShell terminal:

```powershell
. .\scripts\environment.ps1
.\launch.ps1 -WarmModels
```

Wait for “Models ready” **and the local URL**, then open `http://localhost:8501`. Start well before the call; CPU loading/inference takes time and depends on memory pressure. Stop with Ctrl+C. The app is local; the GitHub repository is not a deployed web service. Do not run a full benchmark during the meeting. Reading saved outputs is valid; identify them as saved measured executions.

## 8. Professor-facing presentation sequence

Use this order, adapting the duration to the professor's allotted time:

| Step | Exactly what to open/do | What to explain |
|---|---|---|
| 1. Problem | Notebook introduction | “ResearchLens helps inspect research papers using retrieved evidence, local generation and traceable tool decisions.” |
| 2. Dataset | Notebook dataset cell; optionally open one raw QASPER record | Paper text, questions, answer categories, evidence paragraphs and official splits; no gold references in generation prompts. |
| 3. Preprocessing/representation | Notebook chunk example and `src/chunking.py` | Preserve scientific details, keep sections separate, explain 220/40 windows, overlap and provenance. Explain lexical versus transformer text handling. |
| 4. Baselines | Notebook retrieval table and `src/retrieval.py` | TF-IDF/BM25 versus dense MiniLM/FAISS; RRF combines ranks. Dense was selected on validation. |
| 5. Interface QA | `Explore papers` → select one paper → `Ask a question` → choose `Try a benchmark question` → `Explore evidence →` | Wait for real completion; inspect the actual answer and its limitations. Do not promise a correct response in advance. |
| 6. Evidence | Expand a `Supporting evidence` entry | Show original text, section, chunk and paragraph IDs. Explain PDF page numbers versus absent QASPER PDF pages. Distinguish context attribution from claim support. |
| 7. Bonus | Expand `Agent execution · plan, tools, decisions` | Show the plan and ordered real tool decisions. If this task has no retry, open the saved retry trace and explicitly identify it as a saved execution. |
| 8. Summary | Select one paper → `Summarize a section` → `Abstract` → submit | Explain section scope and source preservation. Inspect whether the requested structure was actually followed. |
| 9. Comparison | Select two papers → `Compare papers` → submit a field-based question | Show per-paper/per-dimension sources, missing fields and actual generated output. Explain weak synthesis and why unlike metrics cannot rank papers universally. |
| 10. PDF | `Add papers` → upload a readable text PDF → select it → summarize one page/section | Show actual page provenance. Explain 30 MB/200-page limits and lack of OCR. Uploaded content is not sent to an inference API. |
| 11. Evaluation | `Measured results` tab and notebook evaluation cell | Sample sizes, Recall@K/MRR, evidence P/R/F1, QA EM/F1 and the paired agent ablation. Show at least one failure. |
| 12. Code/questions | Open the requested `.py` module or source appendix | Trace a question through functions and show the relevant tests. Every member must be able to explain the whole flow. |

For a known repeatable workflow, the first training paper is **Minimally Supervised Learning of Affective Events Using Discourse Relations**. Its benchmark questions are available in the dropdown. The recorded demo's language question produced a wrong answer, while the abstract summary was more useful: that is an error-analysis example, not proof of reliable QA. A live demo may expose other failures; inspect the evidence rather than concealing them.

If the live app is slow, say that CPU inference is still running, then show the saved notebook/video/traces while clearly labeling them. If the professor asks to execute or modify code, use the actual project interpreter and the executable source file. Changes to source files require refreshing the notebook source appendix before the next final audit.

## 9. Know the code ownership and pipeline

`JSON/PDF → normalize → section chunks/index → agent plan → retrieve/check/retry → Qwen → source-ID checks → interface + trace`

| File | Be ready to explain |
|---|---|
| `src/data_loader.py` | Official schema, answer adapters, split audit |
| `src/preprocessing.py` | Text normalization, lexical tokens and PDF pages/limits |
| `src/chunking.py` | Tokenizer offsets, windows, overlap and paragraph IDs |
| `src/embeddings.py` | Pretrained normalized 384-dimensional MiniLM vectors |
| `src/retrieval.py` | TF-IDF, BM25, FAISS, paper filters and cache fingerprint |
| `src/hybrid_retrieval.py` | RRF formula and rank constant |
| `src/evidence_verifier.py` | Similarity/lexical heuristic and its failure modes |
| `src/rag_pipeline.py` | Local model loading, prompt, generation, abstention and ID checks |
| `src/agent_workflow.py` | Planning, tool calls, per-subtask retry, coverage and traces |
| `src/evaluation.py` | Retrieval/evidence/answer metric definitions |
| `scripts/evaluate.py` | Seed, sampled IDs, exclusions, predictions and paired ablation |
| `app/streamlit_app.py` | User controls, upload handling, session results and evidence/trace rendering |
| `tests/` | What behavior is verified; tests are not a benchmark accuracy claim |

Suggested review areas in the team file are not completed contribution claims. Each student should explain one component, a connection to another component, a failed example and a tradeoff. Practice with [VIVA_PREPARATION.md](../discussion/VIVA_PREPARATION.md) and [LIVE_CODING_PRACTICE.md](../discussion/LIVE_CODING_PRACTICE.md).

## 10. Results to report accurately

| Item | Observed final result / interpretation |
|---|---|
| Hybrid retrieval | Recall@10 ≈ 0.7747; MRR@10 ≈ 0.4861 on 58 text-evaluable questions |
| Dense retrieval | Recall@10 ≈ 0.6966; remained the QA default chosen from validation |
| QA generation | Token F1 ≈ 0.1334; EM 0.06 on 50 questions; a known weakness |
| Agent paired ablation | No answer-F1 improvement on 12 questions; do not claim otherwise |
| Generated comparison | Expected-concept coverage 0 on 3 developer cases; weak synthesis |
| Citation-ID validity | Identifier membership/context provenance, not factual correctness or entailment |
| Training | Pretrained models; no project fine-tuning or training benefit claimed |
| Hardware | CPU-only Torch build; detected RTX hardware does not mean CUDA inference was used |

The academic implementation and software checks are complete; performance limitations and the unchecked human tasks above are the remaining work. A mark depends on the professor's assessment of implementation, performance, originality, functionality and each student's understanding.
