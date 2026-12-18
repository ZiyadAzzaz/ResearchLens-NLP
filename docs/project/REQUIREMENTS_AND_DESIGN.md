# ResearchLens: requirements and design review

Source of truth: the supplied **NLP – Final Project** course handout (two pages). The 19-page proposal and pasted execution plan guide implementation but do not replace the handout.

## What the handout actually requires

| Course requirement | Implementation evidence |
|---|---|
| Exactly three students; active contributions and full understanding | `docs/submission/TEAM_AND_SUBMISSION.md`, viva and live coding guides; actual student contributions must be recorded by the team |
| An advanced, useful NLP application | Local transformer embeddings, instruction-tuned Qwen, custom research-paper RAG |
| Appropriate preprocessing and representation | `src/preprocessing.py`, `src/chunking.py`, TF-IDF, BM25, MiniLM |
| Appropriate measured evaluation | Seeded official test questions, per-question predictions, retrieval/QA/evidence metrics and agent ablation |
| Meaningful technical work beyond API calls | Local ingestion, ranking, RRF, paragraph provenance, verification, bounded orchestration and evaluation |
| Agent bonus | Task plan, actual retrieval tools, evidence-dependent retry, synthesis and citation-validation states, saved traces |
| Documented notebook with execution outputs | `ResearchLens_Final.ipynb` |
| Files/weights needed to run | Source, requirements, local data, model snapshots and launch scripts |
| Demonstration video | `demo/ResearchLens_Demo.webm` after verified capture; `demo/DEMO_SCRIPT.md` explains condensed real-app views, review and narration |

Deadline in the handout: **19 December 2026, 11:59 PM**, Africa/Cairo. The handout lists the idea-form deadline as 5 December; this implementation cannot verify whether the team submitted it.

## Decisions improving the proposed plan

1. **Project location:** use the existing E: workspace so both source PDFs, all assets and the implementation stay together. The user subsequently authorized creating a new `NLP` environment. It lives in `.envs/NLP` on E:.
2. **Chunking:** use 220 MiniLM wordpiece tokens with 40 overlap. The embedding model truncates at 256 tokens, so the suggested 350–500-token windows would lose text. A window never crosses a section. Long paragraphs retain their original paragraph IDs across windows.
3. **Data:** use the official QASPER v0.3 JSON archives linked in AllenAI's Hugging Face loader. Current Datasets releases no longer run that remote script. No schema conversion through a guessed column layout is needed.
4. **Agent:** an explicit Python state machine is easier for three students to explain than adding a graph framework. Planning is deterministic; decisions to retry or abstain depend on actual tool outputs. This is a bounded workflow agent, not an autonomous general-purpose research agent.
5. **Generation:** Qwen2.5-0.5B-Instruct, greedy generation, locally stored weights. No fine-tuning is claimed. CPU execution is supported. A GPU existing on the machine does not imply that the installed PyTorch build has CUDA.
6. **Evidence:** citation membership, heuristic relevance, gold-evidence alignment, and semantic entailment are different concepts. The project implements the first three; it does not claim an automatic proof of semantic entailment.
7. **Evaluation:** retrieval coverage is measured in original paragraphs, not arbitrary chunk IDs. Unmapped and figure-dependent evidence is counted and disclosed. Multi-paper cases are evaluated separately from QASPER single-paper QA.
8. **No fabricated deliverables:** a demo script is not a recorded video; suggested roles are not proof of student contributions; small-sample scores are not official leaderboard results.
9. **Default retriever:** dense search was selected from the fixed-seed 12-question validation smoke run (10 mapped-text questions), where it had higher Recall@5 than hybrid. All four baselines remain available and are evaluated on the same test sample. Test results are not used to tune the final configuration.

## Data flow

`QASPER JSON / PDF → normalization → section windows → TF-IDF/BM25 + MiniLM/FAISS → RRF → task planner → per-paper retrieval → heuristic verifier → at most one retry per missing subtask → Qwen → source-ID validator → Streamlit + JSON trace`

## Reproducibility and scope

There is no train/test model fitting. TF-IDF and BM25 are fitted only on the selected paper's text, which is available at inference time. Gold answers and evidence never enter generation prompts. Development demonstrations use training papers. A fixed-seed validation smoke experiment precedes final test reporting; test results are not used for hyperparameter tuning.

The course lists CNN, RNN, LSTM, Transformer, LLM, fine-tuning and RAG as examples. It requires **one or more**, so implementing all model families would add scope without meeting an additional requirement.

## Primary sources

- QASPER: https://huggingface.co/datasets/allenai/qasper
- Original archive links and schema: https://huggingface.co/datasets/allenai/qasper/blob/main/qasper.py
- Dasigi et al. (2021): https://aclanthology.org/2021.naacl-main.365/
- MiniLM model card: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Qwen model card: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- PyTorch distributions: https://pytorch.org/get-started/previous-versions/
