"""Refresh an existing Echo gateway in place. No device or service changes."""
from pathlib import Path
import ast, os, shutil, tempfile, urllib.request
from subprocess import check_output

HERE = Path(__file__).resolve().parent
def read(name):
    return (HERE/name).read_text()

def replace_between(text, start, end, body):
    if text.count(start)!=1:
        raise ValueError('Expected one '+start)
    i=text.index(start)
    j=text.index(end,i+len(start))
    return text[:i]+body+text[j:]

def patch(page, js):
    page=replace_between(page,'<!-- Echo start -->','<!-- Echo end -->',
                         '<!-- Echo start -->'+read('strip.html'))
    js=replace_between(js,' function camera(q,k){',' function clear(){',read('camera.js'))
    js=replace_between(js,' setInterval(()=>{if(Date.now()-arrived>5500)',' return q=>',""" setInterval(()=>{if(Date.now()-arrived>5500){
    clear();say('sonboard','Blender updates paused')
  }
  for(const k of 'AB')if(cams[k] && Date.now()-cams[k].t>5000)holdFrame(k)
 },1000);
""")
    js=js.replace("catch{say('sy'+k,'Image unavailable')}","catch{holdFrame(k)}")
    return page,js

def gateway():
    pid=check_output(['systemctl','--user','show','pony-white-fang-perspectives.service',
                      '-p','MainPID','--value'],text=True).strip()
    proc=Path('/proc')/pid
    env=dict(s.split('=',1) for s in (proc/'environ').read_text().split(chr(0)) if '=' in s)
    server=env.get('PONY_ORIGINAL_GATEWAY') or next(s for s in (proc/'cmdline').read_text().split(chr(0)) if s.endswith('.py'))
    return Path(ast.literal_eval(next(s[9:-1] for s in Path(server).read_text().splitlines() if s.startswith('POV=Path('))))

def apply(d, get):
    page,js=patch((d/'perspective.html').read_text(),(d/'perspective.js').read_text())
    changes={'perspective.js':js,'perspective.html':page,'acoustic.html':read('acoustic.html')}
    if get('perspective.js')!=(d/'perspective.js').read_bytes():
        raise ValueError('Gateway source mismatch')
    backup=Path(tempfile.mkdtemp(prefix='before-display-',dir=d))
    print('Backup',backup)
    for name in changes:
        shutil.copy2(d/name,backup/name)
    def put(name,data):
        with tempfile.NamedTemporaryFile(dir=d,delete=False) as tmp:
            tmp.write(data)
        shutil.copymode(backup/name,tmp.name)
        os.replace(tmp.name,d/name)
    try:
        for name,s in changes.items():
            put(name,s.encode())
        for route,marker in [('perspective.js',b'function holdFrame'),('perspective',b'echo-layout'),('acoustic',b'beamRange')]:
            if marker not in get(route):
                raise RuntimeError(route+' did not update')
    except BaseException:
        for name in changes:
            put(name,(backup/name).read_bytes())
        raise
    print('Verified POV, camera hold and acoustic page')

if __name__=='__main__':
    client=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    def get(route):
        with client.open('http://127.0.0.1:8787/'+route,timeout=6) as r:
            return r.read()
    apply(gateway(),get)
