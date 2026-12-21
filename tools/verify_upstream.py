"""Verify selected upstream snapshots against recorded Git object digests, offline."""
import hashlib,json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'third_party'
m=json.loads((p/'UPSTREAM.json').read_text())
for s in m['sources']:
    d=p/s['directory']
    actual={str(f.relative_to(d)) for f in d.rglob('*') if f.is_file()}
    assert actual==set(s['files']), f"unexpected or missing files: {actual^set(s['files'])}"
    for rel,h in s['files'].items():
        b=(d/rel).read_bytes()
        assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h,rel
    print(f"PASS {s['repository']} @{s['commit'][:12]}: {len(actual)} exact Git blobs")
