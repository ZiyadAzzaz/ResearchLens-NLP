# ResearchLens — detailed implementation walkthrough

This explains the implementation that exists in this folder. It separates decisions, code, observed experiments and remaining limitations. Read it beside `ResearchLens_Final.ipynb`; inspect the named functions instead of memorizing this document.

## 1. Problem and course requirements

A research-paper answer should be traceable to a source. A general language model can answer plausibly without reading the selected paper. Keyword search can miss paraphrases. ResearchLens combines paper ingestion, lexical and semantic retrieval, evidence checks and local generation, with an inspectable agent workflow.

The supplied two-page course handout is the source of truth. It requires exactly three students, an advanced NLP application, appropriate preprocessing/representation and evaluation, a documented notebook with execution outputs, supporting files, and a demonstration video. The agent bonus recognizes meaningful planning, decisions, tools and multi-step execution. Transformers, LLMs and RAG meet the advanced-technique requirement; implementing CNNs, RNNs and LSTMs as well is not mandatory. Fine-tuning is also not mandatory.

We inspected both the handout and the ResearchLens proposal. The proposal is a plan, not evidence that work was completed. `docs/project/REQUIREMENTS_AND_DESIGN.md` maps the criteria to implementation evidence. The deadline is **19 December 2026 at 11:59 PM Cairo time**.

## 2. Environment and storage

The initially requested `nlp` environment was not found in Conda's registered environments or the searched locations. The user then explicitly authorized creating `NLP`. We created a Conda prefix environment at `PROJECT_ROOT/.envs/NLP`, on E:, using Python 3.11.18. It is activated by its full path; `conda activate NLP` alone need not resolve a prefix environment.

Why keep it local? It avoids altering other course environments and keeps project dependencies separate. `scripts/environment.ps1` chooses the exact interpreter, sets its library paths and puts model, pip, Torch, plotting and Jupyter caches under the project. `src/config.py` also configures local paths before the NLP libraries load. `.envs/` and `cache/` are machine-specific and should not be sent in the ZIP.

Observed hardware: Intel Core i7-11370H, 4 physical / 8 logical cores, about 15.79 GiB RAM, RTX 3050 Laptop GPU with 4 GiB VRAM. The installed PyTorch is **2.13.0+cpu**, so CUDA acceleration is not claimed. A compatible local CPU Torch installation was copied into NLP after a slow CUDA download attempt; provenance is recorded in `outputs/logs/local_torch_provenance.json`. Other environments were kept intact.

The Windows C: drive was full during development. We continued authorized E: project work without deleting or moving the user's C: files. The team should maintain free system-disk space for Windows and tools.

## 3. Data source and integrity

We use **QASPER v0.3**, a scientific-paper QA dataset from AllenAI. The Hugging Face repository's older dataset-loading script is not supported by current Datasets releases. Rather than execute remote code or substitute a different dataset, `scripts/prepare.py` downloads the official JSON archives linked by that loader and reads only permitted archive members.

Actual official splits:

| Split | Papers | Questions |
|---|---:|---:|
| Train | 888 | 2,593 |
| Validation | 281 | 1,005 |
| Test | 416 | 1,451 |
| Total | 1,585 | 5,049 |

`src/data_loader.py` reads the original paper-ID dictionary. A paper has a title, abstract, sections, paragraphs, questions, answer annotations and figure/table metadata. Answers can be extractive spans, free-form text, yes/no or unanswerable. **`False` is a valid “no” answer, not a missing value.** `answer_text` handles that explicitly.

`dataset_audit` checks cross-split paper overlap, counts questions/annotations/categories and records missing text. Original archives are retained, including original evaluator/README files. SHA-256 hashes and actual counts are in `outputs/metrics/dataset_audit.json`. Five real records are saved in `data/samples/five_real_records.json`; processed JSONL preserves the official split.

Why paper-disjoint splits? Randomly mixing questions from the same paper across development and testing would make evaluation less credible. Gold answers/evidence are used to score predictions, never supplied as generation context. Fitting TF-IDF/BM25 to the selected paper text is retrieval indexing, not training on its gold answers.

The web library shows training papers. Test data remains available to the experiment scripts. QASPER is an English NLP-paper benchmark, not evidence of general scientific or multi-paper performance. Dataset attribution and the CC BY 4.0 license text are included.

## 4. Two ingestion paths

**Structured QASPER:** preserve supplied sections and paragraphs; do not re-extract PDFs when clean structured text is already available.

**Uploaded PDFs:** `extract_pdf` in `src/preprocessing.py` uses PyMuPDF to read text blocks page by page. It preserves actual page numbers, uses stable content-based upload IDs, rejects password protection, limits size/pages, and reports image-only PDFs that need OCR. It uses page-based sections rather than guessing scientific headings.

Why this distinction? A dataset section name and a physical PDF page are different source locations. QASPER has no reliable page numbers, so its chunks use `page_number=None`. The system does not invent page references or reconstruct missing figure/table values.

## 5. Conservative text preprocessing

`normalize_text` applies NFC Unicode normalization, removes null characters and soft hyphens, and collapses whitespace. It preserves scientific numbers, negation, symbols, model names and terminology. It does not blindly remove stopwords or punctuation from transformer input.

There are two tokenization paths. `tokenize` provides lowercase lexical tokens for BM25 and TF-IDF. The MiniLM tokenizer provides actual subword/wordpiece offsets for chunking and transformer input. A scientific word may be several subwords, so words and model tokens are not interchangeable.

Why not aggressive cleaning? Removing “not,” signs, percentages or symbols can change a scientific claim. PDF extraction is imperfect; normalization reduces formatting noise without pretending to repair every equation or reading-order issue.

## 6. Section-aware chunking and provenance

`paragraphs` in `src/chunking.py` assigns stable paragraph IDs and preserves abstract, section and caption text. `chunk_paper` combines paragraphs within a section and uses tokenizer offsets to create windows of **220 MiniLM wordpieces with 40 overlap**. Windows never cross a section boundary.

The proposal suggested longer initial windows. We reduced them because this MiniLM encoder is configured for 256 tokens; 350–500-token windows would silently truncate important text. This is an engineering choice, not a universal optimum.

Each chunk contains its ID, paper ID/title, section, paragraph IDs/text mapping, actual or absent page number, token count and text. A long paragraph can occur in several windows, retaining the same original paragraph ID. Overlap helps boundary questions, but creates redundant context and affects evidence precision.

The notebook shows actual chunks and token counts. The paragraph mapping makes evaluation interpretable: “did we retrieve the human-annotated paragraph?” rather than comparing arbitrary chunk numbers with incompatible gold labels.

## 7. Baseline representations and retrieval

All methods live in readable Python; no retrieval framework hides the ranking logic.

| Method | Representation / score | Purpose and limitation |
|---|---|---|
| TF-IDF | Sparse term-frequency/inverse-document-frequency vectors; cosine via normalized sparse vectors | Classical baseline; transparent, but poor on paraphrases without shared terms |
| BM25 | Lexical term matching with frequency saturation and document-length normalization | Strong exact-term baseline for model/dataset names; cannot reliably resolve semantic paraphrases |
| Dense | Normalized MiniLM sentence vectors; cosine similarity | Captures semantic relatedness, which is not the same as answering the question |
| Hybrid | Reciprocal Rank Fusion of BM25 and dense ranks | Combines complementary rankings without mixing incompatible raw score scales; does not always win |

`src/embeddings.py` loads local `sentence-transformers/all-MiniLM-L6-v2`: a six-layer transformer producing 384-dimensional embeddings. Vectors are normalized. `ResearchIndex` in `src/retrieval.py` builds the sparse baselines and a CPU **FAISS IndexFlatIP**. Inner product of unit vectors equals cosine similarity. This is exact vector search, not an approximate large-corpus claim.

RRF in `src/hybrid_retrieval.py` sums `1/(60+rank)` over input rankings. Agreement can raise a passage's fused score. A zero-match lexical query does not inject arbitrary positive BM25 ranks. Searches are filtered to the selected paper; multi-paper tasks retrieve each paper separately so one paper cannot crowd another out.

Index fingerprints include text and model metadata, so changed content/model snapshots rebuild vectors. Indexing a paper's available text is normal inference-time retrieval.

**Our baselines:** TF-IDF and BM25 are classical baselines; dense is a transformer baseline; hybrid is a fusion method compared against them. The agent also has an ablation baseline with verification/retry disabled. The preserved first engineering run is a historical run, not another model family.

## 8. Why dense is the default, even if a test table favors hybrid

We selected dense from a fixed-seed validation smoke experiment: 12 questions, 10 with mapped text evidence. Dense had the highest Recall@5 in that small validation run. All four methods remain available in the interface and are measured on identical test questions.

The final test table can favor hybrid. We do not switch the reported QA retriever after inspecting test results. This separates model/parameter selection from final reporting. A larger validation study could guide a future version; it must precede another untouched final evaluation.

## 9. RAG and local generation

`src/rag_pipeline.py` implements retrieval-conditioned generation using local **Qwen2.5-0.5B-Instruct**, a pretrained instruction-tuned causal transformer. There is no fine-tuning, optimizer or API-only chatbot wrapper. The notebook prints the actual architecture/configuration and parameter count.

The pipeline receives a question, selects retrieved evidence, maps it to E1/E2/etc., builds a prompt using Qwen's chat template, and generates greedily. The system prompt says to use evidence only, treat paper text as untrusted data, avoid invented results and abstain when the answer is absent. QA output is limited to 220 new tokens; comparison tables receive 420. Context is bounded at 6,500 generator tokens.

The standard memory-mapped weight conversion path stalled/crashed on this Windows setup. We verified the Qwen file hash against the publisher and changed loading to explicit safetensor bytes, assigning tensors to the published architecture. `accelerate.init_empty_weights(include_buffers=False)` avoids duplicate parameter initialization while preserving ordinary positional buffers. This loads pretrained weights; it is not model training. The repaired loader and a real generation are covered by integration tests.

Models can be warmed on the main thread before Streamlit creates its worker. The four-thread CPU limit is therefore applied unconditionally inside embedding/generation calls, not only in the cached loader. The launch environment also sets OMP_NUM_THREADS, MKL_NUM_THREADS and OPENBLAS_NUM_THREADS to 4 before numerical libraries load, so new workers inherit the limit. A real worker-thread test checks the callable behavior. This maintains the intended CPU configuration in UI workers without changing prompts, data or model weights.

## 10. Citations, context provenance and honesty

For the final demo, continuous browser recording overloaded this laptop. The recorder therefore supports a clearly labeled condensed walkthrough: it performs real browser tasks, waits for actual completion, captures those views and assembles them into a captioned video. Playback omits inference waits and must not be presented as a latency measurement. Original stills and the recording manifest preserve that distinction. Streamlit's file watcher is disabled for the packaged app to avoid repeated watchers over the large local environment/model folder; restart the app after code changes.

Three different claims must not be confused:

1. **Identifier validity:** E1 exists in the retrieved source map.
2. **Context provenance:** the identified passage was supplied to the generator.
3. **Claim support/entailment:** the passage actually supports a specific answer sentence.

The project implements identifier checks and context provenance. It does not implement a reliable semantic entailment proof. A plausible answer can still be wrong.

The first engineering run showed that the small model frequently omitted citation labels. It caused 70% excerpt fallback. A synthetic citation-format example was tested on training/validation questions but did not solve the omission. The final design gives Python ownership of the context-reference list: if the answer has no citation IDs, it is displayed with **Retrieved context: [E1] …**, `citation_mode='context_provenance'`, and `claim_support_verified=False`. The interface explains that these are supplied passages, not automatically verified sentence-level support.

If the model invents unknown numeric/source IDs, the validator still fails closed to exact evidence excerpts. Explicit insufficient-evidence output becomes abstention. Valid model-selected citation IDs are preserved but still do not establish entailment. The UI links labels to inspectable title/section/chunk/paragraph evidence.

Why this design? It avoids discarding every otherwise useful answer solely because a small model misses formatting, while making the weaker attribution explicit. Do not describe context-ID validity as “100% factual accuracy.”

## 11. Bounded agent workflow and bonus

`make_plan` and `ResearchAgent` in `src/agent_workflow.py` implement an explicit state machine. The planner routes QA, selected-section summaries and comparisons. It creates per-paper subtasks. Multi-part questions can request separate dataset/metric/method checks; comparisons use methodology, dataset, model, metrics and results, with additional language/domain fields when requested.

Actual stages are: plan → retrieve → verify → optionally retry → synthesize → validate citations. The verifier checks source metadata and heuristic relevance: embedding cosine at least .25 **or** lexical term overlap at least .5. A selected-section summary checks valid section coverage rather than literal overlap with “summarize.” These are heuristics, not entailment or scientific-truth tests.

If a subtask lacks sufficient evidence, the agent expands its query and retrieval pool at most once. There is no unbounded loop. `max_retries=1` means **one per subtask**; comparisons have several subtasks, so a whole-task retry count can exceed one. Remaining missing fields are disclosed. Empty evidence causes abstention without invoking generation.

Why is this agentic? It plans a task, calls real tools, and makes evidence-dependent decisions about retrying, continuing or abstaining. The planner is deterministic; it is not an LLM general-purpose researcher or a network of independent agents. The bonus evidence is actual tool execution and traces, not just a diagram or a framework name.

Every saved trace records the request, plan, tool inputs/outputs, source IDs/scores, evidence decisions, retries, raw/final answers and citation mode/validation. The app lets the professor inspect those steps.

## 12. Multi-paper comparison

Each paper is searched independently for corresponding fields. The app shows the model response and a structured table of retrieved evidence excerpts by paper/dimension. Missing fields are marked. Scores from different datasets, tasks, metrics or evaluation conditions cannot establish a common winner.

QASPER does not itself validate comparison. `scripts/evaluate_comparison.py` runs three separate, source-checked developer cases using training papers about Japanese affective events, German/English poetry and Chinese clinical text. The source facts were checked against real titles/abstracts and stored with the rubric. They are not an independent human study.

The final generated-answer concept coverage is weak; the measured file must be read honestly. Retrieved-source coverage and table completion are different from generated comparison correctness. This is an important remaining quality limitation and a priority for future work.

## 13. Evaluation definitions and experiments

`src/evaluation.py` implements project-specific metrics. We do **not** claim official QASPER leaderboard scores.

- **Recall@5/@10:** fraction of mapped gold paragraphs touched by the first 5/10 retrieved chunks.
- **MRR@10:** reciprocal rank of the first chunk containing a gold paragraph, zero if absent in the first 10.
- **Evidence precision/recall/F1:** overlap between unique predicted paragraph IDs in top-5 chunks and the union of annotator evidence paragraphs.
- **Answer EM/token P/R/F1:** normalized answer-body token overlap against human references; a best-F1 reference supplies coherent P/R/F1, and EM accepts any exact normalized reference. Citation/context metadata is excluded. Abstention maps to the unanswerable token.
- **Agent task success:** declared proxy requiring answer F1 ≥ .5, valid citation status and no excerpt fallback.
- **Source gold alignment:** fraction of cited context sources touching gold evidence, not semantic claim support.
- **Completion/verification:** operational workflow measures, not correctness judgments.

Gold evidence is matched to normalized original paragraph text. Figure-only/unmapped cases are disclosed and excluded from text retrieval aggregates when no gold text maps. If only part of a paragraph is touched, it counts as paragraph coverage; this can overestimate usable evidence. All-annotator unions are another project-specific choice.

Aggregate retrieval and QA scores are arithmetic means of the per-question scores (macro averages over the evaluated questions). They are not one global token-level micro F1. Per-question rows are retained so the aggregation can be checked.

Experiments compare TF-IDF/BM25/dense/hybrid, score generated QA and evidence, and compare the same agent questions with verification/retry enabled versus disabled. The final sample contains 60 questions, 50 QA predictions and 12 paired ablation cases. Actual text-evaluable counts, excluded IDs, settings and runtimes are saved in the manifest. Atomic checkpoints preserve completed questions.

## 14. Development iteration and final test separation

The initial seed-42 test run exposed the citation omission problem and is retained unchanged in `outputs/metrics/baseline_v1/`. After development-only checks and the context-attribution design change, final reporting uses **seed 43**, excluding **all 60** previously inspected test IDs. The audit verifies disjointness.

The two samples differ. Do not claim that their score difference proves a causal improvement. We did not train weights or optimize parameters against final test scores. The final configuration is fixed and weak results remain visible.

The two engineering test samples are disjoint by **question ID**; they are not guaranteed to contain entirely different papers. The official train/validation/test partition is still paper-disjoint. This distinction is recorded rather than claiming an untouched new-paper benchmark.

Read `reports/RESULTS.md`, `outputs/metrics/experiment_manifest.json`, per-question JSON/CSV and the comparison file for observed numbers. The final QA token F1 is approximately **0.133**, EM **0.06**; the final hybrid retrieval Recall@10 is approximately **0.775**, MRR@10 **0.486** on 58 text-evaluable questions. The ablation does not establish an answer-quality improvement. Three generated comparison cases have zero expected-concept coverage in this run. These facts are limitations, not items to hide.

## 15. Interface and software checks

`app/streamlit_app.py` provides a training-paper library, PDF upload, QA, section summaries, two/three-paper comparison, evidence links, task traces, JSON download and measured-result tabs. Streamlit was selected for a local student-friendly Python interface; cloud deployment/authentication is outside scope.

Unit tests cover normalization, token windows/provenance, four retrieval paths, RRF, answer schemas, leakage detection, metrics, source validation/provenance, evidence rejection, retry bounds, planning, summary scope, PDF pages and Windows log encoding. Integration tests use actual downloaded data, MiniLM, FAISS and Qwen. `scripts/check_web.py` uses real Chrome for seven rendering/navigation/control/upload/mobile checks. No mocked model is presented as a measured model result.

Windows PowerShell saved redirected native logs as UTF-16, causing the notebook's final log-display cell to fail initially. `src/artifacts.py` now detects UTF-16 BOMs or UTF-8, so report, audit and notebook can read actual logs consistently. The executed notebook is saved even when an error occurs, making failures visible rather than silently claiming success.

## 16. Submission and discussion

The submission must include the final notebook **and** imported source modules, requirements, launch/setup scripts, data/model provenance and needed assets, actual outputs, and a real demonstration video. The full local ZIP includes pretrained weights; the smaller code/notebook bundle needs model preparation. Neither includes the machine-specific environment/cache.

Before discussion, each student should explain the whole path, not only an assigned module. Rehearse changing top-k, chunk size, retrieval method, threshold and retry count. Explain what changes, why and which validation to rerun. Use `VIVA_PREPARATION.md` and `LIVE_CODING_PRACTICE.md`.

What remains human work: actual contribution records, idea-form confirmation, studying/understanding, reviewing the video and adding narration if desired, and university upload. What remains a technical quality limitation: weak local generation, weak comparison synthesis, heuristic relevance, missing OCR/table/equation understanding and preliminary evaluation. Improving these requires a documented new development cycle and a fresh evaluation; it is not something to claim completed because the code runs.
