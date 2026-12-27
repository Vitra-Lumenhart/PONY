"""Replace only known R001 static pages. No gateway or runtime changes."""
from pathlib import Path
import hashlib, tempfile, shutil, os, sys, fcntl
root=Path.home()/'PONY-Foundation/perspectives/ATLATL-R001'
names=[f'{i:02}.html' for i in range(1,13)]
original=['354a65be80aebcbf7ac22fba41c9eb7a601786f1e12d3af36cbb95bf3fc550cc', '5e6e7ca2a9b616cfd7c2838392fd6f51bcf3c5a09e502bc2ea11f88e34334161', '7fda46c10c1127d9ffa722eb5a9371ea4668fcc990b57dd2a3c12457f83c883e', 'c3a7708f0ff5cf0de5da9b6fdeb6ff8d9c9dec3113c9b2f6142d3df64bfe1ba9', 'b83d973c00d0e6e3ceaddb1809087f75902d2e4e91c4be3ae6b7d779e93d05ef', '7475b2be3c568784a48c3e1dfa0ea8283fd00fc7409a2eadebc63d09bffcabf1', '642171aad11f11ae54039ed2acec000d2c067fa32f76285a4623940bded0d6bb', '84bc393a1990b3e2cf9eb7d7fc9f4e519b81e272d09b3284bf51b134961726cc', 'b0c09fc2ab5c3994d40085b9aa6d3d8bc9ceb39a6b69c055e6336c4cba1b8624', 'c8b0d47e969d58cc4b7d2b645559999bfe77cded05dff0215ffdf8a6e28ca84a', 'b31161aa5ad4990071df2505c2d9b810aa24fcb6e82936e78be4df68d8054a27', 'd652f95d5f813ee8fc856d92d02482e8441bb25d96ad6086500a49e90bc243e5']
def digest(data):return hashlib.sha256(data).hexdigest()
def check(ok,reason):
    if not ok: raise RuntimeError(reason)
def put(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as t:
        t.write(data)
    shutil.copymode(path,t.name)
    os.replace(t.name,path)
def refresh(root,source,undo=False):
    site=root/'site'
    check(site.is_dir() and site.resolve()==site,'Expected an existing R001 installation')
    with (root/'installed').open('rb') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        prior={}
        after={}
        for name,known in zip(names,original):
            page=site/name
            check(not page.is_symlink(),name+' is linked')
            prior[name]=page.read_bytes()
            after[name]=(source/name).read_bytes()
            check(b'class="arc"' in after[name],name+' missing Vitra question')
            check(prior[name]==after[name] or digest(prior[name])==known,name+' differs locally. No changes made.')
        if undo:
            backup=root/'before-vitra-r002'
            after={name:(backup/name).read_bytes() for name in names}
            check([digest(after[n]) for n in names]==original,'Original backup mismatch')
        if prior==after:
            print('All 12 pages already match.');return
        if not undo:
            backup=root/'before-vitra-r002'
            if not backup.exists():
                check([digest(prior[n]) for n in names]==original,'Incomplete original set')
                tmp=Path(tempfile.mkdtemp(dir=root))
                for name,data in prior.items():(tmp/name).write_bytes(data)
                tmp.rename(backup)
            check([(digest((backup/n).read_bytes())) for n in names]==original,'Backup mismatch')
        done=[]
        try:
            for name,data in after.items():
                check((site/name).read_bytes()==prior[name],'Concurrent page change')
                put(site/name,data)
                done.append(name)
            check(all((site/n).read_bytes()==after[n] for n in names),'Readback failed')
        except BaseException:
            for n in done:
                if (site/n).read_bytes()==after[n]:put(site/n,prior[n])
            raise
        print('Verified 12 static pages. Reload White Fang.')
if __name__=='__main__':refresh(root,Path('site'),sys.argv[1:]==['undo'])
