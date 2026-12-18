# ResearchLens — measured results and delivery report

Generated from saved experiment artifacts. Scores are 0–1, not percentages. This is a preliminary project evaluation, not an official QASPER leaderboard submission.

**Team:** Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).

On 58 text-evaluable questions, the highest Recall@10 was 0.7747 (hybrid); highest MRR@10 was 0.4861 (hybrid). The answer-body token F1 was 0.1334 and Exact Match was 0.0600 on 50 QA cases. Retrieval quality, answer quality and context provenance are separate outcomes.

## Actual runtime environment

```json
{
  "python": "3.11.18 | packaged by conda-forge | (main, Oct 26 2026, 11:29:07) [MSC v.1944 64 bit (AMD64)]",
  "executable": "E:\\Azzaz CAI\\AI TERM 7\\Natural Language Processing\\project-nlp\\.envs\\NLP\\python.exe",
  "platform": "Windows-10-10.0.26300-SP0",
  "cpu": "11th Gen Intel(R) Core(TM) i7-11370H @ 3.30GHz",
  "ram_gb": 15.79,
  "physical_cpu_cores": 4,
  "logical_cpu_cores": 8,
  "disk_free_gb": 148.46,
  "torch": "2.13.0+cpu",
  "cuda_available": false,
  "nvidia_hardware": [
    "NVIDIA GeForce RTX 3050 Laptop GPU, 4096 MiB, 565.90"
  ]
}
```

NVIDIA RTX 3050 Laptop GPU, 4 GB VRAM, was detected with nvidia-smi. The selected installed PyTorch build is CPU-only; no CUDA acceleration is claimed. All project files, data, weights, caches and the NLP environment live in the E: workspace. The Windows C: drive was full during setup; elevated commands allowed project work to continue without deleting unrelated files.

## Downloaded data

| split | papers | questions | answers |
| --- | --- | --- | --- |
| train | 888 | 2593 | 2675 |
| validation | 281 | 1005 | 1764 |
| test | 416 | 1451 | 3554 |

No paper IDs overlap across official splits. The audit records a training paper with missing full text. Original JSON, processed JSONL, five inspected real records, archive hashes and original evaluator/README files are saved.

## Local pretrained models

| model | revision | location |
| --- | --- | --- |
| sentence-transformers/all-MiniLM-L6-v2 | 1110a243fdf4706b3f48f1d95db1a4f5529b4d41 | E:\Azzaz CAI\AI TERM 7\Natural Language Processing\project-nlp\models\minilm |
| Qwen/Qwen2.5-0.5B-Instruct | 7ae557604adf67be50417f59c2c2f167def9a775 | E:\Azzaz CAI\AI TERM 7\Natural Language Processing\project-nlp\models\qwen |

No fine-tuning was performed. Model cards and file hashes are retained. MiniLM uses CPU embeddings and Qwen uses CPU greedy generation.

## Experiment protocol

Seed 43; official **test** split; **60** sampled questions; **58** with mapped textual evidence for retrieval; **50** QA predictions; **12** paired agent ablation cases. Chunking: 220 MiniLM wordpieces, overlap 40. Top-k: 5; MRR cutoff: 10. Evidence cosine threshold .25 OR lexical term overlap ≥ .5. Gold references never enter generation prompts.

Retrieval exclusions: 2 questions without mapped textual evidence. Details are in experiment_manifest.json, including unanswerable/table/figure cases. Evidence union across annotators and whole paragraph attribution are project-specific choices. Touching part of a paragraph counts as coverage; this can overestimate usable evidence in that paragraph.

## Retrieval and evidence results

| method | recall_at_5 | recall_at_10 | mrr_at_10 | evidence_precision | evidence_recall | evidence_f1 | n_questions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bm25 | 0.4511 | 0.6632 | 0.3381 | 0.0887 | 0.4511 | 0.1442 | 58 |
| dense | 0.5204 | 0.6966 | 0.4311 | 0.1181 | 0.5204 | 0.187 | 58 |
| hybrid | 0.6236 | 0.7747 | 0.4861 | 0.1243 | 0.6236 | 0.1997 | 58 |
| tfidf | 0.4379 | 0.6632 | 0.3286 | 0.093 | 0.4379 | 0.1491 | 58 |

Recall@k is gold paragraph coverage, not simply hit rate. MRR@10 uses the first chunk containing any gold paragraph. Evidence P/R/F1 uses the unique original paragraphs represented in top-5 chunks.

## Answer quality

```json
{
  "exact_match": 0.06,
  "precision": 0.1937995586113233,
  "recall": 0.1291522717049033,
  "f1": 0.133376272513,
  "fallback": 0.0,
  "abstained": 0.36,
  "citation_valid": 1.0,
  "n_questions": 50
}
```

QA metrics use citation-stripped normalized answer bodies, excluding the context-attribution metadata footer. One best-F1 reference supplies token P/R/F1; EM accepts any exact normalized reference. Abstention maps to “unanswerable.” Unknown model citation IDs still trigger exact-excerpt fallback. When the model omits labels, Python appends a clearly marked Retrieved context list; that proves context provenance, not entailment. The fallback and abstention fractions are disclosed above.

## Development iteration and test separation

The initial seed-42 test run is preserved under outputs/metrics/baseline_v1. Its frequent citation omission exposed a formatting failure. A synthetic example checked on train/validation did not solve it, so context attribution was made software-owned. Final seed-43 reporting excludes all 60 previously inspected test question IDs. The runs use different samples and cannot establish a paired causal performance improvement.

## Agent verification/retry ablation

| verification | answer_f1 | task_success | citation_identifier_valid | cited_source_gold_alignment | evidence_verification_success | completed_multistep | retry_count |
| --- | --- | --- | --- | --- | --- | --- | --- |
| False | 0.1564 | 0.1667 | 1.0 | 0.1933 | 1.0 | 1.0 | 0.0 |
| True | 0.1564 | 0.1667 | 1.0 | 0.2148 | 1.0 | 1.0 | 0.0 |

Task success is a declared proxy: token F1 ≥ .5, valid citation status, and no excerpt fallback. Cited-source gold alignment means the cited source touches human evidence, **not semantic entailment of its claim**. Empty/no-citation rows are excluded from that alignment mean. Completed-multistep and citation-ID validity cannot establish answer correctness. Evidence-verification success means the tool found acceptable context; the disabled baseline simply has nonempty retrieval.

## Separate multi-paper checks

```json
{
  "n_cases": 3,
  "mean_concept_coverage": 0.0,
  "generation_max_new_tokens": 420,
  "retrieval_method": "dense",
  "citation_identifier_valid_rate": 1.0,
  "mean_paper_source_coverage": 1.0,
  "limitations": "Developer-curated training-paper cases; keyword coverage and source presence are proxies, not human correctness judgments."
}
```

Three developer-curated cases use source-checked training-paper abstracts and stored expected concepts. Keyword coverage and per-paper source coverage are limited proxies. They are not independent human correctness scores or a general comparison benchmark. Inspect comparison_cases.json, comparison_results.json and the referenced full traces.

## Error analysis

### How quickly is this hybrid model trained?  

Reference(s): ['unanswerable', 'unanswerable']

Prediction: 65.82%

Token F1: 0.0000; fallback: False; abstained: False.

### What sizes were their datasets?

Reference(s): ['ast-20h: 20 hours, zh-ai-small: 20 hours, zh-ai-large: 150 hours, zh-ai-hanzi: 150 hours, hr-gp: 12 hours, sv-gp: 18 hours, pl-gp: 19 hours, pt-gp: 23 hours, fr-gp: 25 hours, zh-gp: 26 hours, cs-gp: 27 hours, multilin6: 124 hours', '150-hour AISHELL corpus of Chinese as well as seven GlobalPhone languages, each with about 20 hours of data', '20 hours of training data, dev and test sets comprise 4.5 hours of speech']

Prediction: unanswerable

Token F1: 0.0000; fallback: False; abstained: True.

### What state-of-the-art tagging model did they use?

Reference(s): ['the Span-Attribute Tagging (SAT) model', 'Span-Attribute Tagging (SAT) model']

Prediction: turn-based detection

Token F1: 0.0000; fallback: False; abstained: False.

## Tests

```text
............................                                             [100%]
28 passed in 79.57s (0:01:19)

```

## Findings and limits

Compare baselines using the measured table; hybrid retrieval is not assumed to win. The ablation must be interpreted from observed values, including neutral or negative effects. The small generator and heuristic verifier limit QA quality. Source-ID checks reject invented identifiers, but valid citations can still accompany unsupported claims. This is a primary limitation and a reason for manual source inspection.

Other limits: English NLP domain, small fixed sample, incomplete tables/equations/OCR, page-based uploaded-PDF sections, and summaries built from selected passages. Cross-task numeric results cannot be ranked as a common winner. The software does not validate scientific truth.

## Deliverables and remaining student actions

Source modules, Streamlit app, tests, local data/models, documented notebook, trace examples, experiment outputs, viva guide, live coding guide, demo script and packaging/audit scripts are included. Team names/IDs are supplied. Check SUBMISSION_AUDIT.json for observed notebook and video status. Actual student contributions, form registration, personal discussion rehearsal, video review/narration, and final university upload remain the students’ responsibility.
