"""An explicit, bounded tool-using state machine; every decision is traceable."""
import json
import time
import uuid
from datetime import datetime, timezone
from .config import OUTPUTS
from .evidence_verifier import verify_evidence
from .rag_pipeline import generate_answer

COMPARISON_FIELDS = {
    'methodology': 'What methodology and model architecture are proposed?',
    'dataset': 'Which datasets and corpora are used in the experiments?',
    'model': 'Which neural model or language model is used?',
    'metrics': 'Which evaluation metrics are used to evaluate the model?',
    'reported_results': 'What numerical experimental results and scores are reported?',
}


def make_plan(question: str, paper_ids: list[str], task: str = 'auto', section: str | None = None) -> dict:
    if not question.strip():
        raise ValueError('Enter a question.')
    if not 1 <= len(paper_ids) <= 3 or len(set(paper_ids)) != len(paper_ids):
        raise ValueError('Select between one and three distinct papers.')
    if task == 'auto':
        task = ('compare' if len(paper_ids) > 1 else 'summary' if any(w in question.lower() for w in ['summarize', 'summarise', 'summary']) else 'qa')
    if task not in {'qa', 'summary', 'compare'}:
        raise ValueError('Unknown task.')
    if task == 'compare' and len(paper_ids) < 2:
        raise ValueError('Comparison requires two or three papers.')
    jobs = []
    for paper_id in paper_ids:
        dimensions = dict(COMPARISON_FIELDS) if task == 'compare' else {'summary' if task == 'summary' else 'question': question}
        lowered = question.lower()
        if task == 'compare':
            if 'language' in lowered:
                dimensions['language'] = 'Which human languages are used in the datasets and experiments?'
            if 'domain' in lowered:
                dimensions['application_domain'] = 'What application domain and research task does this paper study?'
        elif task == 'qa':
            # Multi-part questions need coverage checks for each requested field.
            cues = {'dataset': ['dataset', 'corpus', 'corpora'],
                    'metrics': ['metric', 'evaluat'],
                    'methodology': ['methodology', 'architecture', 'approach'],
                    'reported_results': ['numerical result', 'reported result', 'scores']}
            requested = [field for field, words in cues.items() if any(word in lowered for word in words)]
            if len(requested) > 1:
                dimensions = {field: f"{question} Focus on: {COMPARISON_FIELDS[field]}" for field in requested}
        for dimension, query in dimensions.items():
            jobs.append({'paper_id': paper_id, 'dimension': dimension, 'query': query, 'section': section})
    return {'task': task, 'question': question, 'jobs': jobs,
            'steps': ['plan', 'retrieve', 'verify', 'retry_if_missing', 'synthesize', 'validate_citations'],
            'planner_type': 'deterministic task router with evidence-dependent tool decisions'}


class ResearchAgent:
    def __init__(self, index, generator=None, top_k: int = 5, threshold: float = 0.25, max_retries: int = 1):
        if max_retries not in {0, 1}:
            raise ValueError('This bounded agent permits zero or one retry per subtask.')
        self.index, self.generator = index, generator
        self.top_k, self.threshold, self.max_retries = top_k, threshold, max_retries

    def run(self, question: str, paper_ids: list[str], task: str = 'auto', method: str = 'dense',
            section: str | None = None, verify: bool = True, save_trace: bool = True) -> dict:
        started = time.perf_counter()
        plan = make_plan(question, paper_ids, task, section)
        trace = [{'state': 'plan', 'tool': 'planner', 'input': question, 'output': plan}]
        evidence, coverage, field_hits = [], [], []
        retry_count = 0
        for job in plan['jobs']:
            hits = self.index.search(job['query'], method=method, top_k=self.top_k, paper_id=job['paper_id'])
            if section:
                # Re-query the complete paper then filter, so section summaries are truly scoped.
                hits = self.index.search(job['query'], method=method, top_k=len(self.index.chunks), paper_id=job['paper_id'])
                hits = [h for h in hits if h['section'] == section][:self.top_k]
            trace.append({'state': 'retrieve', 'tool': 'research_retrieval', 'input': {**job, 'method': method},
                          'output': [{'chunk_id': h['chunk_id'], 'score': h['score']} for h in hits]})
            # A section summary requests coverage of the selected section, not
            # lexical overlap with words such as "summarize" or "section".
            verification_query = 'summary' if plan['task'] == 'summary' else job['query']
            check = verify_evidence(verification_query, hits, self.threshold) if verify else {'sufficient': bool(hits), 'accepted': hits, 'reason': 'Verification disabled for ablation.'}
            trace.append({'state': 'verify', 'tool': 'evidence_verification', 'input': {'paper_id': job['paper_id'], 'dimension': job['dimension']},
                          'output': {k: v for k, v in check.items() if k != 'accepted'}})
            if verify and not check['sufficient'] and self.max_retries:
                # One targeted query expansion and larger retrieval pool; no endless loops.
                retry_query = f"{job['query']} {job['dimension']} {section or ''}".strip()
                retried = self.index.search(retry_query, method=method, top_k=min(12, self.top_k*2), paper_id=job['paper_id'])
                if section:
                    retried = [h for h in retried if h['section'] == section]
                check = verify_evidence(verification_query, retried, self.threshold)
                retry_count += 1
                trace.append({'state': 'retry', 'tool': 'research_retrieval', 'input': {'query': retry_query, 'paper_id': job['paper_id']},
                              'output': {'retrieved_ids': [h['chunk_id'] for h in retried], 'sufficient': check['sufficient']}})
            accepted = check['accepted']
            # Balanced per-field selection keeps comparisons within the generator context budget.
            jobs_for_paper = sum(j['paper_id'] == job['paper_id'] for j in plan['jobs'])
            limit = 1 if plan['task'] == 'compare' else max(1, 5 // jobs_for_paper)
            evidence.extend(accepted[:limit])
            field_hits.append({**job, 'hit': accepted[0] if accepted else None})
            coverage.append({'paper_id': job['paper_id'], 'dimension': job['dimension'], 'found': check['sufficient']})
        result = generate_answer(question, evidence, self.generator, plan['task'])
        if plan['task'] == 'compare':
            labels = {hit['chunk_id']: label for label, hit in result['sources'].items()}
            result['comparison_evidence'] = [{
                'paper_id': item['paper_id'], 'dimension': item['dimension'],
                'evidence_excerpt': item['hit']['text'][:500] if item['hit'] else 'Not found in selected text',
                'citation': f"[{labels[item['hit']['chunk_id']]}]" if item['hit'] else '',
                'section': item['hit']['section'] if item['hit'] else None,
            } for item in field_hits]
        missing = [f"{x['paper_id']} / {x['dimension']}" for x in coverage if not x['found']]
        if missing and not result['abstained']:
            result['answer'] += '\n\nEvidence not found for: ' + '; '.join(missing) + '.'
        trace.append({'state': 'synthesize', 'tool': 'answer_generation', 'input': {'chunk_ids': [h['chunk_id'] for h in evidence]},
                      'output': {'raw_answer': result['raw_answer'], 'fallback': result['fallback'],
                                 'citation_mode': result.get('citation_mode','abstention')}})
        trace.append({'state': 'validate_citations', 'tool': 'citation_validator', 'output': result['citation_validation']})
        result.update(plan=plan, trace=trace, coverage=coverage, retry_count=retry_count,
                      elapsed_seconds=round(time.perf_counter()-started, 3), verification_enabled=verify,
                      trace_id=uuid.uuid4().hex[:12], timestamp_utc=datetime.now(timezone.utc).isoformat())
        if save_trace:
            path = OUTPUTS / 'agent_traces' / f"{result['trace_id']}.json"
            path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding='utf-8')
            result['trace_file'] = str(path)
        return result
