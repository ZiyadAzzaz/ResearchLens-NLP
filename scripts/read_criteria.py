"""Extract both supplied PDFs for the requirements crosswalk."""
from src.config import ROOT
import pymupdf

for path in (ROOT/'docs/references').glob('*.pdf'):
    with pymupdf.open(path) as document:
        pages = [f'PAGE {i+1}\n{page.get_text()}' for i, page in enumerate(document)]
        target = ROOT / 'docs/references' / (path.stem + '.txt')
        text = '\n\n'.join(pages)
        target.write_text('\n'.join(line.rstrip() for line in text.splitlines()).rstrip()+'\n', encoding='utf-8', newline='\n')
        print(f'=== {path.name} ===\n' + '\n\n'.join(pages))
        document[0].get_pixmap(matrix=pymupdf.Matrix(1.2, 1.2)).save(str(ROOT/'outputs/figures'/f'{path.stem}_page1.png'))
