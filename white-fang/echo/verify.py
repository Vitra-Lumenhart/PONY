import json,urllib.request,time
def get(p):
    with urllib.request.urlopen('http://127.0.0.1:8787/'+p,timeout=6) as f:return json.load(f)
last=0
for i in range(24):
    try:
        s=get('v1/head')
        if s.get('live') and s['time']>last:
            print('Range cm',s['cm'],'Yaw',s['yaw'],'Touch',s['touch'],'Direction',s['sound'])
            if last:break
            last=s['time']
    except OSError:pass
    time.sleep(.6)
else:raise SystemExit('No advancing feed. Inspect relay and publisher logs.')
try:
    time.sleep(2)
    print('Blender snapshot receipt:',bool((get('state.json').get('wf_senses') or {}).get('time',0)>=last))
except Exception:print('Blender receipt unverified')
