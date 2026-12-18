"""Heuristic evidence checks, not a claim of semantic entailment verification."""
from .preprocessing import tokenize

STOP = set('the a an is are was were do does did what which how why when where of to in for and or by with this that paper research study authors describe explain compare summarize summary main proposed'.split())


def verify_evidence(question: str, hits: list[dict], threshold: float = 0.25) -> dict:
    terms = set(tokenize(question)) - STOP
    accepted, rejected = [], []
    for hit in hits:
        metadata_ok = all(hit.get(key) for key in ['chunk_id', 'paper_id', 'paper_title', 'section', 'text'])
        overlap = len(terms & set(tokenize(hit.get('text', '')))) / max(len(terms), 1)
        relevant = hit.get('dense_score', 0) >= threshold or overlap >= 0.5
        if not terms:
            relevant = True  # Broad summary requests are verified by per-section coverage instead.
        (accepted if metadata_ok and relevant else rejected).append(hit)
    return {'sufficient': bool(accepted), 'accepted': accepted, 'rejected_ids': [h.get('chunk_id') for h in rejected],
            'reason': 'Relevant text and valid source metadata found.' if accepted else 'No sufficiently relevant textual evidence.',
            'threshold': threshold, 'check_type': 'lexical overlap OR embedding cosine; not entailment'}
