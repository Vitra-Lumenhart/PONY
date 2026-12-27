"""Install on the existing White Fang gateway without replacing the skin or scene."""
import ast,json,os,sys,subprocess as sp,time,tempfile,shutil,urllib.request
from pathlib import Path
unit='pony-white-fang-perspectives.service'
def ctl(*args):
    return sp.check_output(['systemctl','--user',*args],text=True).strip()
def patch(src,page):
    tag='            ## White Fang POV'
    start='            # Acoustic bench\n'
    if start in src:
        src=src[:src.index(start)]+src[src.index(tag):]
    if src.count(tag)!=1 or src.count('POV=Path(')!=1:raise ValueError('Unsupported White Fang gateway')
    if "'/acoustic'" not in src:
        src=src.replace('POV=Path(',"NAV=tuple(NAV)+(('/acoustic','Acoustic bench'),)\nPOV=Path(")
    src=src.replace(tag,Path('routes').read_text()+tag)
    compile(src,'gateway','exec')
    a,b='<!-- Echo start -->','<!-- Echo end -->'
    if a in page:page=page[:page.index(a)]+page[page.index(b)+len(b):]
    if '<article' not in page:raise ValueError('POV layout changed')
    i=page.index('<article')
    return src,page[:i]+a+Path('strip.html').read_text()+b+page[i:]
def get(path):
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open('http://127.0.0.1:8787/'+path,timeout=5) as r:return r.read()
def install():
    proc=Path('/proc')/ctl('show',unit,'-p','MainPID','--value')
    env=dict(i.split('=',1) for i in (proc/'environ').read_text().split('\0') if '=' in i)
    path=env.get('PONY_ORIGINAL_GATEWAY') or next(i for i in (proc/'cmdline').read_text().split('\0') if i.endswith('.py'))
    server=Path(path).resolve()
    src=server.read_text()
    d=Path(ast.literal_eval(next(l[9:-1] for l in src.splitlines() if l.startswith('POV=Path('))))
    if get('perspective.js')!=(d/'perspective.js').read_bytes():raise ValueError('Gateway mismatch')
    page=d/'perspective.html'
    src2,page2=patch(src,page.read_text())
    receiver=d.parent/'ribbon'/'observe.py'
    files={server:src2,page:page2,d/'acoustic.html':Path('acoustic.html').read_text(),
           receiver:receiver.read_text().replace("r['cm']<=280","r['cm']<=400")}
    backup=Path(tempfile.mkdtemp(prefix='before-acoustics-',dir=d))
    print('Backup',backup)
    for p in files:
        if p.exists():shutil.copy2(p,backup/p.name)
    def put(p,text):
        tmp=p.with_name(p.name+'.acoustic-new')
        tmp.write_text(text)
        if p.exists():shutil.copymode(p,tmp)
        tmp.replace(p)
    try:
        for p,s in files.items():put(p,s)
        ctl('restart',unit)
        for _ in range(20):
            try:
                if b'echoStrip' in get('perspective') and b'Acoustic bench' in get('acoustic') and 'live' in json.loads(get('v1/head')):break
            except Exception:pass
            time.sleep(.6)
        else:raise RuntimeError('Gateway route check failed')
    except BaseException:
        for p in files:
            old=backup/p.name
            if old.exists():put(p,old.read_text())
            else:p.unlink(missing_ok=True)
        ctl('restart',unit)
        raise
    print('POV, acoustic bench and head API verified')
if __name__=='__main__':install()
