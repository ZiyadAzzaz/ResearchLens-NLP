"""Write the results report from measured artifacts, never hardcoded scores."""
import json
from src.config import ROOT, OUTPUTS, MODELS
import pandas as pd
from src.artifacts import read_log


def table(frame):
    frame = frame.fillna('N/A')
    headers = [str(c) for c in frame.columns]
    rows = ['| '+' | '.join(headers)+' |', '| '+' | '.join(['---']*len(headers))+' |']
    for row in frame.itertuples(index=False, name=None):
        rows.append('| '+' | '.join(str(x).replace('|','/') for x in row)+' |')
    return '\n'.join(rows)


def main():
    metrics = OUTPUTS/'metrics'
    env = json.loads((metrics/'environment.json').read_text())
    audit = json.loads((metrics/'dataset_audit.json').read_text())
    manifest = json.loads((metrics/'experiment_manifest.json').read_text())
    models = json.loads((MODELS/'manifest.json').read_text())
    retrieval = pd.read_csv(metrics/'retrieval_summary.csv')
    qa = json.loads((metrics/'qa_summary.json').read_text())
    ablation = pd.read_csv(metrics/'agent_ablation_summary.csv')
    comparisons = json.loads((metrics/'comparison_results.json').read_text())
    predictions = pd.DataFrame(json.loads((metrics/'qa_predictions.json').read_text()))
    tests = read_log(OUTPUTS/'logs/pytest.txt').replace('\r\n','\n').replace('\r','\n')
    best_recall = retrieval.loc[retrieval['recall_at_10'].idxmax()]
    best_rank = retrieval.loc[retrieval['mrr_at_10'].idxmax()]
    findings = (f"On {manifest['retrieval_evaluable_questions']} text-evaluable questions, the highest Recall@10 was "
                f"{best_recall['recall_at_10']:.4f} ({best_recall['method']}); highest MRR@10 was "
                f"{best_rank['mrr_at_10']:.4f} ({best_rank['method']}). The answer-body token F1 was "
                f"{qa['f1']:.4f} and Exact Match was {qa['exact_match']:.4f} on {qa['n_questions']} QA cases. "
                "Retrieval quality, answer quality and context provenance are separate outcomes.")
    sections = [
        '# ResearchLens — measured results and delivery report',
        'Generated from saved experiment artifacts. Scores are 0–1, not percentages. This is a preliminary project evaluation, not an official QASPER leaderboard submission.',
        '**Team:** Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).',
        findings,
        '## Actual runtime environment',
        '```json\n'+json.dumps(env,indent=2)+'\n```',
        'NVIDIA RTX 3050 Laptop GPU, 4 GB VRAM, was detected with nvidia-smi. The selected installed PyTorch build is CPU-only; no CUDA acceleration is claimed. All project files, data, weights, caches and the NLP environment live in the E: workspace. The Windows C: drive was full during setup; elevated commands allowed project work to continue without deleting unrelated files.',
        '## Downloaded data',
        table(pd.DataFrame([{'split':split,**{k:v for k,v in values.items() if k in ['papers','questions','answers']}} for split,values in audit['splits'].items()])),
        'No paper IDs overlap across official splits. The audit records a training paper with missing full text. Original JSON, processed JSONL, five inspected real records, archive hashes and original evaluator/README files are saved.',
        '## Local pretrained models',
        table(pd.DataFrame([{'model':m['repository'],'revision':m['revision'],'location':m['path']} for m in models])),
        'No fine-tuning was performed. Model cards and file hashes are retained. MiniLM uses CPU embeddings and Qwen uses CPU greedy generation.',
        '## Experiment protocol',
        f"Seed {manifest['seed']}; official **{manifest['split']}** split; **{manifest['retrieval_sample_size']}** sampled questions; **{manifest['retrieval_evaluable_questions']}** with mapped textual evidence for retrieval; **{manifest['qa_sample_size']}** QA predictions; **{manifest['ablation_sample_size']}** paired agent ablation cases. Chunking: 220 MiniLM wordpieces, overlap 40. Top-k: 5; MRR cutoff: 10. Evidence cosine threshold .25 OR lexical term overlap ≥ .5. Gold references never enter generation prompts.",
        f"Retrieval exclusions: {len(manifest['excluded_from_retrieval_metrics'])} questions without mapped textual evidence. Details are in experiment_manifest.json, including unanswerable/table/figure cases. Evidence union across annotators and whole paragraph attribution are project-specific choices. Touching part of a paragraph counts as coverage; this can overestimate usable evidence in that paragraph.",
        '## Retrieval and evidence results', table(retrieval.round(4)),
        'Recall@k is gold paragraph coverage, not simply hit rate. MRR@10 uses the first chunk containing any gold paragraph. Evidence P/R/F1 uses the unique original paragraphs represented in top-5 chunks.',
        '## Answer quality', '```json\n'+json.dumps(qa,indent=2)+'\n```',
        'QA metrics use citation-stripped normalized answer bodies, excluding the context-attribution metadata footer. One best-F1 reference supplies token P/R/F1; EM accepts any exact normalized reference. Abstention maps to “unanswerable.” Unknown model citation IDs still trigger exact-excerpt fallback. When the model omits labels, Python appends a clearly marked Retrieved context list; that proves context provenance, not entailment. The fallback and abstention fractions are disclosed above.',
        '## Development iteration and test separation',
        'The initial seed-42 test run is preserved under outputs/metrics/baseline_v1. Its frequent citation omission exposed a formatting failure. A synthetic example checked on train/validation did not solve it, so context attribution was made software-owned. Final seed-43 reporting excludes all 60 previously inspected test question IDs. The runs use different samples and cannot establish a paired causal performance improvement.',
        '## Agent verification/retry ablation', table(ablation.round(4)),
        'Task success is a declared proxy: token F1 ≥ .5, valid citation status, and no excerpt fallback. Cited-source gold alignment means the cited source touches human evidence, **not semantic entailment of its claim**. Empty/no-citation rows are excluded from that alignment mean. Completed-multistep and citation-ID validity cannot establish answer correctness. Evidence-verification success means the tool found acceptable context; the disabled baseline simply has nonempty retrieval.',
        '## Separate multi-paper checks', '```json\n'+json.dumps(comparisons['summary'],indent=2)+'\n```',
        'Three developer-curated cases use source-checked training-paper abstracts and stored expected concepts. Keyword coverage and per-paper source coverage are limited proxies. They are not independent human correctness scores or a general comparison benchmark. Inspect comparison_cases.json, comparison_results.json and the referenced full traces.',
        '## Error analysis',
    ]
    for _, row in predictions.sort_values('f1').head(3).iterrows():
        sections.append(f"### {row['question']}\n\nReference(s): {row['references']}\n\nPrediction: {str(row['prediction'])[:1000]}\n\nToken F1: {row['f1']:.4f}; fallback: {row['fallback']}; abstained: {row['abstained']}.")
    sections.extend([
        '## Tests', '```text\n'+tests[-5000:]+'\n```',
        '## Findings and limits',
        'Compare baselines using the measured table; hybrid retrieval is not assumed to win. The ablation must be interpreted from observed values, including neutral or negative effects. The small generator and heuristic verifier limit QA quality. Source-ID checks reject invented identifiers, but valid citations can still accompany unsupported claims. This is a primary limitation and a reason for manual source inspection.',
        'Other limits: English NLP domain, small fixed sample, incomplete tables/equations/OCR, page-based uploaded-PDF sections, and summaries built from selected passages. Cross-task numeric results cannot be ranked as a common winner. The software does not validate scientific truth.',
        '## Deliverables and remaining student actions',
        'Source modules, Streamlit app, tests, local data/models, documented notebook, trace examples, experiment outputs, viva guide, live coding guide, demo script and packaging/audit scripts are included. Team names/IDs are supplied. Check SUBMISSION_AUDIT.json for observed notebook and video status. Actual student contributions, form registration, personal discussion rehearsal, video review/narration, and final university upload remain the students’ responsibility.',
    ])
    text = '\n\n'.join(sections)+'\n'
    (ROOT/'reports/RESULTS.md').write_text('\n'.join(line.rstrip() for line in text.splitlines())+'\n',encoding='utf-8',newline='\n')
    print('Wrote reports/RESULTS.md')


if __name__ == '__main__': main()
