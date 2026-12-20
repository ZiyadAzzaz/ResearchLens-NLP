import re
import numpy as np
import pytest
from src.artifacts import read_log
from src.preprocessing import normalize_text, tokenize, extract_pdf
from src.chunking import chunk_paper
from src.hybrid_retrieval import reciprocal_rank_fusion
from src.retrieval import ResearchIndex
from src.evaluation import token_metrics, qa_metrics, retrieval_metrics, gold_paragraphs
from src.data_loader import answer_text, dataset_audit
from src.evidence_verifier import verify_evidence
from src.rag_pipeline import validate_citations, generate_answer
from src.agent_workflow import ResearchAgent, make_plan


class WordTokenizer:
    def __call__(self, text, **kwargs):
        return {'offset_mapping': [m.span() for m in re.finditer(r'\S+', text)]}


@pytest.fixture
def paper():
    return {'id':'p1', 'title':'Evidence Test', 'abstract':'', 'full_text':[
        {'section_name':'Methods', 'paragraphs':['We use BERT for classification.']},
        {'section_name':'Results', 'paragraphs':['Accuracy is 95 percent on the News dataset.']}], 'qas':[]}


def fake_encode(texts):
    vectors = []
    for text in texts:
        t = text.lower()
        vectors.append([1.0 + ('bert' in t), 1.0 + ('accuracy' in t), 0.5])
    return np.array(vectors, dtype='float32')


@pytest.fixture
def index(paper):
    return ResearchIndex(chunk_paper(paper, WordTokenizer()), encode_fn=fake_encode, persist=False)


class CitingGenerator:
    def generate(self, question, sources, task='qa'):
        return 'The paper uses BERT for classification. [E1]'


def test_normalization_preserves_science():
    assert normalize_text('  BERT\n does not reduce F1=95.3% — α. ') == 'BERT does not reduce F1=95.3% — α.'
    assert 'not' in tokenize('Does not remove negation')


def test_prepare_data_from_empty_directories(tmp_path, monkeypatch, paper):
    """A fresh clone must create every output parent without manual setup."""
    import tarfile
    from scripts import prepare
    from src import data_loader

    def local_archive(url, destination):
        with tarfile.open(destination, 'w:gz'):
            pass

    monkeypatch.setattr(prepare, 'DATA', tmp_path / 'data')
    monkeypatch.setattr(prepare, 'OUTPUTS', tmp_path / 'outputs')
    monkeypatch.setattr(prepare, 'download', local_archive)
    monkeypatch.setattr(data_loader, 'load_split', lambda split: [paper])
    monkeypatch.setattr(data_loader, 'dataset_audit', lambda splits: {'splits': list(splits)})
    prepare.prepare_data()
    import json
    audit = json.loads((tmp_path / 'outputs/metrics/dataset_audit.json').read_text())
    assert len(audit['sources']) == 2
    for split in data_loader.SPLIT_FILES:
        rows = (tmp_path / f'data/processed/{split}.jsonl').read_text().splitlines()
        assert json.loads(rows[0])['id'] == paper['id']
    assert (tmp_path / 'data/samples/five_real_records.json').is_file()


def test_windows_and_utf8_logs(tmp_path):
    path = tmp_path/'log.txt'
    for encoding in ['utf-8','utf-16']:
        path.write_text('26 passed — real output',encoding=encoding)
        assert read_log(path) == '26 passed — real output'


def test_chunk_metadata_and_boundaries(paper):
    chunks = chunk_paper(paper, WordTokenizer(), max_tokens=5, overlap=1)
    assert len(chunks) == 3
    assert all(c['token_count'] <= 5 for c in chunks)
    assert chunks[0]['section'] == 'Methods'
    assert all(c['page_number'] is None for c in chunks)
    assert len({c['chunk_id'] for c in chunks}) == len(chunks)
    assert all(c['paragraph_ids'] and c['paragraph_texts'] for c in chunks)


def test_invalid_chunk_overlap(paper):
    with pytest.raises(ValueError):
        chunk_paper(paper, WordTokenizer(), max_tokens=10, overlap=10)


@pytest.mark.parametrize('method', ['tfidf', 'bm25', 'dense', 'hybrid'])
def test_retrieval_and_paper_filter(index, method):
    hits = index.search('BERT classification', method, 1, paper_id='p1')
    assert hits[0]['section'] == 'Methods'
    assert index.search('BERT', method, 1, paper_id='other') == []
    assert index.search('   ', method) == []


def test_rrf_rewards_agreement():
    result = reciprocal_rank_fusion([[0,1,2],[2,1,3]])
    assert result[0][0] == 2
    assert result[-1][0] == 3


def test_false_yes_no_not_lost():
    assert answer_text({'unanswerable':False, 'yes_no':False}) == 'no'
    assert answer_text({'unanswerable':True}) == 'unanswerable'


def test_leakage_detection(paper):
    with pytest.raises(ValueError, match='leakage'):
        dataset_audit({'train':[paper], 'test':[paper]})


def test_gold_paragraph_mapping(paper):
    qa = {'answers':[{'answer':{'evidence':['Accuracy is 95 percent on the News dataset.', 'FLOAT SELECTED: Table 1']}}]}
    gold = gold_paragraphs(paper, qa)
    assert len(gold['paragraph_ids']) == 1
    assert gold['float_count'] == 1
    assert len(gold['unmatched']) == 1


def test_metrics_known_values():
    score = token_metrics('BERT uses news [E1]', 'BERT uses data')
    assert score['f1'] == pytest.approx(2/3)
    assert qa_metrics('no', ['yes','no'])['exact_match'] == 1
    score = retrieval_metrics([{'paragraph_ids':['wrong']},{'paragraph_ids':['gold']}], {'gold'})
    assert score['mrr_at_10'] == 0.5
    assert score['recall_at_5'] == 1
    assert score['evidence_precision'] == 0.5


def test_citation_rejects_unknown_id(index):
    sources = {'E1': index.chunks[0]}
    assert validate_citations('Answer [E1]', sources)['valid']
    assert not validate_citations('Answer [E9]', sources)['valid']
    assert not validate_citations('No citation', sources)['valid']
    assert not validate_citations('Answer [E1] plus invented source [Example]', sources)['valid']


def test_mrr_is_truncated_to_ten():
    hits = [{'paragraph_ids':['wrong']} for _ in range(10)] + [{'paragraph_ids':['gold']}]
    assert retrieval_metrics(hits, {'gold'})['mrr_at_10'] == 0


def test_irrelevant_and_missing_metadata_rejected(index):
    hit = {**index.chunks[0], 'dense_score':0.01}
    assert not verify_evidence('galaxies telescopes', [hit])['sufficient']
    assert not verify_evidence('BERT classification', [{**hit, 'section':''}])['sufficient']


def test_end_to_end_agent(index):
    result = ResearchAgent(index, CitingGenerator()).run('What BERT model is used?', ['p1'], save_trace=False)
    assert result['citation_validation']['valid']
    assert not result['abstained']
    assert result['trace'][-1]['state'] == 'validate_citations'
    assert result['plan']['task'] == 'qa'


def test_retry_bound_and_abstention(index):
    class EmptyIndex:
        def search(self, *args, **kwargs):
            return []
    result = ResearchAgent(EmptyIndex(), CitingGenerator()).run('Unknown?', ['p1'], save_trace=False)
    assert result['retry_count'] == 1
    assert result['abstained']
    with pytest.raises(ValueError):
        ResearchAgent(index, max_retries=2)


def test_comparison_plans_per_paper():
    plan = make_plan('Compare methods', ['p1','p2'])
    assert plan['task'] == 'compare'
    assert len(plan['jobs']) == 10
    with pytest.raises(ValueError):
        make_plan('Compare', ['p1'], 'compare')


def test_multipart_question_checks_requested_fields():
    plan = make_plan('Which dataset is used and which evaluation metrics are reported?', ['p1'])
    assert {job['dimension'] for job in plan['jobs']} == {'dataset', 'metrics'}
    assert plan['task'] == 'qa'


def test_comparison_adds_requested_language_tool():
    plan = make_plan('Compare the languages of the datasets', ['p1', 'p2'])
    assert sum(job['dimension'] == 'language' for job in plan['jobs']) == 2


def test_summary_accepts_valid_selected_section_without_query_overlap(index):
    result = ResearchAgent(index, CitingGenerator(), threshold=0.99).run(
        'Summarize the Methods section', ['p1'], task='summary', section='Methods', save_trace=False)
    assert result['coverage'][0]['found']
    assert {c['section'] for c in result['sources'].values()} == {'Methods'}


def test_citation_failure_uses_exact_excerpts(index):
    class BadGenerator:
        def generate(self, *args, **kwargs):
            return 'An invented answer [E999]'
    result = generate_answer('BERT?', index.chunks, BadGenerator())
    assert result['fallback']
    assert 'invented answer' not in result['answer']
    assert result['citation_validation']['valid']


def test_uncited_answer_has_explicit_context_provenance(index):
    class UncitedGenerator:
        def generate(self, *args, **kwargs): return 'The paper uses BERT.'
    result = generate_answer('Which model?', index.chunks, UncitedGenerator())
    assert result['citation_mode'] == 'context_provenance'
    assert not result['claim_support_verified']
    assert result['answer_body'] == 'The paper uses BERT.'
    assert 'Retrieved context:' in result['answer']
    assert result['citation_validation']['valid']


def test_pdf_extraction_actual_pages():
    import pymupdf
    with pymupdf.open() as doc:
        page = doc.new_page()
        page.insert_text((72,72), 'Scientific paper: BERT achieves 95 percent accuracy.')
        content = doc.tobytes()
    paper = extract_pdf(content, 'test.pdf')
    assert paper['full_text'][0]['page_number'] == 1
    assert '95 percent' in paper['full_text'][0]['paragraphs'][0]
