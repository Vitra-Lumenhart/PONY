# Runs over SSH on the gateway host. No camera commands.
import json, time, hashlib, sys, urllib.request
get=urllib.request.build_opener(urllib.request.ProxyHandler({})).open
def read(path):
    with get("http://127.0.0.1:8772/"+path+"/B",timeout=2) as r:
        return r.read(8000000)
def status():
    return json.loads(read("stream"))
seen=set()
deadline=time.monotonic()+15
last=-1
error='no stable fresh samples'
while time.monotonic()<deadline and len(seen)<9:
    try:
        before=status()['source_seq']
        data=read('frame')
        meta=status()
        seq=int(meta['source_seq'])
        age=time.monotonic()-float(meta['arrival_s'])
        key=hashlib.sha256(data).digest()
        if before==meta['source_seq'] and seq>last and key not in seen and 0<=age<2:
            print(seq,len(data),round(age,4),flush=True)
            sys.stdout.buffer.write(data)
            sys.stdout.buffer.flush()
            seen.add(key)
            last=seq
    except Exception as exc:
        error=type(exc).__name__
    time.sleep(.12)
if len(seen)<3: sys.exit(error)
