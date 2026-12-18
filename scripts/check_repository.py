"""Model-free checks suitable for fresh clones and continuous integration."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-report', action='store_true')
    args = parser.parse_args()
    files = sorted(set(ROOT.glob('*.md')) | set((ROOT/'docs').rglob('*.md')) |
                   {ROOT/'scripts/README.md', ROOT/'outputs/README.md', ROOT/'demo/DEMO_SCRIPT.md',
                    ROOT/'data/README_data.md', ROOT/'models/README_models.md'})
    broken, count, optional = [], 0, 0
    for file in files:
        for target in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
            target = target.strip('<>')
            if urlsplit(target).scheme or target.startswith('#'):
                continue
            path = (file.parent/unquote(target.split('#')[0])).resolve()
            # Submission bundles and downloaded assets are intentionally local.
            if path.suffix == '.zip' or path.is_relative_to(ROOT/'data/raw') or path.is_relative_to(ROOT/'data/processed'):
                optional += 1
                continue
            count += 1
            if not path.exists():
                broken.append(f'{file.relative_to(ROOT)}: {target}')
    assert not broken, 'Broken documentation links:\n'+'\n'.join(broken)
    notebook = json.loads((ROOT/'ResearchLens_Final.ipynb').read_text(encoding='utf-8'))
    cells = [c for c in notebook['cells'] if c['cell_type'] == 'code']
    assert cells and all(c.get('execution_count') is not None for c in cells), 'Notebook has unexecuted cells.'
    assert not [o for c in cells for o in c.get('outputs',[]) if o.get('output_type') == 'error'], 'Notebook has error outputs.'
    sources = []
    for cell in notebook['cells']:
        metadata = cell.get('metadata', {})
        if name := metadata.get('researchlens_source_path'):
            assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == metadata['researchlens_source_sha256'], f'Stale notebook source listing: {name}'
            sources.append(name)
    assert sources, 'Notebook has no source appendix.'
    models = json.loads((ROOT/'models/manifest.json').read_text(encoding='utf-8'))
    assert len(models) == 2
    assert all(re.fullmatch(r'[0-9a-f]{40}', m['revision']) and m.get('files') for m in models), 'Missing pinned model metadata.'
    assert (ROOT/'reports/ResearchLens_Final.html').is_file()
    report = {'passed':True, 'documentation_files':len(files), 'local_links_checked':count,
              'optional_local_artifact_links':optional, 'executed_notebook_cells':len(cells),
              'matching_source_files':len(sources), 'pinned_models':len(models),
              'scope':'Repository integrity only; no model download/inference or university submission certification.'}
    if args.write_report:
        output = ROOT/'outputs/metrics/repository_check.json'
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
