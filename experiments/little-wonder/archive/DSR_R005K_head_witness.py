#!/usr/bin/env python3
"""R005K: same adjoint page, local camera and optional IIO optical witness, RAM-only.
No actuator commands; no image transmission; independent onboard camera only.
"""
import argparse, html, json, math, os, re, selectors, subprocess, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from urllib.request import build_opener, ProxyHandler, Request
from urllib.error import HTTPError

UPSTREAM = 'http://127.0.0.1:8772'
PORT = 8781
LOCK = threading.Lock()
STATE = {'lease': 0., 'fields': {}, 'witness': None, 'connection': 'PAGE_NOT_VISIBLE'}
PROXY = build_opener(ProxyHandler({}))
REMOTE = r'''
import glob, json, math, pathlib, re, time, ast
P = pathlib.Path
def read(p):
    try: return p.read_text().strip()
    except (OSError, UnicodeError): return None
def value(p):
    try:
        v = float(read(p))
        return v if math.isfinite(v) else None
    except (TypeError, ValueError): return None
def inventory():
    home=P.home()
    files=[home/'pony/native/R027/optical.py',home/'pony/commissioning/R027A1/articulate.py']
    interfaces={}
    for f in files:
        try:
            tree=ast.parse(f.read_text())
            interfaces[f.name]={'imports':sorted({a.name for n in ast.walk(tree) if isinstance(n,ast.Import) for a in n.names}|{n.module or '' for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)}),
              'functions':[n.name for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))],
              'motion_lines':[f'{i}: {line.strip()[:180]}' for i,line in enumerate(f.read_text().splitlines(),1) if re.search(r'Pidog\(|head_move|legs_move|leg_init_angles|head_init_angles|head_current_angles|leg_current_angles|set_.*offset|imu_thread|body_stop|head_stop',line)][:28],
              'calls':sorted({n.func.attr for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and re.search('light|adc|servo|move|imu|read|camera|angle|pose',n.func.attr,re.I)})}
        except (OSError,SyntaxError): pass
    return {'i2c_bound':[{'device':p.name,'name':read(p/'name')} for p in P('/sys/bus/i2c/devices').glob('*') if (p/'name').exists()],
       'video_nodes':[p.name for p in P('/sys/class/video4linux').glob('video*')],
       'interfaces':interfaces}
def sample():
    out=[]
    for d in sorted(P('/sys/bus/iio/devices').glob('iio:device*')):
        for p in sorted(d.glob('in_*')):
            # Only sensors explicitly describing optical intensity or illuminance.
            if not re.fullmatch(r'in_(?:illuminance|intensity)(?:_[a-zA-Z0-9]+)*_(?:input|raw)',p.name): continue
            v=value(p)
            if v is None: continue
            prefix=p.name.rsplit('_',1)[0]
            scale=value(d/(prefix+'_scale'))
            offset=value(d/(prefix+'_offset'))
            unit='lux' if 'illuminance' in prefix and p.name.endswith('_input') else ('raw counts' if p.name.endswith('_raw') else 'driver units')
            out.append({'id':d.name+'/'+p.name,'name':read(d/'name') or d.name,'value':v,'unit':unit,'scale':scale,'offset':offset})
    return out
def field(y, meta):
    import numpy as np
    assert y.shape==(120,160)
    grid=y.astype(np.float32).reshape(6,20,8,20).mean(axis=(1,3))
    med=float(np.median(grid)); excess=np.maximum(grid-med-8.0,0)
    total=float(excess.sum())
    direction=None
    if total>0 and float(grid.max()-grid.min())>=16:
        yy,xx=np.indices(grid.shape)
        direction=[float(((xx+.5)*excess).sum()/total/8),
                   float(((yy+.5)*excess).sum()/total/6)]
    def scalar(k, cast=float):
        try:
            x=cast(meta[k])
            return x if math.isfinite(x) else None
        except (KeyError,ValueError,OverflowError,TypeError):return None
    return {'grid':grid.round(2).tolist(),'median_y':round(med,2),
        'p95_y':round(float(np.percentile(y,95)),2),'direction_uv':direction,
        'exposure_us':scalar('ExposureTime',int),'analog_gain':scalar('AnalogueGain'),
        'digital_gain':scalar('DigitalGain'),'sensor_timestamp_ns':scalar('SensorTimestamp',int),
        'units':'processed Y code; not lux','width':160,'height':120}
info=inventory()
cam=None; camera_state='NOT_DISCOVERED'
try:
    from picamera2 import Picamera2
    available=Picamera2.global_camera_info()
    info['libcamera_cameras']=[{k:str(v) for k,v in x.items()} for x in available]
    if len(available)==1:
        # libcamera exclusively arbitrates camera access. Do not kill any owner.
        cam=Picamera2()
        cfg=cam.create_video_configuration(main={'size':(160,120),'format':'YUV420'},
              controls={'FrameDurationLimits':(200000,200000)},buffer_count=3,queue=False,raw=None,display=None)
        cam.configure(cfg);cam.start();camera_state='CAMERA_WARMING'
    elif len(available)>1:camera_state='MULTIPLE_CAMERAS_UNRESOLVED'
    else:camera_state='NO_LIBCAMERA_CAMERA'
except Exception as e:
    camera_state='CAMERA_INIT_'+type(e).__name__
    info['camera_error']=str(e)[:180]
    if cam is not None:
        try:cam.close()
        except Exception:pass
        cam=None
try:
    for n in range(110):
        a=sample(); optical=None
        if cam is not None:
            try:
                req=cam.capture_request()
                try:
                    image=req.make_array('main')[:120,:160]
                    meta=req.get_metadata()
                    optical=field(image,meta)
                finally:req.release()
                camera_state='CAMERA_Y_FIELD'
            except Exception as e:
                camera_state='CAMERA_SAMPLE_'+type(e).__name__
        print(json.dumps({'schema':'pony.light.witness.v1','seq':n,'sample_unix':time.time(),
            'status':'OPTICAL_CHANNELS_PRESENT' if a else 'NO_EXPOSED_IIO_OPTICAL_CHANNEL',
            'camera_status':camera_state,'optical':optical,
            'channels':a,'inventory':info if n==0 else None},allow_nan=False),flush=True)
        time.sleep(1)
finally:
    if cam is not None:
        try:cam.stop()
        finally:cam.close()
'''
def live():
    with LOCK: return time.monotonic()-STATE['lease']<5

def summarize(d):
    out=[]
    for s in d.get('sources',[])[:8]:
        try:
            x,y,b,c,a=map(float,(s['x'],s['y'],s['brightness'],s['clip'],s['area_cells']))
            if not all(math.isfinite(v) for v in (x,y,b,c,a)) or not (0<=x<=2304 and 0<=y<=1296 and 0<=c<=1 and a>0): continue
            out.append({'id':str(s.get('id','?'))[:12],'x':x,'y':y,'brightness':b,'clip':c,'area':a,
                        'rgb':s.get('rgb',[]),'box':s.get('box',[])})
        except (ValueError,TypeError,KeyError): continue
    return {'seq':d.get('seq'),'age_s':d.get('age_s'),'scene':d.get('scene',{}),'sources':out}

def worker():
    last_inventory=None
    while True:
        if not live():
            with LOCK: STATE['connection']='PAGE_NOT_VISIBLE'
            time.sleep(.4); continue
        p=None
        try:
            with LOCK: STATE['connection']='CONNECTING_PONY'
            p=subprocess.Popen(['ssh','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
               '-o','ConnectTimeout=5','-o','ServerAliveInterval=3','-o','ServerAliveCountMax=2',
               'pony','/usr/bin/python3 -u -'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
            p.stdin.write(REMOTE.encode());p.stdin.close()
            sel=selectors.DefaultSelector();sel.register(p.stdout,selectors.EVENT_READ)
            buf=b'';start=time.monotonic()
            while live() and time.monotonic()-start<135:
                if not sel.select(.5):
                    if p.poll() is not None:break
                    continue
                chunk=os.read(p.stdout.fileno(),65536)
                if not chunk:break
                buf+=chunk
                if len(buf)>262144:raise ValueError('oversize')
                while b'\n' in buf:
                    line,buf=buf.split(b'\n',1)
                    d=json.loads(line)
                    if d.get('schema')!='pony.light.witness.v1':raise ValueError('schema')
                    with LOCK:
                        prior=STATE['witness'] or {}
                        if not d.get('inventory'):d['inventory']=prior.get('inventory')
                        STATE.update(witness=d,witness_at=time.monotonic(),connection='PONY_ONLINE')
                    if d.get('seq')==0:
                        report=json.dumps([d['status'],d.get('camera_status'),d.get('inventory')],sort_keys=True)
                        if report!=last_inventory:
                            print('PONY WITNESS:',d['status'],d.get('camera_status'),json.dumps(d.get('inventory')),flush=True)
                            last_inventory=report
            sel.close()
        except (OSError,ValueError,subprocess.SubprocessError) as e:
            print('PONY witness:',type(e).__name__,flush=True)
        finally:
            if p is not None:
                if p.poll() is None:p.terminate()
                try:p.wait(timeout=2)
                except subprocess.TimeoutExpired:p.kill();p.wait()
                p.stdout.close()
            with LOCK:STATE['connection']='RECONNECTING' if live_unlocked() else 'PAGE_NOT_VISIBLE'
        time.sleep(1)
def live_unlocked(): return time.monotonic()-STATE['lease']<5

def snapshot():
    now=time.monotonic()
    with LOCK:
        w=STATE['witness'];age=now-STATE.get('witness_at',-1e9)
        fields={k:dict(v[1],received_age_s=round(now-v[0],2)) for k,v in STATE['fields'].items() if now-v[0]<4}
        return {'connection':STATE['connection'],'witness':w if age<4 else None,'witness_age_s':round(age,2) if age<4 else None,
                'fields':fields,'head':'NOT YET CONNECTED TO VERIFIED ACTUATOR','comparison':'NOT REGISTERED'}

PANEL = r"""
<style>
#lw{margin:18px 0 24px;border:1px solid #465450;border-radius:14px;background:#101d20;color:#e5e7dc;padding:20px;font:14px system-ui;box-sizing:border-box}
#lw h2{font:normal 29px Georgia,serif;margin:0 0 3px;color:#f0eee2}
#lw .lw-kicker{color:#a0b4aa;font:12px monospace;letter-spacing:.09em}
#lw .lw-columns{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:15px}
#lw .lw-col{border-top:1px solid #445752;padding-top:12px;min-width:0}
#lw .lw-plot{width:100%;height:auto;display:block;background:#142427;border-radius:6px}
#lw .lw-small{color:#a0b4aa;font-size:12px;line-height:1.55}
#lw .lw-value{font:24px Georgia,serif;margin:10px 0;color:#f4e5c4}
#lw .lw-rule{height:1px;background:#465450;margin:14px 0}
#lw .lw-c{color:#e2bd76} #lw .lw-g{color:#87cdbd}
#lw details{margin-top:12px} #lw pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:11px;color:#a0b4aa}
@media(max-width:740px){#lw .lw-columns{grid-template-columns:1fr}}
</style>
<section id="lw"><div class="lw-kicker">WHITE FANG / LITTLE WONDER</div><h2>Seeking the light</h2>
<div class="lw-small">External hypothesis and embodied witness. No calibrated comparison until the sensor frames and units agree.</div>
<div class="lw-columns">
<div class="lw-col"><span class="lw-c">Cloarks · outward observation</span>
<svg id="lwsky" class="lw-plot" viewBox="0 0 340 190" role="img" aria-label="Live directional bright-region constellation, in camera coordinates">
<rect x="15" y="23" width="310" height="144" rx="4" fill="none" stroke="#516b65"/>
<path d="M170 23V167M15 95H325" stroke="#52615d" stroke-dasharray="3 6" fill="none"/>
<text x="15" y="15" fill="#91aba0" font-size="10">CAMERA FIELD · IMAGE COORDINATES</text>
<g id="lwstars"></g></svg>
<div class="lw-value" id="lwexternal">Awaiting field</div><div class="lw-small" id="lwexternalnote"></div></div>
<div class="lw-col"><span class="lw-g">PiDog · incoming light</span>
<svg id="lwwitness" class="lw-plot" viewBox="0 0 340 190" role="img" aria-label="Onboard optical measurement constellation">
<path d="M170 27V162M30 95H310" stroke="#516b65" stroke-dasharray="3 6" fill="none"/>
<circle cx="170" cy="95" r="31" fill="none" stroke="#516b65"/>
<circle cx="170" cy="95" r="5" fill="#87cdbd"/>
<g id="lwsamples"></g><text id="lwlegend" x="15" y="15" fill="#91aba0" font-size="10">ONBOARD OPTICAL WITNESS</text></svg>
<div class="lw-value" id="lwlocal">Awaiting PONY</div><div class="lw-small" id="lwlocalnote"></div></div></div>
<div class="lw-rule"></div><div id="lwspoken" aria-live="polite"></div>
<div class="lw-small" id="lwpose"></div><details><summary class="lw-small">Instrument identity and evidence</summary><pre id="lwinventory"></pre></details></section>
<script>
(()=>{const e=id=>document.getElementById(id),ns='http://www.w3.org/2000/svg';
function el(t,a,txt){let n=document.createElementNS(ns,t);for(let [k,v] of Object.entries(a))n.setAttribute(k,v);if(txt!==undefined)n.textContent=txt;return n}
function set(id,t){e(id).textContent=t}
let stopped=false;
async function tick(){
 if(document.hidden)return;
 try{let r=await fetch('/lw/status',{method:'POST',cache:'no-store'});if(!r.ok)throw Error();let d=await r.json();
 let g=e('lwstars');g.replaceChildren();let fields=Object.entries(d.fields),chosen=fields.find(([k,v])=>k==='A')||fields[0];
 if(chosen){let [cam,f]=chosen,s=f.sources||[];
 for(let p of s){let x=15+p.x/2304*310,y=23+p.y/1296*144,rad=Math.min(13,2+Math.sqrt(p.area)*.35);
 g.append(el('circle',{cx:x,cy:y,r:rad,stroke:'#e2bd76','stroke-width':1,fill:p.clip>.2?'none':'#e2bd76','fill-opacity':.42}),el('text',{x:x+rad+3,y:y-3,fill:'#edd7a4','font-size':9},p.id));}
 let p=s[0];set('lwexternal',p?cam+' · '+p.id:'No bright-region hypothesis');
 set('lwexternalnote',p?'Proxy '+p.brightness.toFixed(3)+' · clipped '+Math.round(p.clip*100)+'% · '+p.area+' cells. Region label is frame-local. '+(fields.length===1?'One camera only.':'Both cameras reporting.'):'No qualified bright regions in this observation.');
 }else{set('lwexternal','Field unavailable');set('lwexternalnote','Waiting for the existing adjoint requests.')}
 let w=d.witness,ch=w?.channels||[],g2=e('lwsamples');g2.replaceChildren();
 let o=w?.optical;
 if(o?.grid?.length===6){
  set('lwlegend','HEAD CAMERA · 8 × 6 Y CODE FIELD');
  g2.append(el('rect',{x:15,y:23,width:310,height:144,rx:4,fill:'#142427',stroke:'#516b65'}));
  o.grid.forEach((row,j)=>row.forEach((v,i)=>{
   let x=15+(i+.5)*310/8,y=23+(j+.5)*144/6;
   let c=Math.max(0,Math.min(1,v/255));
   g2.append(el('circle',{cx:x,cy:y,r:2+9*c,fill:'#87cdbd','fill-opacity':.12+.78*c,stroke:'#41645c','stroke-width':.5}));
  }));
  if(o.direction_uv){let [u,v]=o.direction_uv,x=15+310*u,y=23+144*v;
   g2.append(el('circle',{cx:x,cy:y,r:9,stroke:'#e2bd76','stroke-width':1.5,fill:'none'}),el('text',{x:x+11,y:y-8,fill:'#edd7a4','font-size':9},'bright excess'));}
  set('lwlocal','Y′ '+Number(o.median_y).toFixed(1)+' / 255');
  set('lwlocalnote','P95 '+o.p95_y+' · exposure '+(o.exposure_us??'—')+' μs · analogue gain '+(o.analog_gain??'—')+' · '+ch.length+' additional IIO channel(s). Automatic exposure: not irradiance.');
 }else{
  set('lwlegend','SENSOR CHANNELS · NO IMPLIED DIRECTION');
  ch.slice(0,8).forEach((p,i)=>{let a=i*Math.PI*2/Math.min(8,ch.length)-Math.PI/2,x=170+Math.cos(a)*75,y=95+Math.sin(a)*63;
  g2.append(el('line',{x1:170,y1:95,x2:x,y2:y,stroke:'#456e64'}),el('circle',{cx:x,cy:y,r:5,fill:'#87cdbd'}),el('text',{x,y:y+13,'text-anchor':'middle',fill:'#b5dbc9','font-size':10},(i+1)+': '+Number(p.value).toPrecision(3)));});
  set('lwlocal',ch.length?Number(ch[0].value).toPrecision(4)+' '+ch[0].unit:w?'Camera not acquired':d.connection.replaceAll('_',' '));
  set('lwlocalnote',w?(w.camera_status||'unknown')+' · '+ch.length+' IIO channels. No fresh head-camera field.':'No fresh onboard light samples.');
 }
 let bearing=o?.direction_uv;let words=bearing?(bearing[0]<.40?'left':bearing[0]>.60?'right':'near the middle')+(bearing[1]<.40?' and above':bearing[1]>.60?' and below':''):'';
 set('lwspoken',chosen?(o?(bearing?'Through my own camera I see brighter regions '+words+'. I have not yet registered them against Cloarks.':'My own camera sees light, but no distinct brightness gradient is selected.'):ch.length?'My light sensors and Cloarks are both reporting; their relationship is not calibrated.':'Cloarks has a bright-region proposal. I have no verified onboard optical sample.'):'No current external light-field evidence.');
 set('lwpose','Head: '+d.head+' · Cross-instrument registration: '+d.comparison);
 set('lwinventory',JSON.stringify({inventory:w?.inventory||{},additional_optical_channels:ch,head_camera_status:w?.camera_status},null,2));
 }catch(err){set('lwspoken','Instrument connection interrupted.');set('lwlocal','Unavailable');set('lwexternal','Unavailable');e('lwstars').replaceChildren();e('lwsamples').replaceChildren();}}
 let active=false;async function run(){if(active||stopped)return;active=true;try{await tick()}finally{active=false}}
 run();let timer=setInterval(run,1000);document.addEventListener('visibilitychange',run);window.addEventListener('pagehide',()=>{stopped=true;clearInterval(timer)});
})();
</script>
"""
def inject(data):
    s=data.decode('utf-8')
    s=re.sub(r'''href=(['"])/\1''',r'href=\1/triad\1',s,flags=re.I)
    if re.search(r'</header\s*>',s,re.I):return re.sub(r'</header\s*>',lambda m:m.group()+PANEL,s,count=1,flags=re.I).encode()
    return re.sub(r'<body[^>]*>',lambda m:m.group()+PANEL,s,count=1,flags=re.I).encode()
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def local(self):return self.headers.get('Host','') in (f'127.0.0.1:{PORT}',f'localhost:{PORT}')
    def send(self,code,ctype,data):
        self.send_response(code);self.send_header('Content-Type',ctype);self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        try:self.wfile.write(data)
        except (BrokenPipeError,ConnectionResetError):pass
    def do_POST(self):
        if not self.local() or self.headers.get('Origin') not in (f'http://127.0.0.1:{PORT}',f'http://localhost:{PORT}') or self.path!='/lw/status':
            self.send_error(403);return
        with LOCK:STATE['lease']=time.monotonic()
        self.send(200,'application/json',json.dumps(snapshot(),allow_nan=False).encode())
    def do_GET(self):
        if not self.local():self.send_error(403);return
        q=urlsplit(self.path);path=q.path
        if path=='/':path='/room'
        if path not in ('/room','/triad') and not re.fullmatch(r'/(frame|light|stream|fit)/[AB]',path):
            self.send_error(404);return
        try:
            with PROXY.open(Request(UPSTREAM+('/' if path=='/triad' else path)+('?' + q.query if q.query else '')),timeout=5) as r:
                mime=r.headers.get('Content-Type','application/octet-stream');data=r.read(12_000_001)
            if len(data)>12_000_000:raise ValueError('response too large')
            if path=='/room' and 'html' in mime:data=inject(data)
            if path.startswith('/light/'):
                d=summarize(json.loads(data))
                with LOCK:STATE['fields'][path[-1]]=(time.monotonic(),d)
            self.send(200,mime,data)
        except HTTPError as e:
            with LOCK:
                if path.startswith('/light/'):STATE['fields'].pop(path[-1],None)
            self.send(e.code,'text/plain',b'Upstream unavailable')
        except (OSError,ValueError):
            self.send(503,'text/plain',b'Upstream unavailable')
def test():
    a=summarize({'seq':10,'sources':[{'id':'L1','x':1284.4,'y':397.2,'brightness':.5691,'clip':.14,'area_cells':711}]})
    assert len(a['sources'])==1 and a['sources'][0]['area']==711
    assert b'Little Wonder' in inject(b'<html><body><header>Room</header><main>x</main></body></html>').replace(b'LITTLE WONDER',b'Little Wonder')
    assert snapshot()['comparison']=='NOT REGISTERED'
    compile(REMOTE,'pony-witness','exec')
    import ast
    import numpy as np
    t=ast.parse(REMOTE)
    namespace={"math":math}
    fn=next(n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='field')
    exec(compile(ast.Module(body=[fn],type_ignores=[]),'field-fixture','exec'),namespace)
    im=np.full((120,160),40,np.uint8);im[0:40,120:]=200
    d=namespace['field'](im,{'ExposureTime':1000})
    assert len(d['grid'])==6 and len(d['grid'][0])==8 and d['direction_uv'][0]>.75 and d['direction_uv'][1]<.35
    assert namespace['field'](np.full_like(im,70),{})['direction_uv'] is None
    print('R005K FIELD INHERITANCE / HOST PAGE / CAMERA ADAPTER / REMOTE SYNTAX PASS')
def main():
    a=argparse.ArgumentParser();a.add_argument('--self-test',action='store_true');a.add_argument('--open',action='store_true');args=a.parse_args()
    if args.self_test:test();return
    srv=ThreadingHTTPServer(('127.0.0.1',PORT),Handler)
    threading.Thread(target=worker,daemon=True).start()
    print(f'LITTLE WONDER / ADJOINT WITNESS http://127.0.0.1:{PORT}/',flush=True)
    print('Existing Cloarks producer reused. PiDog camera produces 48 bins locally; no motor writes.',flush=True)
    if args.open:
        try:subprocess.Popen(['xdg-open',f'http://127.0.0.1:{PORT}/'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        except OSError:pass
    try:srv.serve_forever()
    except KeyboardInterrupt:pass
    finally:srv.server_close()
if __name__=='__main__':main()
