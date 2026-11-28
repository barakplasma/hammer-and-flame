#!/usr/bin/env python3
"""Import generated images from an explicit job manifest; preserve source provenance."""
import hashlib, json, pathlib, urllib.request, urllib.parse, io
from PIL import Image
root = pathlib.Path(__file__).resolve().parents[1]
out = root / 'assets' / 'webtoon'
out.mkdir(parents=True, exist_ok=True)
manifest_path = out / 'manifest.json'
manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
jobs = json.loads((root / 'scripts' / 'webtoon-image-jobs.json').read_text())
for key, job in jobs.items():
    if not key.replace('-', '').isalnum():
        raise ValueError(key)
    if key in manifest and (out / (key+'.webp')).exists():
        if hashlib.sha256((out / (key+'.webp')).read_bytes()).hexdigest() == manifest[key]['sha256']:
            continue
    assert urllib.parse.urlparse(job['url']).hostname == 'replicate.delivery'
    req = urllib.request.Request(job['url'], headers={'User-Agent':'Hammer-and-Flame-art-import/1.0'})
    with urllib.request.urlopen(req, timeout=60) as r:
        assert urllib.parse.urlparse(r.url).hostname == 'replicate.delivery'
        payload = r.read(30_000_001)
    assert len(payload) <= 30_000_000
    im = Image.open(io.BytesIO(payload))
    im.load()
    assert im.height > im.width, (key, im.size)
    im = im.convert('RGB')
    im.thumbnail((1080, 1920), Image.Resampling.LANCZOS)
    path = out / (key+'.webp')
    im.save(path, 'WEBP', quality=85, method=6)
    metadata = {k:v for k,v in job.items() if k != 'url'}
    manifest[key] = {**metadata, 'width':im.width, 'height':im.height,
                     'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
    print(key, im.size, path.stat().st_size)
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
(out/'manifest.js').write_text('window.WEBTOON_ART='+json.dumps(manifest, ensure_ascii=False)+';\n')
