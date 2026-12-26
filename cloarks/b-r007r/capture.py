"""Read the existing Gram relay, without initiating an RTSP session."""
import io,time,urllib.request as u
from PIL import Image
class Direct(u.HTTPRedirectHandler):
    def redirect_request(self,*args): return None
get=u.build_opener(u.ProxyHandler({}),Direct()).open
origin='http://127.0.0.1:18787'
def grab(report):
    ports=[18941,18942]
    try:
        with get(origin+'/rag-instrument.js',timeout=2) as r:
            js=r.read(2000000)
        hints=[p for p in ports if ('127.0.0.1:%d/b'%p).encode() in js]
        report['script_ports']=hints
        if len(hints)==1: ports.sort(key=lambda p:p!=hints[0])
    except Exception as e: report['script_error']=type(e).__name__
    stats=report['relays']={}
    def read(p):
        req=u.Request('http://127.0.0.1:%d/b'%p,headers={'Origin':origin})
        with get(req,timeout=2) as r:
            seq=int(r.headers['X-Frame'])
            data=r.read(3000001)
        if len(data)>3000000: raise ValueError('oversize')
        with Image.open(io.BytesIO(data)) as im:
            if im.format!='JPEG' or im.size!=(960,540): raise ValueError('unexpected JPEG')
            im.verify()
        return seq,data
    best=[]
    for p in ports:
        rec=stats[str(p)]={'seq':[]}
        deadline=time.monotonic()+4
        frames=[]
        while time.monotonic()<deadline and len(frames)<9:
            try:
                seq,data=read(p)
                if frames and seq<frames[-1][0]:
                    rec['reset']=True
                    break
                if not frames or seq>frames[-1][0]:
                    frames.append((seq,data))
                    rec['seq'].append(seq)
            except Exception as e:
                rec['error']=getattr(e,'code',type(e).__name__)
                if not frames:break
            time.sleep(.14)
        if len(frames)>len(best):
            best=frames
            report['selected_port']=p
        if len(best)>=3:break
    return b''.join(f'{s} {len(b)} -1\n'.encode()+b for s,b in best)
