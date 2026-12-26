# Read-only B route check on Topgro. No redirects, credentials or proxy.
import hashlib,json,sys,time,urllib.request,urllib.error
class Direct(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None
get=urllib.request.build_opener(urllib.request.ProxyHandler({}),Direct()).open
log={'routes':{},'frames':[]}
deadline=time.monotonic()+20
import re,subprocess
local='--gram' in sys.argv
ports=(18787,) if local else (8787,8772)
errors=r'stale_or_missing_frame|stale|missing|offline|timeout|timed out|refused|unreachable|no route|unauthorized|forbidden|failed|closed|broken pipe|invalid data|no frames|connection reset|not found|no such file|decoder|rtsp|hevc|permission denied|503|401|404|connection lost'
def tags(s):
    return sorted(set(re.findall(errors,s.lower())))[:20]
if not local:
    def run(*a):
        try:
            p=subprocess.run(a,capture_output=True,timeout=2)
            return p.stdout.decode(errors='replace') if not p.returncode else ''
        except Exception:return ''
    log['units']={}
    for scope in ('--user','--system'):
        rows=run('systemctl',scope,'list-units','--all','--no-legend','--plain','--type=service','--no-pager')
        for line in rows.splitlines():
            cols=line.split()
            if len(cols)<4 or not re.search('optic|cloark|white.?fang|acquisition|camera|rag-|rtsp',cols[0],re.I):continue
            unit=cols[0]
            log['units'][scope+' '+unit]=cols[1:4]
    log['journal']={}
    for name in list(log['units'])[:4]:
        scope,unit=name.split()
        lines=run('journalctl',scope,'-u',unit,'--since','-15min','-n','100','-o','cat','--no-pager').splitlines()
        log['journal'][name]={'lines':len(lines),'signals':tags(' '.join(lines))}
    deadline=time.monotonic()+16
for port in ports:
    try:
        with get('http://127.0.0.1:%d/rag'%port,timeout=1.5) as page:
            html=page.read(600000).decode(errors='replace')
            log[str(port)+'/rag']={'status':page.status,'mentions_B': '728ba0' in html,
              'templates':sorted(set(re.findall(r'/(?:api/)?(?:stream|frame|snapshot|image|video|mjpeg|rag|camera|feed)[a-zA-Z0-9_./$\-{}]{0,52}',html)))[:30]}
    except Exception as e:log[str(port)+'/rag']=getattr(e,'code',type(e).__name__)

def read(port,path):
    if time.monotonic()>deadline: return None
    route=str(port)+path
    item=log['routes'].setdefault(route,{'results':{}})
    def count(code):
        k=str(code)
        item['results'][k]=item['results'].get(k,0)+1
    try:
        with get('http://127.0.0.1:'+route,timeout=1.2) as r:
            count(r.status)
            item['type']=r.headers.get_content_type()
            if path=='/stream/B':
                obj=json.loads(r.read(65536))
                item['fields']=list(obj)[:25]
                return int(obj['source_seq']),float(obj['arrival_s'])
            buf=r.read(8000001)
            if len(buf)<=8000000 and buf.startswith((b'\xff\xd8',b'\x89PNG')):
                return buf
            item['image']='unsupported or too large'
    except urllib.error.HTTPError as e:
        count(e.code)
        with e:
            try:
                raw=e.read(8192).decode(errors='replace')
                item['signals']=tags(raw)
                obj=json.loads(raw)
                if isinstance(obj,dict):
                    item['fields']=[k for k in obj if re.fullmatch('[a-zA-Z_]{1,32}',k)][:24]
                    item['stats']={k:v for k,v in obj.items() if k in ('age_s','age','source_seq','online','ok','fresh','fps','stale','running') and isinstance(v,(bool,int,float))}
            except Exception: pass
    except Exception as e: count(type(e).__name__)
seen=set()
for port in ports:
    for path in ('/frame/B',):
        for attempt in range(45):
            before=read(port,'/stream/B')
            data=read(port,path)
            if not data:
                if (not seen and attempt>=3) or time.monotonic()>deadline: break
                time.sleep(.45)
                continue
            after=read(port,'/stream/B')
            key=hashlib.sha256(data).digest()
            if key not in seen:
                seen.add(key)
                n=len(seen)
                info={'ordinal':n,'route':str(port)+path}
                if before and before==after:
                    age=time.monotonic()-after[1]
                    if 0<=age<2: info.update(source_seq=after[0],age=round(age,4))
                log['frames'].append(info)
                print(n,len(data),info.get('age',-1),flush=True)
                sys.stdout.buffer.write(data)
                sys.stdout.buffer.flush()
                if n==9: break
            time.sleep(.15)
        if seen: break
    if seen: break
print('B_REPORT '+json.dumps(log),file=sys.stderr)
