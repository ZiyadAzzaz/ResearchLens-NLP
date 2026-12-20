"""Build a reviewable ZIP; does not upload or publish anything."""
import argparse
import zipfile
import json
import hashlib
from src.config import ROOT


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--include-models', action='store_true', help='Include ~1.1 GB pretrained weights for offline running.')
    mode.add_argument('--compact', action='store_true', help='Small academic bundle; download full data and pretrained weights during setup.')
    args = parser.parse_args()
    output = ROOT/'reports'/('ResearchLens_Submission.zip' if args.include_models else 'ResearchLens_Code_And_Notebook.zip')
    if args.compact:
        output = ROOT/'FINAL_SUBMISSION/ResearchLens_Compact_Submission.zip'
    output.parent.mkdir(parents=True, exist_ok=True)
    folders = ['src','app','scripts','tests','docs','demo','reports','requirements','.github','outputs/metrics','outputs/figures','data/raw/qasper','data/samples','.streamlit']
    if args.compact:
        folders.remove('data/raw/qasper')
    if args.include_models:
        folders.append('models')
    else:
        files_without_weights = [ROOT/'models/manifest.json',ROOT/'models/README_models.md',ROOT/'models/LICENSE-APACHE-2.0.txt']
    files = [ROOT/n for n in ['SUBMISSION_README.md','START_HERE.md','ResearchLens_Final.ipynb','reports/ResearchLens_Final.html','README.md','CONTRIBUTING.md','.editorconfig','.gitattributes','.gitignore','outputs/README.md','requirements.txt','requirements/lock.txt','requirements/dev.txt','launch.ps1','pytest.ini','data/README_data.md']]
    files.extend((ROOT/'data').glob('LICENSE*'))
    files.append(ROOT/'COMPACT_SUBMISSION_README.md')
    files.append(ROOT/'PROJECT_STUDY_MAP.md')
    if not args.include_models:
        files.extend(files_without_weights)
    # Include actual traces referenced by predictions and comparison cases.
    files.extend((ROOT/'outputs/agent_traces').glob('*.json'))
    # The authoritative complete test run; keep temporary failed attempts local.
    files.append(ROOT/'outputs/logs/pytest.txt')
    files.extend((ROOT/'outputs/logs').glob('local_torch_provenance.json'))
    for folder in folders:
        files.extend(p for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts
                     and '.cache' not in p.parts and 'recordings' not in p.parts and p.suffix not in {'.zip','.partial','.pyc','.sha256'}
                     and not p.name.startswith('ZIP_CONTENTS_'))
    files = sorted(p for p in set(files) if p.exists() and p != output)
    manifest = ROOT/'reports'/('ZIP_CONTENTS_COMPACT.json' if args.compact else 'ZIP_CONTENTS_FULL.json' if args.include_models else 'ZIP_CONTENTS_CODE.json')
    manifest.write_text(json.dumps({'archive':output.name, 'includes_model_weights':args.include_models,
        'includes_full_raw_dataset':not args.compact,
        'asset_download_required':not args.include_models,
        'excluded':['.envs/','cache/','__pycache__/','demo/recordings/'],
        'files':[{'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size} for p in files]},indent=2),encoding='utf-8')
    files.append(manifest)
    with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9 if args.compact else 2) as archive:
        for file in sorted(set(files)):
            if file.exists() and file != output:
                archive.write(file,file.relative_to(ROOT))
    with zipfile.ZipFile(output) as archive:
        bad = archive.testzip()
        if bad:
            raise RuntimeError(f'ZIP CRC check failed: {bad}')
        names = set(archive.namelist())
        expected = {'SUBMISSION_README.md','PROJECT_STUDY_MAP.md','START_HERE.md','ResearchLens_Final.ipynb','reports/ResearchLens_Final.html','docs/project/PROJECT_WALKTHROUGH.md',
                    'CONTRIBUTING.md','docs/README.md','scripts/README.md','outputs/README.md',
                    'requirements/ci.txt','.github/workflows/checks.yml',
                    'docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md','docs/discussion/DISCUSSION_GUIDE.md',
                    'docs/handoff/HANDOFF_CHECKLIST.md','docs/handoff/TEAMMATE_CONTINUATION_PROMPT.md','src/rag_pipeline.py',
                    'app/streamlit_app.py','scripts/environment.ps1','scripts/setup.ps1','launch.ps1',
                    'reports/RESULTS.md','reports/SUBMISSION_AUDIT.json','reports/DELIVERY_STATUS.md',
                    'outputs/metrics/qa_predictions.json','outputs/metrics/retrieval_summary.csv',
                    'models/manifest.json','demo/ResearchLens_Demo.webm'}
        if args.compact:
            expected |= {'COMPACT_SUBMISSION_README.md','data/samples/five_real_records.json','data/samples/comparison_cases.json'}
            if any(n.startswith('data/raw/') or n.endswith('.safetensors') for n in names):
                raise RuntimeError('Compact archive unexpectedly contains full data or weights.')
        else:
            expected |= {'data/raw/qasper/qasper-train-v0.3.json','data/raw/qasper/qasper-dev-v0.3.json',
                         'data/raw/qasper/qasper-test-v0.3.json'}
        if args.include_models:
            expected |= {'models/minilm/model.safetensors','models/qwen/model.safetensors'}
        if not expected <= names:
            raise RuntimeError(f'ZIP missing key deliverables: {expected-names}')
    with output.open('rb') as stream:
        digest = hashlib.file_digest(stream,'sha256').hexdigest()
    output.with_suffix('.zip.sha256').write_text(digest+'  '+output.name+'\n',encoding='ascii')
    print(output, output.stat().st_size, 'bytes; CRC verified; SHA-256', digest)


if __name__ == '__main__': main()
