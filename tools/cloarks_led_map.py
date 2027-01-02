#!/usr/bin/env python3
"""R040 native-frame map adapter: preserve R007J triads, add whole-field maps."""
import argparse
import ast
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import time
import urllib.request

# Injected into the user's existing local server; reuses its exact color
# response and Gaussian fitter. No private source copied into repository.
MAP_FUNCTION = '''
import uuid as r040_uuid
R040_SOURCE_RUN = r040_uuid.uuid4().hex

def r040_map(frame, do_fit=True):
    from scipy.ndimage import label, find_objects
    maps = response(frame)
    h,w = frame.shape[:2]
    regions, peaks, thresholds = [], [], {}
    for k,color in enumerate(NAMES):
        raw = maps[...,k]
        high = np.maximum(0,gaussian_filter(raw,.75)-gaussian_filter(raw,9))
        sparse = high[::4,::4]
        med = float(np.median(sparse))
        noise = max(1.,float(1.4826*np.median(np.abs(sparse-med))))
        threshold = max(13.,med+3*noise)
        thresholds[color] = dict(background=med,noise_sigma=noise,threshold=threshold)
        labels,n = label((high>=threshold)&(raw>20))
        # Use compact connected response regions, including elongated/blurred ones.
        proposed = []
        for i,sl in enumerate(find_objects(labels),1):
            if sl is None: continue
            yy,xx=sl
            mask=labels[sl]==i
            count=int(mask.sum())
            if count<3: continue
            values=np.where(mask,high[sl],0)
            py,px=np.unravel_index(np.argmax(values),values.shape)
            x,y=int(xx.start+px),int(yy.start+py)
            proposed.append(dict(color=color,x=x,y=y,
                bbox_px=[int(xx.start),int(yy.start),int(xx.stop),int(yy.stop)],
                response_peak=float(values[py,px]),area_px=count))
        # Keep spatial coverage first, then response, rather than just one bright lamp.
        proposed.sort(key=lambda p:p["response_peak"],reverse=True)
        regions.extend(proposed[:128])
        if not do_fit: continue
        tiles={}
        for p in proposed:
            key=(p["x"]//384,p["y"]//384)
            if key not in tiles: tiles[key]=p
        chosen=list(tiles.values())[:24]
        for p in proposed:
            if len(chosen)>=24: break
            if p not in chosen: chosen.append(p)
        for q in chosen:
            p=fit_peak(maps,frame,k,q["x"],q["y"],0,0)
            if p is None or p["snr"]<3: continue
            if any(a["color"]==color and (a["x"]-p["x"])**2+(a["y"]-p["y"])**2<9**2 for a in peaks):continue
            p["sigma_minor_px"]=p["fwhm_minor_px"]/2.354820045
            p["sigma_major_px"]=p["fwhm_major_px"]/2.354820045
            p["three_sigma_minor_radius_px"]=3*p["sigma_minor_px"]
            p["three_sigma_major_radius_px"]=3*p["sigma_major_px"]
            peaks.append(p)
    return dict(schema="pony.cloarks.ledmap.v1",native_width=w,native_height=h,
        thresholds=thresholds,regions=regions,peaks=peaks,fit_enabled=do_fit,
        region_limit_per_band=128,fit_attempt_limit_per_band=24,
        frames_saved=False,identity_verified=False)
'''
ENDPOINT = '''
if u.path in ("/ledmap/A","/ledmap/B"):
    f=FEEDS[u.path[-1]]
    # A pose tag belongs to this exact captured sequence, not the later HTTP response.
    with f.fitlock:
        frame,jpg,seq,age=f.get()
        if frame is None or age>2:
            return self.send(503,"application/json",b'{"code":"stale_frame"}')
        arrival=time.monotonic()-age
        do_fit=urllib.parse.parse_qs(u.query).get("fit",["1"])[0]!="0"
        out=r040_map(frame,do_fit)
    out.update(camera=u.path[-1],source_run=R040_SOURCE_RUN,seq=seq,age_at_capture_s=age,arrival_monotonic_s=arrival)
    if urllib.parse.parse_qs(u.query).get("preview",["0"])[0]=="1" and jpg:
        import base64
        out["preview_jpeg_b64"]=base64.b64encode(jpg).decode("ascii")
    return self.send(200,"application/json",json.dumps(out,allow_nan=False).encode())
'''
# One-shot map overlay on the existing triad view, never replace its fit or lock logic.
JS = '''
 let mapResult=null,mapImage=null;
 let mapBtn=document.createElement('button');mapBtn.textContent='Full-field LED map';
 e.querySelector('.tools').append(mapBtn);
 mapBtn.onclick=async()=>{if(mapResult){mapResult=null;mapImage?.close();mapImage=null;mapBtn.textContent='Full-field LED map';draw();return;}mapBtn.disabled=true;mapBtn.textContent='Mapping…';
  try {let q=await fetch('/ledmap/'+key+'?preview=1',{cache:'no-store'});if(!q.ok)throw Error();let m=await q.json();
   if(!m.preview_jpeg_b64)throw Error();
   let jpeg=Uint8Array.from(atob(m.preview_jpeg_b64),v=>v.charCodeAt(0));
   mapImage=await createImageBitmap(new Blob([jpeg],{type:'image/jpeg'}));delete m.preview_jpeg_b64;mapResult=m;
   mapBtn.textContent='Resume live · '+mapResult.peaks.length+' fits';
   draw();
  }catch{mapBtn.textContent='Map unavailable · retry';}finally{mapBtn.disabled=false;}};
'''
DRAW = '''
  if(mapResult&&mapImage){
   c.drawImage(mapImage,0,0,CW,CH);
   c.setLineDash([2,3]);
   for(let p of mapResult.regions){let b=p.bbox_px;c.strokeStyle=colors[p.color];c.globalAlpha=.35;c.strokeRect(b[0]*CW/W,b[1]*CH/H,(b[2]-b[0])*CW/W,(b[3]-b[1])*CH/H);}
   c.globalAlpha=1;
   for(let p of mapResult.peaks){c.strokeStyle=colors[p.color];c.beginPath();c.ellipse(p.x*CW/W,p.y*CH/H,Math.max(1,p.three_sigma_major_radius_px*CW/W),Math.max(1,p.three_sigma_minor_radius_px*CH/H),p.angle_deg*Math.PI/180,0,2*Math.PI);c.stroke();}
   c.setLineDash([]);
   c.fillStyle='#e5eae8';c.font='11px monospace';c.fillText('LED map snapshot '+mapResult.seq+' · click Resume live',10,529);return;
  }
'''

def patch(source):
    ast.parse(source)
    replacements=[
        ("class Handler(http.server.BaseHTTPRequestHandler):", MAP_FUNCTION+"\nclass Handler(http.server.BaseHTTPRequestHandler):"),
        ("        u=urllib.parse.urlparse(self.path)","        u=urllib.parse.urlparse(self.path)\n"+"\n".join("        "+l for l in ENDPOINT.strip().splitlines())),
        ('if u.path=="/":return self.send(200,"text/html; charset=utf-8",LIGHT_HTML.encode())','if u.path=="/room":return self.send(200,"text/html; charset=utf-8",LIGHT_HTML.encode())'),
        ('if u.path=="/triad":return self.send','if u.path in ("/","/triad"):return self.send'),
        ('<a href="/">Room light calibration</a>','<a href="/room">Room light calibration</a>'),
        (" function draw(){\n  if(!img)return;",JS+"\n function draw(){\n  if(!img)return;"),
        ("c.setLineDash([]);\n  for(let p of result?.peaks", "c.setLineDash([]);\n"+DRAW+"\n  for(let p of result?.peaks"),
    ]
    if "def r040_map(" in source or '"/stream/A"' not in source:
        raise ValueError("expected unmodified R035 local server containing stream telemetry")
    for before,after in replacements:
        if source.count(before)!=1: raise ValueError("unsupported local layout: "+before[:60])
        source=source.replace(before,after,1)
    ast.parse(source)
    return source

def capture(port,frames,coarse):
    def read(camera):
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        maps=[];errors=[];last=-1
        for i in range(frames):
            try:
                with opener.open(f"http://127.0.0.1:{port}/ledmap/{camera}?fit={int(not coarse)}",timeout=120) as r:
                    a=json.loads(r.read(2_000_000))
                if a["camera"]!=camera or a["seq"]<=last:
                    raise ValueError("duplicate or unexpected source")
                last=a["seq"];maps.append(a)
            except (OSError,ValueError,KeyError) as e:errors.append(type(e).__name__)
            time.sleep(.15)
        return dict(camera=camera,maps=maps,errors=errors)
    with ThreadPoolExecutor(max_workers=2) as pool:
        return dict(schema="pony.cloarks.ledmap_bundle.v1",frames_saved=False,
                    camera_writes=False,pose_registration="not_supplied",
                    datasets=list(pool.map(read,("A","B"))))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("patch");a.add_argument("source",type=Path);a.add_argument("output",type=Path)
    c=sub.add_parser("capture");c.add_argument("--port",type=int,default=8772)
    c.add_argument("--frames",type=int,default=1);c.add_argument("--coarse",action="store_true")
    a=p.parse_args()
    if a.mode=="patch":
        result=patch(a.source.read_text())
        with a.output.open("x") as f:f.write(result)
        print(a.output)
    else:
        if not 1<=a.frames<=30 or not 1<=a.port<=65535:p.error("invalid frames/port")
        print(json.dumps(capture(a.port,a.frames,a.coarse),indent=2,allow_nan=False))

if __name__=="__main__":main()
