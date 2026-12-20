"""Verify the full bundle and assemble one clearly named student delivery."""
import hashlib
import json
import re
import shutil
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import PurePosixPath

from src.config import ROOT


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    archive = ROOT / 'reports/ResearchLens_Submission.zip'
    require(archive.is_file(), 'Build the full bundle with scripts.package_submission --include-models first.')
    audit = json.loads((ROOT / 'reports/SUBMISSION_AUDIT.json').read_text(encoding='utf-8'))
    require(audit.get('software_ready') and audit.get('demo_decode_verified'), 'Software/video audit is not ready.')
    live = json.loads((ROOT / 'outputs/metrics/live_ui_check.json').read_text(encoding='utf-8'))
    require(all(live.get(k) for k in ('passed', 'response_type_visible', 'stale_answer_cleared_after_task_change')),
            'The current live-answer regression check has not passed.')
    log = (ROOT / 'reports/DELIVERY_STATUS.md').read_text(encoding='utf-8')
    require('29 passed' in log, 'Refresh the delivery status after the complete 29-test run.')
    weights_checked = 0
    source_count = 0
    with zipfile.ZipFile(archive) as bundle:
        require(bundle.testzip() is None, 'Archive CRC check failed.')
        names = set(bundle.namelist())
        for name in names:
            path = PurePosixPath(name)
            require(not path.is_absolute() and '..' not in path.parts and '\\' not in name,
                    f'Unsafe archive path: {name}')
            require(not set(path.parts) & {'ali-trial-project', '.envs', 'cache', '__pycache__'},
                    f'Non-submission content in archive: {name}')
        # Every archived deliverable must still match the working copy.
        # This catches rebuilding a notebook or guide after packaging.
        for name in sorted(names):
            if name.endswith('/'):
                continue
            file = ROOT / name
            require(file.is_file(), f'Archive file missing locally: {name}')
            with bundle.open(name) as stream:
                checksum = hashlib.file_digest(stream, 'sha256').hexdigest()
            require(checksum == digest(file), f'Stale packaged file: {name}; rebuild the full ZIP.')
        notebook = json.loads(bundle.read('ResearchLens_Final.ipynb'))
        cells = [c for c in notebook['cells'] if c['cell_type'] == 'code']
        require(cells and all(c.get('execution_count') is not None for c in cells), 'Unexecuted notebook cells.')
        require(not any(o.get('output_type') == 'error' for c in cells for o in c.get('outputs', [])),
                'Notebook has error outputs.')
        for cell in notebook['cells']:
            meta = cell.get('metadata', {})
            if source := meta.get('researchlens_source_path'):
                require(hashlib.sha256(bundle.read(source)).hexdigest() == meta['researchlens_source_sha256'],
                        f'Notebook source mismatch: {source}')
                source_count += 1
        require(source_count == 19, 'Expected all 19 core implementation listings.')
        for model in json.loads(bundle.read('models/manifest.json')):
            require(re.fullmatch(r'[0-9a-f]{40}', model['revision']), 'Model revision is not pinned.')
            directory = 'minilm' if 'MiniLM' in model['repository'] else 'qwen'
            for item in model['files']:
                name = f"models/{directory}/{item['file']}"
                require(bundle.getinfo(name).file_size == item['bytes'], f'Model size mismatch: {name}')
                with bundle.open(name) as stream:
                    checksum = hashlib.file_digest(stream, 'sha256').hexdigest()
                require(checksum == item['sha256'], f'Model hash mismatch: {name}')
                weights_checked += 1
        for name in ('SUBMISSION_README.md', 'scripts/finalize_submission.py',
                     'docs/references/NLP - Final Project.pdf', 'demo/ResearchLens_Demo.webm',
                     'data/raw/qasper/qasper-train-v0.3.json', 'data/raw/qasper/qasper-dev-v0.3.json',
                     'data/raw/qasper/qasper-test-v0.3.json', 'models/minilm/model.safetensors',
                     'models/qwen/model.safetensors'):
            require(name in names, f'Required deliverable absent: {name}')
        predictions = json.loads(bundle.read('outputs/metrics/qa_predictions.json'))
        require(all(f"outputs/agent_traces/{row['trace_id']}.json" in names for row in predictions),
                'Missing evaluation traces.')
    destination = ROOT / 'FINAL_SUBMISSION'
    require(shutil.disk_usage(ROOT).free > archive.stat().st_size + 100 * 1024**2,
            'Not enough free space for the canonical delivery.')
    destination.mkdir(exist_ok=True)
    files = {
        'ResearchLens_Final_Submission.zip': archive,
        'ResearchLens_Final.ipynb': ROOT / 'ResearchLens_Final.ipynb',
        'ResearchLens_Final.html': ROOT / 'reports/ResearchLens_Final.html',
        'ResearchLens_Demo.webm': ROOT / 'demo/ResearchLens_Demo.webm',
    }
    for name, source in files.items():
        shutil.copyfile(source, destination / name)
        require(digest(source) == digest(destination / name), f'Copy hash mismatch: {name}')
    try:
        commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True,
                                capture_output=True, check=True).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        commit = 'Not available in extracted copy'
    qa = json.loads((ROOT / 'outputs/metrics/qa_summary.json').read_text(encoding='utf-8'))
    report = {
        'prepared_at_utc': datetime.now(timezone.utc).isoformat(), 'source_commit': commit,
        'archive_crc_verified': True, 'all_packaged_files_match_working_copy': True,
        'packaged_model_files_hash_verified': weights_checked,
        'executed_notebook_cells': len(cells), 'notebook_error_outputs': 0,
        'matching_notebook_source_listings': source_count, 'full_tests_passed': 29,
        'browser_navigation_checks': audit['browser_checks_passed'], 'live_ui_regression_passed': True,
        'qa_f1': qa['f1'], 'qa_exact_match': qa['exact_match'],
        'software_package_ready': True, 'university_submission_complete': False,
        'limits': 'Verification checks files and recorded runs, not factual correctness of every answer. '
                  'Fresh installation on another computer and student contributions/submission remain unverified.',
        'files': {name: {'bytes': (destination / name).stat().st_size,
                         'sha256': digest(destination / name)} for name in files},
    }
    (destination / 'VERIFICATION.json').write_text(json.dumps(report, indent=2), encoding='utf-8', newline='\n')
    readme = f'''# ResearchLens - final submission delivery

Team: Ziyad Azzaz (231002972), Ali Bassem (231000323), Abdelrahman Rowehil (231002537).
Source commit: `{commit}`.

## Submit

**ResearchLens_Final_Submission.zip** is the complete code/data/model asset bundle.
If the portal requests separate files, also upload the supplied **ResearchLens_Final.ipynb**
and **ResearchLens_Demo.webm**. They are identical to their copies inside the ZIP.
The HTML is an optional reading backup. Do not upload only the notebook as the runnable project.
Check the professor's file-size limits; the full archive is approximately {archive.stat().st_size / 1024**2:.1f} MiB.

## Discuss

1. Open ResearchLens_Final.ipynb or ResearchLens_Final.html for saved outputs.
2. Extract the ZIP to a writable folder; open SUBMISSION_README.md first.
3. Follow README.md for first-time environment setup. On the already prepared original project,
   run `Set-ExecutionPolicy -Scope Process Bypass` and `.\\launch.ps1 -WarmModels` in PowerShell.
4. Open http://localhost:8501. Demonstrate QA, source evidence, agent plan/tools/retry,
   a selected-section summary and the comparison evidence table.
5. Show the measured results and an error case. Explain the code in src/ and app/.

The full archive includes source, executed notebook, interface, QASPER data, pretrained weights,
requirements, experiments, traces, tests, licenses, documentation and demonstration video.
The environment/cache are excluded; initial dependency installation needs internet.
After setup, model inference uses local assets without an API key. Avoid simultaneous model sessions.

## Verified versus still required

Recorded checks: 29 tests passed; 9 notebook code cells executed without errors; 19 matching source
listings; 7 navigation checks; real-answer/response-label/stale-result check passed. Packaged files
and model hashes were checked. See VERIFICATION.json and SHA256SUMS.txt.

QA F1 is {qa['f1']:.4f}, EM is {qa['exact_match']:.4f} on 50 questions. Generated comparisons remain weak,
and the agent ablation did not show an answer-F1 gain. Citation identifiers are not proof of correctness.
The video is a condensed five-minute real-app recording with silent captions and waits omitted.
Watch it completely and add your own explanation/narration or a team-led recording if needed.

Each member must record actual contributions, understand every module, rehearse and attend discussion.
Confirm registration, current submission arrangements and the portal upload. The handout deadline
was 19 December 2026, 11:59 PM Cairo time. No university upload or grading guarantee is claimed.
'''
    (destination / 'README.md').write_text(readme, encoding='utf-8', newline='\n')
    names = sorted([*files, 'README.md', 'VERIFICATION.json'])
    (destination / 'SHA256SUMS.txt').write_text(
        ''.join(f'{digest(destination / name)}  {name}\n' for name in names), encoding='ascii', newline='\n')
    print(json.dumps({'delivery': str(destination), 'source_commit': commit,
                      'software_package_ready': True, 'files': names + ['SHA256SUMS.txt']}, indent=2))


if __name__ == '__main__':
    main()
