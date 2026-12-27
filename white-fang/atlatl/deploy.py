import os,sys,subprocess as sp,tempfile,time,urllib.request as web,re,ast,shutil,hashlib
from pathlib import Path
unit='pony-white-fang-perspectives.service'
here=Path(__file__).resolve().parent
base=Path.home()/'PONY-Foundation'
root=base/'perspectives'/'ATLATL-R001'
def check(ok,msg):
    if not ok: raise RuntimeError(msg)
def service(*args):
    return sp.check_output(['systemctl','--user',*args,unit],text=True,timeout=45).strip()
def livefile():
    pid=service('show','-p','MainPID','--value')
    env=Path('/proc',pid,'environ').read_bytes().split(b'\0')
    paths=[Path(os.fsdecode(v.partition(b'=')[2])) for v in env if v.startswith(b'PONY_ORIGINAL_GATEWAY=')]
    check(len(paths)==1,'Expected one PONY_ORIGINAL_GATEWAY in White Fang service')
    target=paths[0]
    check(target.is_file() and target.resolve()==target and base.resolve() in target.parents,'Unexpected gateway location')
    return target
def patch(old,folder):
    src=old.decode()
    tree=ast.parse(src)
    check(any(isinstance(n,ast.ClassDef) and n.name=='H' for n in tree.body),'Missing original H handler')
    check('wf-nav' in src and '_atlas_root' not in src,'Gateway layout changed or already mounted')
    hook=(here/'mount.py').read_text().replace('__ATLAS_ROOT__',repr(str(folder)))
    src+='\n'+hook+'\n'
    compile(src,'updated-gateway','exec')
    return src.encode()
def put(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as tmp:tmp.write(data)
    shutil.copymode(path,tmp.name)
    os.replace(tmp.name,path)
def read(p):
    with web.build_opener(web.ProxyHandler({})).open('http://127.0.0.1:8787'+p,timeout=9) as r:return r.read()
def wait():
    for _ in range(30):
        try:return read('/')
        except OSError:time.sleep(.5)
    raise RuntimeError('White Fang did not return')
def verify(folder,prior):
    for i in range(1,13):
        f=f'{i:02}.html'
        check(read('/atlatl/'+f)==(folder/f).read_bytes(),'Poster mismatch '+f)
    row=(folder/'row.inc').read_bytes()
    for path,html in prior.items():
        after=read(path)
        check(after.count(row)==1,'Missing or repeated row '+path)
        def routes(b):return re.findall(rb'<(?:script|link|a)\b[^>]*(?:src|href)="([^"]+)"',b)
        check(routes(html)==routes(after.replace(row,b'')),'Existing links changed '+path)
def install():
    target=livefile()
    old=target.read_bytes()
    if b'_atlas_root' in old:
        check((root/'installed').exists() and old==(root/'installed').read_bytes(),'Another gallery revision is mounted')
        verify(root/'site',{})
        print('ATLATL R001 already installed');return
    prior={}
    for p in ['/','/rag','/beacons','/bifocal','/balance','/oscillator','/perspective']:
        try:page=read(p)
        except OSError:
            print('Already unavailable, skipped:',p);continue
        check(b'wf-nav' in page,'Unrecognized header at '+p)
        prior[p]=page
    check('/' in prior,'Missing White Fang root')
    changed=patch(old,root/'site')
    check(not root.exists(),'Existing ATLATL-R001 backup, inspect before continuing')
    root.mkdir(parents=True)
    shutil.copytree(here/'site',root/'site')
    (root/'original').write_bytes(old)
    (root/'installed').write_bytes(changed)
    (root/'target').write_text(str(target))
    shutil.copy2(here/'deploy.py',root/'deploy.py')
    check(target.read_bytes()==old,'Gateway changed during staging')
    try:
        put(target,changed)
        service('restart');wait()
        verify(root/'site',prior)
    except BaseException:
        if target.read_bytes()==changed:
            put(target,old)
            root.rename(root.with_name(root.name+'-failed-'+str(time.time_ns())))
            service('restart');wait()
            print('Restored original gateway')
        raise
    print('Verified 12 posters and',len(prior),'existing routes. Backup:',root)
def undo():
    target=Path((root/'target').read_text())
    check(target.read_bytes()==(root/'installed').read_bytes(),'Gateway changed since installation. Preserving subsequent edits.')
    put(target,(root/'original').read_bytes())
    root.rename(root.with_name(root.name+'-removed-'+str(time.time_ns())))
    service('restart');wait()
    print('Original gateway restored')
if __name__=='__main__':
    if sys.argv[1:]==['undo']:undo()
    else:install()
