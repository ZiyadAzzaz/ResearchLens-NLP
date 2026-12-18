"""Small dependency-free downloader for the two pinned Hugging Face snapshots."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from urllib.request import urlopen
from urllib.parse import quote
from src.config import MODELS, EMBEDDING_MODEL, GENERATION_MODEL
from .prepare import download


def main():
    manifest_path = MODELS/'manifest.json'
    saved = {item['repository']:item for item in json.loads(manifest_path.read_text(encoding='utf-8'))} if manifest_path.exists() else {}
    manifest = []
    for repo, directory in [(EMBEDDING_MODEL,'minilm'),(GENERATION_MODEL,'qwen')]:
        pinned = saved.get(repo,{}).get('revision')
        endpoint = 'https://huggingface.co/api/models/'+repo + ('/revision/'+quote(pinned,safe='') if pinned else '')
        with urlopen(endpoint, timeout=60) as response:
            info = json.load(response)
        revision = info['sha']
        filenames = [s['rfilename'] for s in info['siblings']
                     if s['rfilename'].endswith(('.json','.txt','.safetensors','.model','.jinja','.md'))
                     and not s['rfilename'].startswith(('onnx/','openvino/'))]
        def fetch(filename):
            path = MODELS/directory/filename
            download(f'https://huggingface.co/{repo}/resolve/{revision}/{quote(filename)}',path)
            print(f'{repo}: {filename} ({path.stat().st_size:,} bytes)', flush=True)
            return {'file':filename,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
        with ThreadPoolExecutor(max_workers=3) as pool:
            files = list(pool.map(fetch, filenames))
        manifest.append({'repository':repo,'revision':revision,'path':str(MODELS/directory),
                         'license':'Apache-2.0','files':files})
        (MODELS/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')


if __name__ == '__main__':
    main()
