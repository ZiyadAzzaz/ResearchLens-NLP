# Viva preparation — every student should explain every component

Read a real example while studying. Open the first training paper, follow its chunk IDs, and explain the retrieved answer to another student without reading this file aloud.

## 1. Natural Language Processing
**Definition:** computing methods that represent and work with human language. **Why:** scientific papers are unstructured language, so we need representations that computers can search. **Code:** the complete `src/` pipeline. **Example:** locating the dataset used in a paper. **Professor:** “Why is this an NLP project?” **Answer:** we normalize/tokenize scientific text, build sparse and transformer representations, retrieve evidence, and generate and evaluate natural-language answers.

## 2. Text preprocessing
**Definition:** preparing raw language while preserving its meaning. **Why:** PDF whitespace and Unicode inconsistencies impair matching. **Code:** `normalize_text` in `src/preprocessing.py`. **Example:** multiple line breaks become spaces, while “not”, 95.3%, and α remain. **Professor:** “Why not remove punctuation and stopwords everywhere?” **Answer:** scientific symbols and negation matter; transformer input retains them. Lexical tokenization is a separate representation path.

## 3. Tokenization
**Definition:** splitting text into units used by a model. **Why:** both lexical ranking and transformers operate on tokens. **Code:** `tokenize` in `src/preprocessing.py`; MiniLM tokenizer in `src/chunking.py`. **Example:** a technical word may split into several wordpieces. **Professor:** “Are words and tokens identical?” **Answer:** no; lexical regex tokens and transformer subwords differ, so chunk length is measured by the actual embedding tokenizer.

## 4. Section-aware chunking
**Definition:** overlapping text windows confined to one section. **Why:** retrieval needs focused passages that fit the encoder. **Code:** `chunk_paper` in `src/chunking.py`. **Example:** an Experiments paragraph split across two windows retains its original paragraph ID. **Professor:** “Why 220 rather than 500?” **Answer:** MiniLM's configured input limit is 256 wordpieces. We leave room for special tokens and avoid silent truncation. Chunk size is an engineering choice, not a universal optimum.

## 5. TF-IDF
**Definition:** sparse term weights combining within-document frequency and inverse document frequency. **Why:** a transparent classical baseline. **Code:** `ResearchIndex.vectorizer` and `tfidf` in `src/retrieval.py`. **Example:** a rare dataset name can be more informative than “model”. **Professor:** “What does it miss?” **Answer:** paraphrases without shared words and much of contextual meaning.

## 6. BM25
**Definition:** lexical ranking with term-frequency saturation and document-length normalization. **Why:** strong exact-term retrieval for scientific names. **Code:** `BM25Okapi` and `search` in `src/retrieval.py`. **Example:** “BERT” can retrieve a model description. **Professor:** “How is it different from TF-IDF?” **Answer:** BM25 uses a probabilistic ranking formulation with saturation and length normalization rather than simple vector cosine scoring.

## 7. Transformer embeddings
**Definition:** dense vectors computed by a pretrained contextual transformer. **Why:** passages and queries can match by meaning. **Code:** `get_encoder` and `encode` in `src/embeddings.py`. **Example:** “Which corpus?” may match “We evaluate on the dataset…”. **Professor:** “Did you train MiniLM?” **Answer:** no; we use pretrained all-MiniLM-L6-v2 with 384-dimensional normalized sentence embeddings. Our implemented work is the surrounding pipeline and experiments.

## 8. Semantic search
**Definition:** retrieval based on vector similarity instead of only shared terms. **Why:** users phrase questions differently from authors. **Code:** dense search in `ResearchIndex.search`. **Example:** “performance measure” and “evaluation metric” can be similar. **Professor:** “Does similarity imply evidence sufficiency?” **Answer:** no; a related passage can still fail to answer the question.

## 9. FAISS
**Definition:** a library for dense-vector similarity search. **Why:** it indexes chunk vectors and returns nearest neighbors. **Code:** `faiss.IndexFlatIP` in `src/retrieval.py`. **Example:** normalized query and chunk vectors are ranked by inner product. **Professor:** “Is this approximate search?” **Answer:** our Flat index performs exact search. For normalized vectors, inner product equals cosine similarity.

## 10. Hybrid retrieval and RRF
**Definition:** combining lexical and semantic rankings. **Why:** exact scientific names and paraphrases have complementary strengths. **Code:** `src/hybrid_retrieval.py`. **Example:** a chunk high in both rankings receives two reciprocal-rank contributions. **Professor:** “Why not add BM25 and cosine scores?” **Answer:** their numeric scales are different. RRF uses ranks: sum of `1/(60+rank)`.

## 11. Large language model
**Definition:** a neural model that predicts language tokens from context. **Why:** convert evidence into readable answers and summaries. **Code:** `load_generator` in `src/rag_pipeline.py`. **Example:** Qwen completes the answer after a chat-formatted prompt. **Professor:** “What does instruction-tuned mean?” **Answer:** the pretrained model was additionally adapted by its creators to follow instructions; we did not perform that training.

## 12. RAG
**Definition:** Retrieval-Augmented Generation supplies relevant external text to a generator. **Why:** the answer should depend on the selected paper. **Code:** retrieval → verifier → `generate_answer`. **Example:** retrieve an experiment paragraph, then answer the dataset question. **Professor:** “Where does retrieval happen?” **Answer:** `ResearchIndex.search` runs before the generator prompt is built. Gold answers are never placed in the prompt.

## 13. Evidence-grounded generation
**Definition:** answering from the permitted retrieved passages. **Why:** reduce unsupported answers and expose provenance. **Code:** `LocalGenerator.generate` prompt in `src/rag_pipeline.py`. **Example:** every factual sentence should cite `[E1]`. **Professor:** “Can it still hallucinate?” **Answer:** yes. Prompting and heuristics reduce risk but do not guarantee entailment. We show the source text and disclose the limitation.

## 14. Citation validation
**Definition:** checking whether cited source identifiers belong to retrieved evidence. **Why:** invented references should be rejected. **Code:** `validate_citations`. **Example:** `[E99]` is invalid when only E1–E5 exist. **Professor:** “Does a valid identifier prove the claim?” **Answer:** no. It proves source membership, while claim support requires comparing the claim with the source. We report these separately.

When Qwen omits labels, Python adds an explicitly named **Retrieved context** list. This is context provenance, not model-selected claim support. The result records `citation_mode='context_provenance'` and `claim_support_verified=False`. We do not silently present these references as an entailment judgment. Unknown model-generated IDs still trigger excerpt fallback.

## 15. Abstention
**Definition:** explicitly refusing to answer from inadequate evidence. **Why:** unsupported confidence is worse than an honest gap. **Code:** `verify_evidence`, `ABSTENTION`, and agent decisions. **Example:** a linguistics paper may not report a telescope mirror diameter. **Professor:** “How do you know it is unanswerable?” **Answer:** our system uses heuristic retrieval relevance and model abstention; these can err. QASPER's human labels allow us to measure some errors.

## 16. Agentic AI
**Definition:** a system that plans tasks, uses tools and chooses subsequent actions from observed state. **Why:** comparisons and missing evidence require multiple steps. **Code:** `src/agent_workflow.py`. **Example:** verify missing evidence, retry once, then synthesize or abstain. **Professor:** “What makes this more than a fixed chatbot call?” **Answer:** a structured per-paper plan triggers real tools and evidence-dependent routing before generation, and the decisions are saved.

## 17. AI agent
**Definition:** a goal-directed controller of tools and state. **Why:** coordinate the research task. **Code:** `ResearchAgent`. **Example:** two papers and five fields create ten subtasks. **Professor:** “Do you have several independent agents?” **Answer:** no. One bounded orchestrator uses multiple tools. The handout allows planning, tool use and multi-step execution; multiple independent agents are optional.

## 18. Task planning
**Definition:** decomposing a request into explicit subtasks. **Why:** evidence should be retrieved separately for each paper and comparison field. **Code:** `make_plan` and `COMPARISON_FIELDS`. **Example:** retrieve dataset evidence for paper A separately from paper B. **Professor:** “Is the planner an LLM?” **Answer:** no, it is an explainable deterministic task router. Later retry decisions depend on actual tool outputs.

## 19. Tool utilization
**Definition:** invoking functions that obtain or check information. **Why:** the generator alone cannot inspect the selected paper index. **Code:** `research_retrieval`, `evidence_verification`, `answer_generation`, and `citation_validator` trace entries. **Example:** retrieval returns chunk IDs and scores. **Professor:** “Are these real calls or just text labels?” **Answer:** real functions execute and their inputs and outputs are recorded in the JSON trace.

## 20. Multi-step execution and retry bounds
**Definition:** carrying state through planning, retrieval, checking and answering. **Why:** resolve missing evidence while ensuring termination. **Code:** `ResearchAgent.run`. **Example:** a missing dataset subtask retries with an expanded query and a larger retrieval pool. **Professor:** “Why can a comparison show more than one retry?” **Answer:** each subtask can retry once. Several missing fields across several papers can each trigger that single permitted retry. No subtask loops indefinitely.

## 21. Evidence verifier
**Definition:** a heuristic check of relevance and source metadata. **Why:** weak context should not automatically reach generation. **Code:** `src/evidence_verifier.py`. **Example:** accept a chunk when cosine similarity exceeds .25 OR content-term overlap is at least .5. **Professor:** “Is that a learned entailment model?” **Answer:** no. It is a simple, inspectable heuristic with false positives and false negatives; the agent ablation measures its effect.

## 22. Retrieval evaluation
**Definition:** measuring whether annotated evidence is ranked early. **Why:** generation cannot use evidence that was not retrieved. **Code:** `retrieval_metrics` in `src/evaluation.py`. **Example:** first relevant chunk at rank 2 gives MRR .5. **Professor:** “What exactly is Recall@5 here?” **Answer:** the fraction of mapped gold paragraph IDs covered by the first five chunks, not the fraction of arbitrary chunk IDs. We report mapping exclusions.

## 23. Answer evaluation
**Definition:** comparing predictions with human references. **Why:** source presence alone does not establish an accurate answer. **Code:** `token_metrics` and `qa_metrics`. **Example:** two shared tokens out of three prediction/reference tokens gives F1 2/3. **Professor:** “Why can a correct paraphrase score poorly?” **Answer:** token overlap misses semantic equivalence. EM is stricter, requiring an exact normalized match. These metrics need error analysis.

## 24. Evidence evaluation
**Definition:** precision, recall and F1 of selected original paragraphs against annotations. **Why:** distinguish finding all evidence from retrieving much irrelevant context. **Code:** `gold_paragraphs`, `set_metrics`, `retrieval_metrics`. **Example:** selecting two paragraphs when only one is gold gives precision .5. **Professor:** “How do you handle multiple annotators?” **Answer:** our project retrieval metrics use the union of their evidence. This is documented and differs from official best-reference evidence scoring.

## 25. Agent ablation
**Definition:** removing a component while keeping the cases fixed. **Why:** determine whether verification/retry changes outcomes. **Code:** `scripts/evaluate.py`, `verify=False`. **Example:** compare answer F1 and an explicit task-success proxy on the same questions. **Professor:** “Must the full agent improve?” **Answer:** no. Report measured results honestly. A harmful or neutral heuristic is still an informative finding that should guide future work.

## 26. QASPER limitations and leakage
**Definition:** QASPER is an English NLP single-paper QA dataset, not a general comparison benchmark. **Why:** limits our claims and experimental design. **Code:** `dataset_audit`, paper-scoped search, and `scripts/evaluate_comparison.py`. **Example:** table-only evidence may not map to text paragraphs. **Professor:** “Does indexing test-paper text leak answers?” **Answer:** the paper is the inference input. We do not train on test questions or feed reference answers to generation; official paper splits are preserved.

## 27. Reproducibility and honest reporting
**Definition:** recording enough configuration, data provenance and outputs to repeat an experiment. **Why:** results should be auditable. **Code:** manifests, SHA-256 hashes, per-question CSV/JSON, model revisions and requirements lock. **Example:** final seed 43 plus the excluded-ID manifest reproduces the final sample. Seed-42 results are preserved as an earlier engineering run. **Professor:** “Are these official QASPER scores?” **Answer:** the main tables are explicitly project metrics on a disclosed sample, not leaderboard results. Read the actual sample size and caveats in the report.

## 28. Why pretrained models without fine-tuning?
**Definition:** use weights learned by the model creators without gradient updates here. **Why:** the course accepts RAG/Transformers, and this project focuses on retrieval, grounding and orchestration. **Code:** MiniLM uses pretrained loading; Qwen uses its published configuration and verified safetensors assigned to that architecture. There is no optimizer/training loop. **Example:** changing chunk size changes retrieval, not Qwen's weights. **Professor:** “What is your own technical contribution?” **Answer:** ingestion, conservative preprocessing, paragraph-preserving chunks, ranking/fusion, evidence checks, agent routing, citations, experiments, tests and interface integration.
