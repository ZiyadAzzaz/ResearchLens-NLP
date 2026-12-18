"""Create a student-readable notebook, then execute it with the NLP interpreter."""
from src.config import ROOT
import json
import sys
import hashlib


def source_appendix():
    """Mirror exact implementation files for self-contained academic reading."""
    import nbformat as nbf
    cells = [nbf.v4.new_markdown_cell('''## 10. Complete implementation source appendix

The executed walkthrough above imports these modules. This appendix mirrors their actual source so the professor can read the implementation in this notebook. **The executable source of truth remains the named `.py` file**, and the submission must include those files. Markdown source listings do not run a second copy of the pipeline.

The appendix includes every core NLP module, the web app, experiment drivers and tests. Setup, packaging and handoff files are included separately in the ZIP.''')]
    paths = sorted((ROOT/'src').glob('*.py')) + [ROOT/'app/streamlit_app.py',ROOT/'scripts/prepare.py',
             ROOT/'scripts/evaluate.py',ROOT/'scripts/evaluate_comparison.py'] + sorted((ROOT/'tests').glob('*.py'))
    for path in paths:
        cell = nbf.v4.new_markdown_cell(f"### `{path.relative_to(ROOT).as_posix()}`\n\n````python\n{path.read_text(encoding='utf-8')}\n````")
        cell.metadata['researchlens_source_path'] = path.relative_to(ROOT).as_posix()
        cell.metadata['researchlens_source_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
        cells.append(cell)
    for cell in cells:
        cell.metadata['researchlens_source_appendix'] = True
    return cells


def build():
    import nbformat as nbf
    cells = []
    def md(text): cells.append(nbf.v4.new_markdown_cell(text))
    def code(text): cells.append(nbf.v4.new_code_cell(text))
    md('''# ResearchLens
## Evidence-grounded research-paper QA and bounded agentic comparison

**Course:** Natural Language Processing, AAST College of Artificial Intelligence. **Lecturer:** Dr. Hany Hanafy. **TA:** Eng. Belal Sameh.

**Team:** Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).

This notebook is the technical submission: it demonstrates preprocessing, classical and transformer representations, retrieval, local RAG, tools, decisions and measured evaluation. The students must record their actual contributions in `docs/submission/TEAM_AND_SUBMISSION.md`.

**Problem:** scientific answers need traceable sources. **Objectives:** find supporting paragraphs, answer from local evidence, compare selected papers, and abstain when evidence is missing. We use pretrained models; we do not claim to have trained or fine-tuned them.

The course requires one or more advanced techniques. We implement Transformers, a local LLM and RAG, with our own pipeline and evaluation. See `docs/project/REQUIREMENTS_AND_DESIGN.md` for the criteria crosswalk.''')
    code('''from pathlib import Path
import os, sys, json
ROOT = Path.cwd()
if not (ROOT / 'src').exists():
    ROOT = ROOT.parent
sys.path.insert(0, str(ROOT))
from src.config import DATA, MODELS, OUTPUTS
import pandas as pd
from IPython.display import display, Markdown, Image
print('Project:', ROOT)
print('Python:', sys.executable)
assert Path(sys.executable).resolve() == (ROOT/'.envs/NLP/python.exe').resolve(), 'Select the project NLP interpreter.'
display(json.loads((OUTPUTS/'metrics/environment.json').read_text()))''')
    md('''## 1. Dataset and integrity
QASPER (Dasigi et al., 2021) contains NLP paper text, questions, several answer categories, and paragraph-level evidence. We load original v0.3 JSON archives linked by AllenAI's official loader. The downloaded bytes have SHA-256 provenance. CC BY 4.0 attribution is retained.

References: [dataset](https://huggingface.co/datasets/allenai/qasper), [paper](https://aclanthology.org/2021.naacl-main.365/).

The official paper split is preserved. Gold answers and evidence are used only for evaluation, never as RAG input. The final sample uses seed 43 and excludes the earlier seed-42 sample, as explained below. Single-paper retrieval is scoped to the associated paper.''')
    code('''from src.data_loader import load_split, references, dataset_audit
splits = {name:load_split(name) for name in ['train','validation','test']}
audit = dataset_audit(splits)
display(pd.DataFrame(audit['splits']).T)
print('Cross-split paper overlaps:', audit['paper_overlap'])
paper = splits['train'][0]
display(pd.DataFrame([{'id':p['id'], 'title':p['title'], 'sections':len(p['full_text']), 'questions':len(p['qas'])} for p in splits['train'][:5]]))
qa = paper['qas'][0]
print('Actual question:', qa['question'])
print('Reference answers:', references(qa))
display(qa['answers'][0]['answer'])
unanswerable = next((q for p in splits['train'] for q in p['qas'] if all(a['answer']['unanswerable'] for a in q['answers'])), None)
print('Unanswerable example:', unanswerable['question'] if unanswerable else 'No unanimous example found')''')
    md('''## 2. Preprocessing and section-aware chunking
NFC Unicode and whitespace normalization preserve numbers, terminology, negation and scientific symbols. Lexical tokenization lowercases BM25/TF-IDF input; transformer input retains the original text.

The MiniLM model has a 256-token input limit. We use **220 wordpiece tokens + 40 overlap**, instead of the proposal's longer initial suggestion. Every window preserves section, paragraph IDs and title. QASPER has no reliable PDF page numbers; uploaded PDF pages are numbered from the actual file. Figure captions are retained, but chart contents and missing equations are not reconstructed.''')
    code('''from src.preprocessing import normalize_text, tokenize, extract_pdf
from src.embeddings import get_encoder
from src.chunking import chunk_paper
raw = '  BERT does NOT remove negation.\\nF1 = 95.3% and α are preserved. '
print('Before:', repr(raw))
print('After:', normalize_text(raw))
print('Lexical tokens:', tokenize(raw))
encoder = get_encoder()
chunks = chunk_paper(paper, encoder.tokenizer)
print('Chunks:', len(chunks), '| Maximum wordpieces:', max(c['token_count'] for c in chunks))
display({k:v for k,v in chunks[0].items() if k != 'paragraph_texts'})
pdf = extract_pdf((ROOT/'docs/references/NLP - Final Project.pdf').read_bytes(), 'NLP - Final Project.pdf')
print('PDF extraction:', len(pdf['full_text']), 'text pages; first actual page:', pdf['full_text'][0]['page_number'])''')
    md('''## 3. Classical and transformer representations
**TF-IDF** weights a term by its frequency and rarity across chunks. It is sparse and explainable but weak on paraphrases. **BM25** adds document-length normalization and saturating term frequency. **MiniLM** uses a six-layer transformer to encode context into a 384-dimensional dense vector. These pretrained sentence embeddings are normalized.

**FAISS IndexFlatIP** computes exact inner-product nearest neighbors. For unit vectors this is cosine similarity. **RRF** sums `1 / (60 + rank)` from BM25 and dense rankings, so incompatible raw score scales do not need to be mixed. No retrieval framework hides these functions.''')
    md('''The default answer retriever is **dense**, selected before final test reporting: it had the best Recall@5 in the fixed-seed 12-question validation smoke experiment (10 text-evaluable questions). This is a small validation check, not proof of universal superiority. Hybrid remains an implemented baseline and an interface option.''')
    code('''from src.retrieval import ResearchIndex
from src.hybrid_retrieval import reciprocal_rank_fusion
import inspect
index = ResearchIndex(chunks)
print('TF-IDF shape:', index.tfidf.shape)
print('Dense shape:', index.embeddings.shape)
print('FAISS vectors:', index.dense_index.ntotal)
print(inspect.getsource(reciprocal_rank_fusion))
for method in ['tfidf','bm25','dense','hybrid']:
    hits = index.search(qa['question'], method=method, top_k=3, paper_id=paper['id'])
    display(pd.DataFrame([{'method':method,'chunk':h['chunk_id'],'section':h['section'],'score':h['score'],'excerpt':h['text'][:180]} for h in hits]))''')
    md('''## 4. Local RAG architecture and generation
**Qwen2.5-0.5B-Instruct** is a pretrained, instruction-tuned causal transformer. Its own chat template formats the system instructions, question and retrieved passages. Greedy generation is deterministic for the selected CPU configuration. We limit context and output size.

The model is instructed to use evidence only and cite `[E1]` identifiers. Sources map those IDs to paper title, section and chunk. Identifier validation rejects invented source IDs, which trigger exact evidence excerpts. When the model omits labels, Python appends an explicit **Retrieved context** list. These IDs identify supplied context and do **not** assert sentence-level claim support. Small models can still hallucinate or over-abstain.''')
    code('''from src.rag_pipeline import generate_answer, load_generator
tokenizer, model = load_generator()
print('Generator architecture:', model.config.model_type)
print('Layers:', model.config.num_hidden_layers, '| Hidden size:', model.config.hidden_size)
print('Parameters:', sum(p.numel() for p in model.parameters()))
print('Device:', model.device)
hits = index.search(qa['question'], top_k=4, paper_id=paper['id'])
rag = generate_answer(qa['question'], hits)
display(Markdown(rag['answer']))
display(rag['citation_validation'])
display(pd.DataFrame([{'citation':key,'title':c['paper_title'],'section':c['section'],'chunk':c['chunk_id']} for key,c in rag['sources'].items()]))''')
    md('''## 5. Agentic workflow and observable decisions
The agent routes QA, section summaries and multi-paper comparisons into a structured plan. It calls actual retrieval and verification tools. Each missing subtask may trigger **one** expanded retrieval; otherwise it continues or abstains. A comparison can have several subtasks, so the total retry count can exceed one while every subtask remains bounded.

The planner is rule-based, not an LLM pretending to reason. Evidence-dependent routing supplies the autonomous decisions in this constrained task. The verifier uses cosine similarity or lexical overlap plus source metadata; it is explicitly heuristic. The final trace records plan, tool inputs/outputs, evidence decisions, retries, raw/final answer and citation checks.''')
    code('''from src.agent_workflow import ResearchAgent
agent = ResearchAgent(index)
result = agent.run(qa['question'], [paper['id']])
display(Markdown(result['answer']))
display(result['plan'])
display(pd.DataFrame([{'state':s['state'],'tool':s['tool']} for s in result['trace']]))
print('Saved real trace:', result['trace_file'])
# Controlled empty-retrieval test proves the retry/abstention branch.
class EmptyIndex:
    def search(self, *args, **kwargs): return []
missing = ResearchAgent(EmptyIndex()).run('What is the telescope mirror diameter?', [paper['id']])
print('Controlled empty-tool test:', missing['answer'])
print('Retries:', missing['retry_count'], '| Final state:', missing['trace'][-1]['state'])''')
    md('''## 6. Multi-paper comparison
QASPER is a single-paper benchmark. We therefore evaluate comparisons separately using a small transparent, source-checked set. Each paper gets its own methodology, dataset, model, metrics and reported-results retrieval. Missing evidence is disclosed. Different datasets, tasks and metrics do not justify a “winner.”''')
    code('''comparison_file = OUTPUTS/'metrics/comparison_results.json'
comparison = json.loads(comparison_file.read_text())
display(comparison['summary'])
for case in comparison['cases']:
    print(case['question'])
    display(Markdown(case['answer']))
    display(pd.DataFrame(case.get('comparison_evidence', [])))''')
    md('''## 7. Quantitative evaluation
The seeded test sample and exact question IDs are saved. **Recall@K** is the fraction of mapped gold paragraphs touched by the first K chunks. **MRR@10** is reciprocal rank of the first relevant chunk, zero if absent in top 10. Evidence precision/recall/F1 compare the unique paragraphs in the top 5 with the union of annotator evidence. Figure-only/unmapped cases are reported separately.

Answer **Exact Match** and token precision/recall/F1 use normalized, citation-stripped answer bodies, excluding the context-metadata footer and selecting a human reference with best F1. Unanswerable output is mapped to the benchmark's unanswerable token. These are project metrics, not official QASPER leaderboard scores.

The initial seed-42 test run exposed frequent citation-label omission and is preserved under `outputs/metrics/baseline_v1`. A synthetic format example was checked on train/validation data but did not resolve the omission. Context attribution was therefore moved into Python. The final seed-43 test sample excludes **all 60** previously inspected IDs. Results across those different samples must not be treated as a paired estimate of improvement.

The agent ablation runs the same questions with verification/retry enabled and disabled. Task success means answer F1 ≥ 0.5, valid citation status and no excerpt fallback; this is an operational proxy, not a human judgment. Gold alignment of cited sources is reported separately from source-ID validity. Completion of steps alone does not prove correctness.''')
    code('''manifest = json.loads((OUTPUTS/'metrics/experiment_manifest.json').read_text())
display(manifest)
retrieval = pd.read_csv(OUTPUTS/'metrics/retrieval_summary.csv')
display(retrieval)
display(Image(filename=str(OUTPUTS/'figures/retrieval_comparison.png')))
display(json.loads((OUTPUTS/'metrics/qa_summary.json').read_text()))
display(pd.read_csv(OUTPUTS/'metrics/agent_ablation_summary.csv'))''')
    md('''## 8. Error analysis, tests and discussion
Inspect both successes and failures. A valid source ID is not a correctness score. Overlapping chunks can improve coverage while reducing evidence precision; a small generator may copy long passages or invent details. The following examples are selected by measured QA F1, not hand-picked to imply overall success.''')
    code('''predictions = pd.DataFrame(json.loads((OUTPUTS/'metrics/qa_predictions.json').read_text()))
display(predictions.sort_values('f1').head(3)[['question','references','prediction','f1','fallback','abstained']])
display(predictions.sort_values('f1', ascending=False).head(2)[['question','prediction','f1']])
from src.artifacts import read_log
print(read_log(OUTPUTS/'logs/pytest.txt')[-5000:])''')
    md('''## 9. Conclusions and limitations
The project implements the complete path from structured or extracted scientific text to retrieval, local generation, explicit citations and traceable tool decisions. Judge retrieval, answer quality, evidence alignment and agent correctness separately using the measured tables above.

Limitations: English NLP papers; preliminary test sampling; heuristic evidence sufficiency; a small CPU model; incomplete table/equation understanding; PDF extraction order; lexical metrics reward overlap rather than full semantic correctness; citations cannot establish scientific truth. Multi-paper tests are small developer-curated cases, not a new benchmark.

No fine-tuning or performance improvement is claimed without experiment evidence. The team must record its actual contributions and review the demonstration video. Every member should use `docs/discussion/VIVA_PREPARATION.md` and `docs/discussion/LIVE_CODING_PRACTICE.md` before discussion.

**Re-run:** from the project root, load `scripts/environment.ps1`, then run `python -m scripts.build_notebook --execute`. Data/models must be prepared first. All paths and caches remain in this E: project.''')
    kernel_dir = ROOT/'cache/jupyter/data/kernels/researchlens'
    kernel_dir.mkdir(parents=True,exist_ok=True)
    (kernel_dir/'kernel.json').write_text(json.dumps({'argv':[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],
                                                    'display_name':'ResearchLens · NLP','language':'python'}),encoding='utf-8')
    nb = nbf.v4.new_notebook(cells=cells+source_appendix(), metadata={'kernelspec':{'display_name':'ResearchLens · NLP','language':'python','name':'researchlens'}, 'language_info':{'name':'python','version':'3.11'}})
    path = ROOT/'ResearchLens_Final.ipynb'
    nbf.write(nb, path)
    return path


if __name__ == '__main__':
    import sys
    if '--refresh-source-appendix' in sys.argv:
        import nbformat
        path = ROOT/'ResearchLens_Final.ipynb'
        nb = nbformat.read(path,as_version=4)
        nb.cells = [c for c in nb.cells if not c.metadata.get('researchlens_source_appendix')]
        nb.cells.extend(source_appendix())
        nbformat.write(nb,path)
        print('Refreshed exact source listings; preserved executed cells and outputs:',path)
        raise SystemExit(0)
    path = build()
    if '--execute' in sys.argv:
        import nbformat
        from nbclient import NotebookClient
        nb = nbformat.read(path, as_version=4)
        client = NotebookClient(nb, timeout=900, kernel_name='researchlens', resources={'metadata':{'path':str(ROOT)}})
        try:
            client.execute()
        finally:
            nbformat.write(nb, path)
        print('Executed notebook:', path)
