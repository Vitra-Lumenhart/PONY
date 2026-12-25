"""Topgro observer for the existing optics gateway. No camera writes."""
import collections, hashlib, io, ipaddress, json, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import urlopen
import numpy as np
from PIL import Image

def dots(data):
    with Image.open(io.BytesIO(data)) as im:
        im = im.convert("RGB")
    r,g,b = np.asarray(im,dtype=np.int16).transpose(2,0,1)
    masks = dict(R=(r>155)&(g*10<4*r)&(r>b+60),
                 A=(r>155)&(g*10>=4*r)&(g<=r)&(g>b+35),
                 G=(g>145)&(g>r+35)&(g>b+35))
    result = {}
    for name,mask in masks.items():
        y,x = np.nonzero(mask)
        if len(y)>30000:
            result[name] = None  # excessive colored area
            continue
        pixels=set(zip(x.tolist(),y.tolist()))
        hits=[]
        while pixels:
            group=[pixels.pop()]
            for i,j in group:
                for p in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                    if p in pixels:
                        pixels.remove(p)
                        group.append(p)
            if 2<=len(group)<=500:
                u,v=zip(*group)
                if max(max(u)-min(u),max(v)-min(v))<=32:
                    hits.append([round(sum(u)/len(u),1),round(sum(v)/len(v),1),len(u)])
        result[name]=sorted(hits,key=lambda p:-p[2])[:16]
    return dict(size=im.size,candidates=result)

history=collections.deque(maxlen=3)
lock=threading.Lock()
base='http://127.0.0.1:8772'
def read(path):
    with urlopen(base+path,timeout=2) as response:
        return response.read(8000000)

def sample():
    before=json.loads(read('/stream/A'))
    raw=read('/frame/A')
    after=json.loads(read('/stream/A'))
    seq=int(after['source_seq'])
    t=float(after['arrival_s'])
    if before['source_seq']!=after['source_seq'] or not 0<=time.monotonic()-t<3:
        return
    digest=hashlib.sha256(raw).digest()
    with lock:
        if history and (seq<history[-1][0]['seq'] or t-history[-1][0]['arrival']>3):
            history.clear()
        if history and (seq<=history[-1][0]['seq'] or t<=history[-1][0]['arrival']):
            return
        if any(h==digest for _,h in history):
            return
    frame=dict(seq=seq,arrival=t,**dots(raw))
    with lock:
        history.append((frame,digest))

def run():
    while True:
        try:
            sample()
        except Exception as exc:
            print(type(exc).__name__,str(exc)[:120],flush=True)
            time.sleep(1)
        time.sleep(.08)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path!='/rag/A.json':
            return self.send_error(404)
        with lock:
            frames=[f for f,_ in history]
        ready=len(frames)==3 and time.monotonic()-frames[0]['arrival']<4
        out=json.dumps(dict(camera='A',ready=ready,frames=frames if ready else [])).encode()
        self.send_response(200 if ready else 503)
        self.send_header('Content-Type','application/json')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(out)))
        self.end_headers()
        self.wfile.write(out)

if __name__=='__main__':
    addr=ipaddress.IPv4Address(sys.argv[1])
    assert addr.is_private and not addr.is_unspecified
    server=ThreadingHTTPServer((str(addr),8793),Handler)
    threading.Thread(target=run,daemon=True).start()
    server.serve_forever()
