"""Read-only staging inventory. Run against an installed tree or a release checkout."""
import argparse,hashlib,json
from pathlib import Path

def inventory(role,root):
    targets=json.loads(Path(__file__).with_name('targets.json').read_text())
    paths=[]
    for name in targets[role]:
        paths.extend(targets[name[1:]] if name.startswith('@') else [name])
    return {name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in paths}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('role')
    p.add_argument('root',type=Path)
    p.add_argument('--compare',type=Path)
    a=p.parse_args()
    result=dict(role=a.role,files=inventory(a.role,a.root))
    print(json.dumps(result,indent=2))
    if a.compare and json.loads(a.compare.read_text())!=result:
        raise SystemExit('Content mismatch')
