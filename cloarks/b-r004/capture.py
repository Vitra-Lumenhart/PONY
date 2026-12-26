# Read-only B route check on Topgro. No redirects, credentials or proxy.
import hashlib,json,sys,time,urllib.request,urllib.error
class Direct(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None
get=urllib.request.build_opener(urllib.request.ProxyHandler({}),Direct()).open
log={'routes':{},'frames':[]}
deadline=time.monotonic()+20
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
                msg=json.loads(e.read(1024)).get('error')
                if isinstance(msg,str) and msg.replace('_','').isalnum(): item['error']=msg[:60]
            except Exception: pass
    except Exception as e: count(type(e).__name__)
seen=set()
for port in (8772,8787):
    for path in ('/frame/B','/frame/B.jpg','/snapshot/B.jpg'):
        for attempt in range(45):
            before=read(port,'/stream/B')
            data=read(port,path)
            if not data:
                if attempt==0 or time.monotonic()>deadline: break
                time.sleep(.2)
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
