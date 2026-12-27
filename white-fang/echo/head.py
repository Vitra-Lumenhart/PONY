"""One read-only HTTP publisher per PiDog. No actuator commands."""
import os,time,json,statistics,threading,sys,importlib.util,urllib.request
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
root=Path(__file__).resolve().parent
port=8798
snapshot=None

def look():
    try:
        with (root/'yaw.log').open('rb') as f:
            f.seek(max(0,f.seek(0,2)-4096))
            line=f.read().splitlines()[-1]
            e=json.loads(line[line.index(b'{'):])
        age=time.monotonic()-e['monotonic']
        # Use only the early hold interval. The next move can start after 2 s.
        if e['event'] in ('look','center') and .4<=age<=1.9:
            return e['commanded_yaw'],e['monotonic']
    except (OSError,ValueError,KeyError,IndexError,TypeError):pass

def echo(raw):
    valid=[x for x in raw if x is not None and 2<=x<=400]
    if len(valid)>=2 and max(valid)-min(valid)<=max(4,.08*min(valid)):
        return round(statistics.median(valid),1)

def sector(y):
    return 'left' if y>0 else 'right' if y<0 else 'center'

def sound():
    if not Path('/dev/spidev0.0').exists():return None,'SPI0 unavailable'
    try:
        p=Path(os.getenv('SOUND_DRIVER',root/'sound_direction.py'))
        if not p.exists():
            from importlib import metadata
            p=Path(metadata.distribution('pidog').locate_file('pidog/sound_direction.py'))
        spec=importlib.util.spec_from_file_location('sound_direction',p)
        mod=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.SoundDirection(),'listening'
    except Exception as e:return None,'SPI driver unavailable · '+type(e).__name__

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        path=self.path.split('?')[0]
        if path in ('/','/perspective','/acoustic'):
            page='acoustic.html' if path=='/acoustic' else 'strip.html'
            body=(root/page).read_text()
            if page=='strip.html':body='<meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Little Wonder range</title><body style="background:#0e191c">'+body
            body=body.replace('<link rel="stylesheet" href="/nav.css">','').encode()
            self.send_response(200)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Content-Length',str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if path not in ('/v1/head','/v1/range'):return self.send_error(404)
        s=snapshot
        if not s or not -1<=time.time()-s['time']<2:return self.send_error(503)
        body=json.dumps(dict(s,live=True,age=max(0,time.time()-s['time'])),allow_nan=False).encode()
        self.send_response(200)
        self.send_header('Content-Type','application/json')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)

def serve():
    global snapshot
    from robot_hat import ADC,Pin,Ultrasonic
    import lgpio as g
    bus=ThreadingHTTPServer(('127.0.0.1',port),Handler)
    sonar=Ultrasonic(Pin('D1'),Pin('D0'),timeout=.025)
    try:
        h=g.gpiochip_open(0)
        for p in (27,22):g.gpio_claim_input(h,p,g.SET_PULL_UP)
    except Exception as e:
        print('Touch unavailable',e,flush=True)
        h=None
    channels=[]
    for i in range(4):
        try:channels.append(ADC('A'+str(i)))
        except Exception:channels.append(None)
    ears,state=sound()
    print('Direction:',state,flush=True)
    threading.Thread(target=bus.serve_forever,daemon=True).start()
    bearing=None
    slots={}
    while True:
        start=look()
        raw=[]
        touched=None if h is None else [False,False]
        for _ in range(3):
            try:raw.append(float(sonar.read()))
            except Exception:raw.append(None)
            if h is not None:
                for i,p in enumerate((27,22)):touched[i]|=g.gpio_read(h,p)==0
            if ears:
                try:
                    if ears.isdetected():
                        deg=ears.read()
                        if isinstance(deg,(int,float)) and 0<=deg<360:bearing=dict(deg=deg,time=time.time())
                except Exception as e:state='Direction error · '+type(e).__name__;ears=None
            time.sleep(.085)
        now=time.time()
        y=start[0] if start and start==look() else None
        cm=echo(raw)
        if y is not None and cm is not None:slots[sector(y)]=dict(time=now,yaw=y,cm=cm)
        adc=[]
        for channel in channels:
            try:adc.append(channel.read())
            except Exception:adc.append(None)
        snapshot=dict(time=now,yaw=y,cm=cm,raw_cm=raw,adc=adc,
            status='Echo' if cm is not None else 'No consistent echo',
            sectors={k:v for k,v in slots.items() if now-v['time']<45},
            touch=touched,sound=state,bearing=bearing if bearing and now-bearing['time']<5 else None)

def forward():
    last=None
    while True:
        with urllib.request.urlopen('http://127.0.0.1:8798/v1/head',timeout=3) as r:s=json.load(r)
        if s['time']!=last:
            print(json.dumps(s),flush=True)
            last=s['time']
        time.sleep(.16)
if __name__=='__main__':
    if sys.argv[1:]==['forward']:forward()
    else:serve()
