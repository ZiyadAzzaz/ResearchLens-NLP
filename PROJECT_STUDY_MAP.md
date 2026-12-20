# ResearchLens: your complete study and discussion map

**Start here. Read in order. Keep the notebook and code beside this guide.**

Team: Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).

This guide explains the implemented main ResearchLens version in simple English. It is a study route, a file map and a discussion script. It does not certify that the students have already understood or contributed to every part. Record your actual work honestly.

## 1. First, know which files you are using

| What you need | Open |
|---|---|
| This study route | `PROJECT_STUDY_MAP.md` |
| Academic notebook with saved outputs | [ResearchLens_Final.ipynb](ResearchLens_Final.ipynb) |
| Notebook without Jupyter | [reports/ResearchLens_Final.html](reports/ResearchLens_Final.html) |
| Small submission setup/inclusions | [COMPACT_SUBMISSION_README.md](COMPACT_SUBMISSION_README.md) |
| Actual measured results | [reports/RESULTS.md](reports/RESULTS.md) |
| What is checked and what is pending | [reports/SUBMISSION_AUDIT.json](reports/SUBMISSION_AUDIT.json) |
| Detailed technical explanation | [PROJECT_WALKTHROUGH.md](docs/project/PROJECT_WALKTHROUGH.md) |
| Professor questions | [VIVA_PREPARATION.md](docs/discussion/VIVA_PREPARATION.md) |
| Requirements, bonus and submission | [FINAL_CHECKLIST_AND_PRESENTATION.md](docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md) |
| Actual contribution record | [TEAM_AND_SUBMISSION.md](docs/submission/TEAM_AND_SUBMISSION.md) |

The original project has direct notebook/video copies under `FINAL_SUBMISSION/`. These are convenient for reading or separate uploads. The small ZIP contains the complete source folder structure. **Extract it before trying to run it. A notebook alone cannot supply the modules it imports.**

The main notebook, compact notebook and frozen full-release notebook contain the same evaluated core implementation. Ali's trial is a separate implementation; do not mix its revised scores or notebook with ours. The full frozen release is available on [GitHub Releases](https://github.com/ZiyadAzzaz/ResearchLens-NLP/releases/tag/v1.0-submission). Later documentation and compact-packaging improvements live in the main repository.

## 2. Your route for learning everything

Suggested times are study estimates, not measured application runtimes. Spend longer wherever you cannot explain the checkpoint.

| Stop | Time | Read/open | You can move on when you can explain... |
|---|---:|---|---|
| A | 10 minutes | Sections 3–4 below | The problem, features and complete pipeline in your own words |
| B | 20 minutes | Sections 5–6; notebook sections 1–2 | Dataset, splits, normalization, tokens, chunks and provenance |
| C | 25 minutes | Sections 7–8; notebook sections 3–4 | Baselines, embeddings, FAISS, RRF and local generation |
| D | 20 minutes | Sections 9–10; notebook sections 5–6 | Citations, agent decisions, retries and comparison limitations |
| E | 25 minutes | Sections 11–12; notebook sections 7–9 | Metric definitions, actual results and what they do not prove |
| F | 20 minutes | Sections 13–15 | Which files implement each behavior and how to run/check them |
| G | 20 minutes | Sections 16–18 | A live demonstration, common questions and your own contribution |

For each stop: read the explanation, open the named function, inspect a real output, close the guide, and explain it aloud. If you only recognize the terminology, repeat the stop. Understanding means connecting the input, transformation, output and limitation.

## 3. Explain the project in one minute

> ResearchLens is a local assistant for investigating scientific papers. A user selects papers or uploads readable PDFs, asks a question, requests a section summary, or compares papers. We split the text into traceable chunks, compare lexical and semantic retrieval methods, and supply retrieved passages to a local language model. A bounded agent plans searches, checks evidence heuristically, and may retry. The interface shows the answer, source passages and execution trace. We measured retrieval and answer quality separately. Retrieval is more successful than generation; the small model still produces wrong answers and weak comparisons.

The real problem is finding and inspecting relevant information in long research papers. Keyword search can miss paraphrases; an LLM can produce a plausible answer without reliable paper support. Our implementation makes retrieval, sources and decisions visible. It does **not** guarantee scientific truth or replace reading the evidence.

Implemented features: paper QA, selected-section summaries, comparisons of two or three papers, readable-PDF upload, evidence navigation, execution traces, downloadable results and a measured-results tab. There is no OCR, account system or multi-user document database.

## 4. Follow one request through the system

```text
Selected QASPER papers or uploaded text PDF
    -> text and source locations
    -> conservative normalization
    -> section-aware chunks
    -> TF-IDF/BM25 objects + MiniLM vectors + FAISS index

User question/task
    -> agent builds jobs for the selected papers/fields
    -> index retrieves candidate chunks for each job
    -> heuristic verifier accepts/rejects evidence
    -> if missing: at most one expanded retrieval per job
    -> selected passages receive E1/E2/... identifiers
    -> local Qwen generates from question + evidence
    -> software checks source identifiers / handles refusal or fallback
    -> interface shows response, evidence, comparison table and trace
```

Three objects connect almost everything:

| Object | Contains | Why it matters |
|---|---|---|
| Paper | ID, title, abstract, sections/paragraphs; QASPER also has annotations | Original text source; annotations are scoring references, not model context |
| Chunk | ID, text, paper/title, section, original paragraph IDs, token count, optional page | Search unit with a path back to the original source |
| Result/trace | Plan, tool states, answer, sources, checks, coverage, retries and timing | Explains what actually happened during a request |

**Exercise:** find one `[E1]` in a saved trace. Follow it to its chunk, paragraph IDs, section and paper. An E-label is local to that result; E1 does not mean the same passage in every answer.

## 5. Stop B: understand the dataset

Open [src/data_loader.py](src/data_loader.py), especially `load_split`, `answer_text`, `references` and `dataset_audit`. Then open notebook section **1. Dataset and integrity**.

QASPER v0.3 contains questions about NLP research papers, human answers and human evidence annotations. We downloaded the official original archives. The model is pretrained; we did not fine-tune it on the QASPER labels.

| Official split | Papers | Questions | Use |
|---|---:|---:|---|
| Train | 888 | 2,593 | Development and interface library examples |
| Validation | 281 | 1,005 | Small configuration-selection smoke experiment |
| Test | 416 | 1,451 | Sampling source for final reported evaluation |
| Total | 1,585 | 5,049 | Dataset size, not the number of evaluated questions |

Important distinctions:

- A paper is one document. One paper can have many questions and several answer annotations.
- Answers can be spans, free-form text, yes/no or unanswerable. Boolean `False` means a valid “no” answer; it must not be lost as an empty value.
- The official paper splits are disjoint. This prevents a paper's questions being casually mixed across development and testing.
- Gold answers and evidence are used by evaluation. `chunk_paper` indexes paper text, not those answer labels.
- Reading test paper text for retrieval is necessary at inference time. Providing the human test answers to the generator would be leakage.
- We evaluated samples, not all 1,451 test questions.

Open [dataset_audit.json](outputs/metrics/dataset_audit.json), [five_real_records.json](data/samples/five_real_records.json), and [data/README_data.md](data/README_data.md). Original raw data is present in the full bundle; the compact bundle downloads it during setup.

**Checkpoint:** explain the difference between a dataset split, a selected paper, a question and a reference answer. Explain why “we use the training split” does not mean “we trained Qwen.”

## 6. Stop B: preprocessing and chunks

Open [src/preprocessing.py](src/preprocessing.py) and [src/chunking.py](src/chunking.py). Follow notebook section **2**.

| Function | Input -> output | Reason |
|---|---|---|
| `normalize_text` | Messy string -> Unicode/whitespace-normalized string | Reduce formatting noise while preserving scientific meaning |
| `tokenize` | String -> lowercase lexical tokens | Matching for TF-IDF/BM25 and lexical relevance |
| `extract_pdf` | PDF bytes -> paper object with actual page sections | Use uploaded readable PDF text and real page locations |
| `paragraphs` | Paper -> original paragraph records | Give text stable source identifiers |
| `chunk_paper` | Paper + tokenizer -> bounded section windows | Search text without exceeding the embedding model's input budget |

We preserve negation, numbers, model names and scientific symbols in transformer text. Removing “not” or “95.3%” can change the claim. We do not blindly remove all stopwords or stem the transformer input. Lowercase lexical tokens are a separate representation.

PDF limits are 30 MB and 200 pages. Password-protected and image-only documents are rejected or reported. There is no OCR. QASPER sections are supplied by the dataset; uploaded PDF sections are `Page 1`, `Page 2`, etc. QASPER does not provide reliable physical page numbers, so we do not invent them.

Chunks contain **220 MiniLM wordpieces**, with **40 wordpieces overlap**, and stay within section boundaries. The next window advances by 180 tokens. A wordpiece is a model subword token, not necessarily an English word. MiniLM's configured input limit is 256 tokens; shorter windows avoid silent truncation. This was a reasoned engineering choice, not an experimentally proven universal optimum.

Overlap helps retain information near boundaries, but repeats text and can reduce evidence precision. Original paragraph IDs connect windows back to the annotations. A chunk can touch more than one paragraph, and a long paragraph can appear in several chunks.

**Checkpoint:** show one real chunk in the notebook. Identify its text, chunk ID, paper ID, section, paragraph IDs, token count and page field. Explain why 220 words and 220 wordpieces differ.

## 7. Stop C: understand the four retrieval methods

Open [src/retrieval.py](src/retrieval.py), [src/embeddings.py](src/embeddings.py), and [src/hybrid_retrieval.py](src/hybrid_retrieval.py). Follow notebook section **3**.

| Method | Simple explanation | Strength | Limitation |
|---|---|---|---|
| TF-IDF | Sparse weights reward terms common in a passage but less common across passages | Transparent lexical baseline | Misses paraphrases without shared terms |
| BM25 | Lexical score with term-frequency saturation and length normalization | Useful for exact model/dataset names | Related meanings without shared words are difficult |
| Dense | MiniLM embeds query and chunks into normalized 384-number vectors | Can retrieve semantic paraphrases | Related text may still fail to answer the question |
| Hybrid | RRF combines BM25 and dense rank positions | Combines complementary rankings | Can also combine errors; it is not guaranteed to win |

MiniLM is a six-layer pretrained Transformer encoder. `get_encoder()` loads it; `encode()` obtains normalized vectors. It retrieves representations; it does not write the final answer.

FAISS `IndexFlatIP` stores and searches vectors. With unit-normalized vectors, inner product equals cosine similarity. “Flat” means exact search in this implementation; we do not claim a massive approximate-search system. TF-IDF and BM25 are built from the selected text. Persistent FAISS indexes are rebuildable, not the original dataset.

`ResearchIndex.__init__` builds/loads representations. `ResearchIndex.search` ranks chunks, filters to the selected paper and returns scores plus metadata. Its cache fingerprint includes text and model metadata so changed inputs should not silently reuse old vectors.

RRF score is `sum(1 / (60 + rank))`. It combines ranks because BM25 and cosine raw scores have different scales. **Illustration, not an experimental result:** a passage ranked 2nd by BM25 and 5th by dense gets `1/62 + 1/65`. Agreement can improve its fused position.

Our classical baselines are TF-IDF/BM25; dense is the Transformer retrieval comparison; hybrid is rank fusion. We do not have a separately measured no-retrieval generative QA control, so we cannot claim a measured gain over an LLM answering without retrieval.

### Why is dense the default if hybrid wins the final retrieval table?

The small validation check sampled 12 questions, with 10 mapped text-evaluable cases. Recall@5 was dense **0.515**, hybrid **0.385**, BM25 **0.355**, TF-IDF **0.300**. Dense was selected before final reporting. See [validation_retrieval_summary.csv](outputs/metrics/validation_retrieval_summary.csv).

The UI/agent and final QA experiment use dense by default. `ResearchIndex.search()` itself has a hybrid default; some illustrative notebook calls use that function default. Always inspect the explicit method parameter and experiment manifest. We did not change the final QA setting after seeing hybrid's stronger final retrieval result.

**Checkpoint:** explain sparse versus dense, normalization, cosine, exact FAISS search and why rank fusion is different from averaging incompatible raw scores.

## 8. Stop C: understand local RAG and the model

Open [src/rag_pipeline.py](src/rag_pipeline.py). Follow notebook section **4**.

RAG means retrieving relevant external text and conditioning generation on it. It does not mean updating the model weights. Our local generator is **Qwen2.5-0.5B-Instruct**, an instruction-tuned causal Transformer that predicts the next token from previous context.

| Component | Actual architecture/role |
|---|---|
| MiniLM | Six-layer encoder, 384-dimensional retrieval embeddings |
| Qwen | Causal decoder model; saved config has 24 layers, hidden size 896, 14 attention heads and 2 key/value heads |
| Our Python pipeline | Ingestion, chunking, ranking/fusion, planning, evidence checks, prompting, source mapping and evaluation |

We used existing pretrained weights, not an optimizer/training loop. `models/manifest.json` records exact revisions, sizes and hashes. `requirements/lock.txt` records the experiment environment. We use a CPU Torch build on this laptop; the presence of an NVIDIA GPU does not establish CUDA inference.

Follow these functions:

1. `load_generator()` loads the tokenizer, architecture and local safetensors. Explicit byte loading avoids the problematic Windows memory-mapped conversion path observed during development. This changes loading, not training.
2. `LocalGenerator.generate()` builds source-labeled context and uses Qwen's chat template. Instructions require evidence-only answers, citations and refusal if information is absent. Paper text is treated as data.
3. `generate_answer()` deduplicates chunks, creates the E-label source map, calls generation when evidence exists and handles citation/refusal outcomes.

Generation is greedy (`do_sample=False`). QA normally allows 220 new tokens; comparisons allow 420. Input is capped at 6,500 generator tokens. Output budget is different from the 220-token MiniLM chunk budget. Fixed CPU threading helps this laptop; it is not evidence that all hardware will give identical timing or outputs.

**Checkpoint:** explain the two different models, what each receives/returns, and why prompting with evidence does not guarantee a correct answer.

## 9. Stop D: citations, refusals and fallback

Three different things are easy to confuse:

| Term | What it means | What it does not prove |
|---|---|---|
| Identifier validity | `[E1]` exists in the source map | Its text supports the answer |
| Context provenance | The passage was supplied to Qwen | Qwen used it correctly |
| Claim support | A source actually supports a particular claim | Not reliably established by our software |

| Situation | Delivered behavior |
|---|---|
| No accepted evidence | Abstention; no generator call |
| Model explicitly says insufficient evidence without E-citations | Standardized abstention |
| Model omits citations and does not invent another numbered reference | Keep model answer and append `Retrieved context: [E1] ...`; disclose provenance only |
| Model uses valid E-identifiers | Keep answer/citations, with the same claim-support limitation |
| Model invents invalid references | Exact excerpt fallback from retrieved sources |

`validate_citations()` checks identifiers. `excerpt_answer()` supplies the fallback. The interface labels generated responses, evidence excerpts and abstentions. It clears old answers when papers, task/section or retrieval settings change, and clears a previous result on new submission.

**Checkpoint:** if the professor asks “Are citations verified?”, say: “We check identifier membership and expose context provenance. We do not prove semantic entailment; the source still needs inspection.”

## 10. Stop D: the agent and comparison

Open [src/agent_workflow.py](src/agent_workflow.py), especially `make_plan()` and `ResearchAgent.run()`. Open [src/evidence_verifier.py](src/evidence_verifier.py). Follow notebook sections **5–6**.

The planner is deterministic Python routing. It creates jobs for papers and fields, rather than asking an LLM to invent a plan. A comparison normally checks methodology, dataset, model, metrics and reported results for each paper. Language/domain jobs can be added when requested. Some multi-part QA questions also produce multiple field checks.

The verifier requires valid source metadata plus **cosine >= 0.25 OR lexical question-term overlap >= 0.5**. Broad selected-section summaries use scoped coverage rather than matching the word “summarize.” These are relevance heuristics, not field-level correctness or entailment tests.

If a job has insufficient evidence, the agent expands the query and searches a larger pool, at most once for that job. A whole comparison can have multiple retries because it has several jobs. Accepted evidence is balanced across fields; missing evidence is reported. The same passage can contribute to several fields, and wrong-field passages are a known weakness.

The state order is `plan -> retrieve -> verify -> optional retry -> synthesize -> validate_citations`. The final answer is generated; the comparison evidence table is a separate software-built view of retrieved text. Showing a table does not prove the generated comparison or its field assignments are accurate.

### How to show the bonus using a real trace

Open [6c67649f79f9.json](outputs/agent_traces/6c67649f79f9.json). This recorded comparison has one retry. Search for `"state": "retry"`, read its query and retrieved IDs, and follow the later answer/citation state. [discussion_examples.json](outputs/metrics/discussion_examples.json) indexes QA, summary and comparison examples.

The notebook's empty-index example is a **controlled branch test**, not successful scientific retrieval. It checks that missing evidence triggers bounded retry and abstention. The saved comparison trace above shows a retry in a real execution; neither example establishes a general answer-quality improvement.

The bonus is implemented through planning, meaningful tool use, evidence-dependent decisions and multiple steps. We do not claim independent agents or general autonomous scientific research. The professor decides bonus eligibility and marks.

**Checkpoint:** show an actual tool input/output, explain why a retry happened, identify the budget, and show what happens if the retry still fails.

## 11. Stop E: understand evaluation before memorizing scores

Open [src/evaluation.py](src/evaluation.py), [scripts/evaluate.py](scripts/evaluate.py), and [experiment_manifest.json](outputs/metrics/experiment_manifest.json). Follow notebook section **7**.

| Metric | Meaning | Small teaching example, not our benchmark result |
|---|---|---|
| Paragraph Recall@K | Fraction of mapped gold paragraphs touched by the top K chunks | Retrieve 2 of 4 gold paragraphs -> 0.5 |
| MRR@10 | Mean reciprocal rank of first gold-containing chunk, zero if absent in top 10 | First useful chunk at rank 3 -> reciprocal rank 1/3 |
| Evidence precision | Gold-overlapping retrieved paragraph IDs / all retrieved paragraph IDs | Retrieve 4 paragraph IDs, 1 gold -> 0.25 |
| Evidence recall | Retrieved gold paragraph IDs / gold paragraph IDs | Find 1 of 2 gold IDs -> 0.5 |
| Evidence F1 | Harmonic mean of evidence precision and recall | `2PR/(P+R)` |
| Answer exact match | Normalized predicted answer equals any reference | “BERT” versus “bert” can match after normalization |
| Answer token F1 | Token overlap precision/recall against a human reference | Copying extra text can reduce precision |

The metrics normalize answers and remove citation/context-footer metadata before scoring. A best-F1 reference supplies consistent token P/R/F1; exact match accepts any matching normalized reference. Abstention is scored as `unanswerable`. Human annotators can disagree. Aggregates average question-level scores; these are not one global micro F1.

Gold evidence is mapped to original paragraph IDs. The union across annotations is used. Touching part of a paragraph counts as coverage of that paragraph, which may overestimate usable evidence. Figure-only/unmapped evidence is not silently counted as a text retrieval success.

Final protocol: seed **43**, **60** sampled test questions, **58** with mapped text evidence for retrieval, **50** QA cases and **12** paired agent-ablation cases. We excluded all 60 question IDs used in the earlier inspected seed-42 engineering sample. This means question-ID separation, not a guarantee of newly unseen papers. Official train/validation/test papers are separately disjoint.

The old run remains under `outputs/metrics/baseline_v1/`. It uses a different sample/policy, so before/after aggregate changes do not establish a causal improvement. Ali's revised evaluation also reuses inspected cases; do not present it as a fresh independent test.

**Checkpoint:** explain why a good Recall@10 does not automatically produce a good answer, and why “citation_valid = 1” is not “100% accuracy.”

## 12. Stop E: our actual results and conclusions

These values come from the saved files linked below. They are preliminary project metrics, not official QASPER leaderboard scores.

### Retrieval: 58 mapped questions

| Method | Recall@5 | Recall@10 | MRR@10 | Evidence P | Evidence R | Evidence F1 |
|---|---:|---:|---:|---:|---:|---:|
| TF-IDF | 0.4379 | 0.6632 | 0.3286 | 0.0930 | 0.4379 | 0.1491 |
| BM25 | 0.4511 | 0.6632 | 0.3381 | 0.0887 | 0.4511 | 0.1442 |
| Dense | 0.5204 | 0.6966 | 0.4311 | 0.1181 | 0.5204 | 0.1870 |
| Hybrid | 0.6236 | 0.7747 | 0.4861 | 0.1243 | 0.6236 | 0.1997 |

Source: [retrieval_summary.csv](outputs/metrics/retrieval_summary.csv). Hybrid has the strongest final measured retrieval results. It covers about 77.47% of mapped gold paragraphs at top 10 on average; that is not the percentage of correctly answered questions. Evidence precision remains low because retrieved chunks also contain many non-gold paragraphs.

### Answer quality: 50 questions

| Measurement | Recorded value | Interpretation |
|---|---:|---|
| Exact match | 0.0600 | 3 of 50 predictions match a reference after normalization |
| Token F1 | 0.1334 | Low answer-token overlap; not “13.34% factual accuracy” |
| Token precision | 0.1938 | Extra or wrong generated text limits overlap precision |
| Token recall | 0.1292 | Much reference answer content is missing |
| Abstention | 0.36 | 18 of 50 outputs refuse to answer |
| Excerpt fallback | 0.00 | No final sampled answers entered this fallback branch |
| Citation-ID validity | 1.00 | Includes software context labels/refusals; not a correctness measure |

Sources: [qa_summary.json](outputs/metrics/qa_summary.json) and [qa_predictions.json](outputs/metrics/qa_predictions.json). **All three exact matches are abstentions matching an `unanswerable` reference.** They are not three exact substantive paper answers. Some annotations disagree, so “matches one unanswerable reference” is more precise than claiming unanimous human agreement.

A real failure is [58b2f994c86a.json](outputs/agent_traces/58b2f994c86a.json): the question asks which human language is studied, but the response is “Affective Events.” This names the topic rather than a human language. The paper contains Japanese-language information; a valid context list does not repair the wrong answer.

### Agent ablation: 12 paired cases

| Measurement | Verification disabled | Verification enabled |
|---|---:|---:|
| Answer F1 | 0.1564 | 0.1564 |
| Proxy task success | 0.1667 | 0.1667 |
| Cited-source gold alignment | 0.1933 | 0.2148 |
| Mean retry count | 0 | 0 |

Source: [agent_ablation_summary.csv](outputs/metrics/agent_ablation_summary.csv). The agent did **not** improve answer F1 on this sample. Slightly different source alignment is not better answer correctness. There were no retries in these 12 cases, so this sample cannot show the benefit of the retry branch; its execution is demonstrated separately.

### Multi-paper comparison: three developer cases

Source: [comparison_results.json](outputs/metrics/comparison_results.json). Mean expected-concept coverage was **0**, paper-source coverage **1**, and citation-ID validity **1**. Sources were available, but useful generated synthesis was weak. The cases use training papers and a developer rubric, not independent human assessment. Never call source coverage a comparison-accuracy score, or rank unrelated papers' metric numbers as a common winner.

### The conclusion to say aloud

> Our pipeline and interface work, and hybrid retrieval performed best on the final retrieval sample. Answer generation remains weak. Source visibility and operational tests do not establish factual correctness. The bounded agent makes decisions inspectable, but our measured ablation does not demonstrate an answer-F1 gain. Future work should strengthen evidence selection, field checks and generation, then evaluate changes on appropriately separated data.

## 13. Stop F: map every core implementation file

| File | Read this first | Responsibility |
|---|---|---|
| [src/config.py](src/config.py) | Paths/constants and environment settings | Project-local data/models/outputs/cache locations and model names |
| [src/data_loader.py](src/data_loader.py) | `load_split`, `answer_text`, `dataset_audit` | Original QASPER adapter, answer categories and split checks |
| [src/preprocessing.py](src/preprocessing.py) | `normalize_text`, `tokenize`, `extract_pdf` | Scientific normalization, lexical tokens and actual PDF pages |
| [src/chunking.py](src/chunking.py) | `paragraphs`, `chunk_paper` | Section windows and source provenance |
| [src/embeddings.py](src/embeddings.py) | `get_encoder`, `encode` | Cached local MiniLM and normalized vectors |
| [src/retrieval.py](src/retrieval.py) | `ResearchIndex.__init__`, `search` | TF-IDF/BM25, FAISS storage/search, paper filters and cache fingerprints |
| [src/hybrid_retrieval.py](src/hybrid_retrieval.py) | `reciprocal_rank_fusion` | Rank-based BM25/dense fusion |
| [src/evidence_verifier.py](src/evidence_verifier.py) | `verify_evidence` | Heuristic relevance and metadata checks |
| [src/rag_pipeline.py](src/rag_pipeline.py) | `generate_answer`, then model/citation helpers | Local generation, E-labels, context attribution, refusal/fallback |
| [src/agent_workflow.py](src/agent_workflow.py) | `make_plan`, `ResearchAgent.run` | Task jobs, tools, decisions, retry budget, table and trace |
| [src/evaluation.py](src/evaluation.py) | `qa_metrics`, `gold_paragraphs`, `retrieval_metrics` | Answer/reference scoring and paragraph evidence metrics |
| [src/artifacts.py](src/artifacts.py) | `read_log` | Reads UTF-8/Windows UTF-16 saved logs correctly |
| [src/__init__.py](src/__init__.py) | Package marker | Makes `src` importable; no hidden NLP method |
| [app/streamlit_app.py](app/streamlit_app.py) | Library -> task form -> agent call -> result display | User interface, PDF uploads, settings, cached indexes, evidence links, response labels and stale-result clearing |

The notebook has a Markdown appendix mirroring these core modules, the app, preparation/evaluation drivers and tests. The named `.py` files remain the executable source of truth. Do not modify a displayed source listing and expect the imported implementation to change.

## 14. Stop F: map the remaining folders and tools

### Files you read or submit

| Location | Contents / purpose |
|---|---|
| `ResearchLens_Final.ipynb` | Academic walkthrough, outputs and source appendix |
| `README.md`, `START_HERE.md` | Overview, navigation and normal launch |
| `SUBMISSION_README.md` | Full submission/version instructions |
| `COMPACT_SUBMISSION_README.md` | Small ZIP contents, exclusions and setup |
| `requirements.txt` | Main dependency ranges |
| `requirements/lock.txt` | Recorded environment snapshot, not a portability guarantee |
| `requirements/dev.txt`, `requirements/ci.txt` | Optional developer/browser/export dependencies and minimal CI dependencies |
| `pytest.ini` | Test configuration/markers |
| `CONTRIBUTING.md` | Teammate workflow and result-preservation rules |
| `.streamlit/config.toml` | Theme/upload/server configuration |
| `.github/workflows/checks.yml` | Automated repository and model-free unit checks on GitHub |
| `.gitignore`, `.gitattributes`, `.editorconfig` | Excluded generated assets, line-ending/binary handling and editor conventions |
| `docs/project/` | Walkthrough and requirements/design reasoning |
| `docs/discussion/` | Immediate actions, presentation/viva and live-code practice |
| `docs/submission/` | Criteria crosswalk, readiness and actual team record |
| `docs/handoff/` | Checklist and prompt/message for continuing with teammates |
| `docs/references/` | Supplied handout/proposal PDFs and extracted text |
| `reports/` | HTML, results, audits, status, ZIP manifests and generated archives |
| `FINAL_SUBMISSION/` | Direct final artifacts, full/compact ZIPs and verification/checksum companions; generated, not committed to Git |
| `ali-trial-project/` | Original alternative supplied by Ali; excluded from this submission |

### Data, models and measured evidence

| Location | What to know |
|---|---|
| `data/raw/qasper/` | Official dataset archives/JSON/evaluator; omitted from compact ZIP, downloaded during setup |
| `data/processed/` | Rebuildable JSONL and FAISS indexes; not the original source dataset |
| `data/samples/` | Five real records and separate comparison cases |
| `data/README_data.md`, data license | Source, attribution and reproduction |
| `models/minilm/`, `models/qwen/` | Pretrained assets on a prepared computer/full ZIP; omitted from compact ZIP |
| `models/manifest.json` | Model repositories, pinned revisions, file sizes and hashes |
| `models/README_models.md`, model license | Architecture/assets and attribution |
| `outputs/metrics/dataset_audit.json` | Dataset integrity/counts and archive hashes |
| `outputs/metrics/experiment_manifest.json` | Final split/sample IDs, exclusions, settings and runtimes |
| `outputs/metrics/retrieval_*.csv` | Per-question and aggregate retrieval evidence |
| `outputs/metrics/qa_*.json` | Every scored answer and the aggregate QA results |
| `outputs/metrics/agent_ablation_*.csv` | Paired per-case/aggregate operational and answer metrics |
| `outputs/metrics/comparison_results.json` | Separate comparison responses, field evidence and developer rubric results |
| `outputs/metrics/validation_retrieval_*.csv` | The earlier small validation configuration check |
| `outputs/metrics/baseline_v1/` | Preserved original engineering run; different sample/policy |
| `outputs/metrics/web_checks.json`, `live_ui_check.json` | Browser navigation and real-answer/stale-result checks |
| `outputs/metrics/repository_check.json`, `video_check.json` | Source/link/notebook integrity and video decoding checks |
| `outputs/metrics/environment.json` | Original machine/environment evidence, not the recipient's machine |
| Other `outputs/metrics/*.json` | Saved development, handoff, comparison/review/checkpoint evidence; read their scope before quoting a claim |
| `outputs/agent_traces/*.json` | Individual actual executions; use IDs referenced by predictions/examples |
| `outputs/figures/` | Plots, interface screenshots and reviewed video frames |
| `outputs/logs/pytest.txt` | Authoritative saved complete test run: 29 passed |
| `demo/ResearchLens_Demo.webm` | Real-app condensed demonstration, not real-time inference footage |
| `demo/stills/`, capture/recording manifests | Source views and disclosure of the condensed recording |
| `demo/DEMO_SCRIPT.md`, `demo/record_demo.py` | Demo plan and recording/assembly implementation |
| `.envs/NLP/`, `cache/` | Machine-specific interpreter/caches/temp work; excluded from submission |

There is no hidden SQL server. QASPER is the dataset; JSON/JSONL carries records/metadata; FAISS is the vector index. Uploaded documents are handled in the current app session, with evidence possibly saved in traces. This is a local prototype, not a persistent multi-user database product.

### Tools: know what you are running

Run Python tools from the project root using the project interpreter. The source is in [scripts/](scripts/).

| Tool | Purpose / caution |
|---|---|
| `scripts/setup.ps1` | Create project Python 3.11 environment, install dependencies, prepare data/models; requires the real Conda path and initial internet |
| `scripts/environment.ps1` | Select interpreter/library paths, configure E:/project caches and thread limits |
| `launch.ps1`, `scripts/serve.py` | Start Streamlit; `-WarmModels` loads models before browser use |
| `scripts/prepare.py` | Download official data and pinned model revisions, prepare files and write audits |
| `scripts/download_models.py` | Model download/manifest entry point |
| `scripts/evaluate.py` | Run retrieval/QA/paired ablation; can overwrite result files, so preserve submitted results first |
| `scripts/evaluate_comparison.py` | Separate developer comparison cases |
| `scripts/build_notebook.py` | Build/execute notebook or refresh its exact source appendix; preserve submitted copies before changing it |
| `scripts/build_report.py` | Write measured report from saved experiment files |
| `scripts/check_repository.py` | Model-free docs/notebook/source/model-metadata integrity |
| `scripts/check_web.py` | Browser navigation, upload, desktop/mobile checks; app must be running |
| `scripts/check_live.py` | Actual browser answer, response label and stale-result check; app/models required |
| `scripts/check_generation.py` | Development generation check; not a replacement for evaluation |
| `scripts/check_video.py` | Decode video and inspect technical playback evidence |
| `scripts/verify_submission.py`, `scripts/write_status.py` | Local software audit and status; human obligations remain unchecked |
| `scripts/package_submission.py` | Full, code/data or compact ZIP, content/CRC/SHA checks |
| `scripts/finalize_submission.py` | Canonical full delivery with exact-file/model verification; requires a current full ZIP |
| `scripts/read_criteria.py` | Extract supplied course reference text |
| `scripts/__init__.py` | Package marker |
| `tests/test_core.py` | Model-free component, safety/edge-case and controlled workflow checks |
| `tests/test_integration.py` | Real local data, embeddings, FAISS, generation and worker-thread CPU checks |

The latest complete run had **29 tests passing**. GitHub CI runs the model-free portion plus integrity checks, not the full local model integration suite. Browser checks establish functionality; unit/integration tests do not establish answer accuracy.

## 15. Stop F: run safely and know what not to rerun

### Already prepared original project

In PowerShell at the project root:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\launch.ps1 -WarmModels
```

Wait for model readiness/local URL, then open <http://localhost:8501>. Keep the terminal open. Ctrl+C stops the server. Restart after code changes because the packaged app disables its file watcher. Keep free system-drive space and avoid simultaneous model sessions on this 16 GB laptop.

### Fresh compact ZIP on a teammate's computer

Extract all files, open `COMPACT_SUBMISSION_README.md`, use a writable folder with at least 8 GB free, and supply the real Conda path:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\setup.ps1 -Conda 'YOUR_CONDA_INSTALL\Scripts\conda.exe'
. .\scripts\environment.ps1
& $NlpPython -m pip check
.\launch.ps1 -WarmModels
```

Initial setup needs internet to download dependencies, full QASPER and pinned pretrained weights. Reading the saved notebook/HTML/video does not. Inference after preparation uses local models without an API key. Fresh installation has not been independently certified on a teammate's computer.

### Checks after setup

```powershell
. .\scripts\environment.ps1
& $NlpPython -m scripts.check_repository
& $NlpPython -m pytest tests/test_core.py -q
```

Full tests require actual local assets: `& $NlpPython -m pytest -q`. Run them separately from a model-loaded app to avoid memory contention. Do not rerun the full evaluation just to show the professor a table; the measured predictions already exist. Rerunning evaluation may overwrite them. Do not edit results or source appendix listings to invent an improvement.

## 16. Stop G: your professor demonstration route

Prepare the notebook, interface, results and code before screen sharing. The video is a disclosed backup. Do not replace a live demonstration with a claim that the backup is currently executing.

| Order | Show | Say |
|---|---|---|
| 1 | Notebook introduction | The one-minute problem/pipeline explanation from section 3 |
| 2 | Dataset audit and sample | Original QASPER, split counts, evidence labels, no fine-tuning/gold prompt leakage |
| 3 | Preprocessing/chunk output | Numbers/negation preserved; actual wordpieces and source IDs |
| 4 | Retrieval table and source code | Classical baselines, MiniLM/FAISS and RRF; explain validation-selected dense default |
| 5 | One prepared QA in the interface | Read the response type and inspect source text; identify any failure honestly |
| 6 | Agent execution expander | Plan, actual tool inputs, verifier and decision; use the saved real retry trace if no live retry occurs |
| 7 | One selected-section summary | Show the chosen scope, then inspect sources; do not call it a full-paper summary |
| 8 | Two-paper comparison | Show field evidence/missing fields; explain why unrelated metric numbers are not a common ranking |
| 9 | Notebook results and error analysis | Retrieval performance, weak QA/comparisons, neutral agent answer-F1 ablation |
| 10 | Relevant code when asked | Open the function that produced the behavior, explain inputs/outputs and one limitation |

Use examples you have personally rehearsed. “Which human language is studied?” is a documented failure example, not a prepared success. If asked for a successful example, verify the actual answer against the source before calling it correct. A high token-overlap score alone is insufficient.

### An opening script you can adapt

> Our project is ResearchLens, a local scientific-paper assistant. We use QASPER and readable PDFs. We compare TF-IDF, BM25, MiniLM dense retrieval and hybrid rank fusion, then use a local Qwen model for evidence-conditioned answers. We added a bounded agent for planning, tools, checks and retries. I will show the paper-to-chunk path, one request and its evidence, the execution trace, and the measured results. The small generator is a major limitation, so I will also show a real error.

## 17. Questions you must answer without reading

| Professor asks | Your answer should include |
|---|---|
| What did you implement? | The actual ingestion/chunking/ranking/RRF/provenance/agent/evaluation/UI pipeline; acknowledge pretrained models and coding assistance honestly |
| Did you train or fine-tune a model? | No; pretrained MiniLM/Qwen, no optimizer or QASPER weight updates |
| Why RAG? | Condition on selected paper evidence and expose source text; no measured no-retrieval LLM control is included |
| Why two models? | Encoder for retrieval embeddings; causal decoder for answer generation |
| Why 220/40 chunks? | MiniLM token budget, section boundaries and boundary overlap; not a proven optimal setting |
| What are your baselines? | TF-IDF/BM25, dense/hybrid retrieval comparison, and verification-disabled agent ablation |
| What is the database? | Official JSON dataset plus metadata/JSONL and local FAISS index; no SQL server |
| What did the agent decide? | Use a real trace to explain sufficiency, retry/continue/abstain, and per-job budget |
| Is the agent an LLM planner? | No; deterministic planner with evidence-dependent tool decisions |
| Did the agent improve results? | No answer-F1 gain on the paired 12-case sample; no retries occurred there |
| Are answers trustworthy because citations are valid? | No; identifier/provenance checks are different from claim support |
| Why low QA F1? | Possible retrieval misses, overly broad/wrong-field context, heuristic false positives, model limitations and refusal behavior; inspect cases rather than claiming one proven cause |
| Why not compare accuracy numbers between different papers? | Different tasks/datasets/metrics/protocols are not comparable as one leaderboard |
| Why is the ZIP small? | Notebook/code/results/video/samples/manifests included; bulk data and pretrained models downloaded during setup |
| How would you improve it? | Better field/evidence selection, stronger generator/claim checks and larger separated evaluation; measure each change before claiming a benefit |
| What did you personally do? | Only actual dated implementation/review/test work you performed; then explain a module outside that area |

### Small live-code exercises

- In `chunk_paper`, explain what increasing overlap changes. Predict more duplicated context; do not promise higher accuracy without evaluation.
- In RRF, explain the constant 60 and why scores are rank based.
- In `verify_evidence`, explain stricter thresholds: possible fewer false positives and more refusals; the actual tradeoff must be measured.
- In `ResearchAgent`, explain `max_retries=0` versus `1` and why the budget is per subtask.
- In the citation validator, demonstrate rejecting an unknown E-label using a controlled test.

Use a scratch branch/copy for practice. Preserve the submitted notebook, outputs and final ZIP.

## 18. Your final understanding and submission checklist

- [ ] I can explain the complete pipeline without reading this guide.
- [ ] I can trace one answer label to its exact source location.
- [ ] I can explain every core `src/` file and the app's agent call.
- [ ] I can explain lexical versus Transformer representations and normalized FAISS search.
- [ ] I know which settings were selected on validation and which results came from test.
- [ ] I know retrieval sample size 60/58, QA size 50, and paired ablation size 12.
- [ ] I can interpret F1/EM/MRR/paragraph recall without calling them interchangeable accuracy scores.
- [ ] I know all three exact matches were abstentions matching an unanswerable reference.
- [ ] I can show a real retry trace and explain why that is different from a benchmark improvement.
- [ ] I can explain generated-answer, context-provenance, excerpt-fallback and refusal behavior.
- [ ] I have run/reviewed the interface and watched the complete video.
- [ ] I have recorded my actual contribution and can explain another student's review area.
- [ ] All three members have rehearsed, confirmed registration and know the discussion appointment.
- [ ] I checked upload limits and whether downloaded runtime assets are acceptable for the compact submission.
- [ ] I checked the selected ZIP, uploaded it through the university channel, and kept a backup.

Suggested review areas already exist in the team record: Ziyad reviews data/chunking/classical retrieval; Ali reviews embeddings/RAG/evaluation; Abdelrahman reviews agent/interface/integration. These are study assignments, not proof of completed contributions. Every member must understand the full system.

The supplied deadline was **19 December 2026, 11:59 PM Cairo time**. Confirm current submission arrangements directly with the course. Software checks cannot certify registration, contributions, upload, attendance, factual correctness of every generated answer or a grade.

**Your next action:** begin stop A, explain the one-minute story aloud, then open notebook section 1 and `src/data_loader.py`. Work through the checkpoints in order instead of trying to memorize the whole folder at once.
