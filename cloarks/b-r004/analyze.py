import os,sys,subprocess as sp,json,io,zipfile,tempfile
from pathlib import Path
from PIL import Image,ImageDraw
test=sys.argv[1:]==['--test']
def detect(im):
    w,h=im.size
    raw=sp.check_output([os.environ['WORK']+'/peaks',str(w),str(h)],input=im.tobytes())
    out=[]
    for line in raw.decode().splitlines():
        c,*fields=line.split()
        x,y,v,r,g,b,n,radius=map(int,fields)
        out.append(dict(c=c,x=x,y=y,peak=v,excess_sum=[r,g,b],samples=n,radius=radius))
    return out
if test:
    im=Image.new('RGB',(100,100),(20,20,20))
    d=ImageDraw.Draw(im)
    for x,color in [(15,'red'),(35,'orange'),(55,'lime'),(75,'white')]:
        d.rectangle((x,20,x+1,21),fill=color)
    d.rectangle((10,50,80,80),fill='orange')
    d.line((0,40,99,40),fill='red')
    assert [p['c'] for p in detect(im)]==list('RAGU')
    print('PASS synthetic RGB peaks, white clipping, line and broad patch')
    sys.exit()
folder=Path.home()/'Downloads'
folder.mkdir(exist_ok=True)
out=tempfile.NamedTemporaryFile(prefix='CLOARKS_B_R004_RESULT_',suffix='.zip',dir=folder,delete=False)
out.close()
report={'source':'Topgro gateway B processed RGB, physical mapping unverified','samples':[]}
with zipfile.ZipFile(out.name,'w',zipfile.ZIP_DEFLATED) as z:
    try:
        proc=sp.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=7','topgro','python3 -B -'],
            input=Path('capture.py').read_bytes(),capture_output=True,timeout=35)
        report['ssh_exit']=proc.returncode
        for line in proc.stderr.splitlines():
            if line.startswith(b'B_REPORT '):
                report['gateway']=json.loads(line[9:])
        report['seq_kind']='local sample ordinal, not camera sequence'
        if proc.returncode:
            report['error']='SSH unavailable' if proc.returncode==255 else proc.stderr.decode(errors='replace')[-120:]
        stream=io.BytesIO(proc.stdout)
        while line:=stream.readline():
            s,n,age=line.split()
            im=Image.open(io.BytesIO(stream.read(int(n)))).convert('RGB')
            hits=detect(im)
            report['samples'].append(dict(seq=int(s),age=None if float(age)<0 else float(age),size=im.size,hits=hits))
        frames=report['samples']
        if len(frames)>=3:
            w,h=im.size
            assert all(f['size']==im.size for f in frames)
            history=[]
            for f in frames[-3:]:
                pts={c:[] for c in 'RAG'}
                for p in f['hits']:
                    c=p['c'];x=p['x'];y=p['y']
                    if c in pts: pts[c].append([round((x+.5)/w,6),round((y+.5)/h,6)])
                history.append(dict(seq=f['seq'],**pts))
            info=report.get('gateway',{}).get('frames',[])[-3:]
            seqs=[f.get('source_seq',-1) for f in info]
            trusted=len(seqs)==3 and 0<=seqs[0]<seqs[1]<seqs[2]
            if trusted:
                for frame,seq in zip(history,seqs): frame['seq']=seq
            z.writestr('history.json' if trusted else 'unverified_samples.json',json.dumps(history))
            draw=ImageDraw.Draw(im)
            for p in frames[-1]['hits']:
                x,y,c=p['x'],p['y'],p['c']
                if c=='U':continue
                votes=sum(any(q['c']==c and (x-q['x'])**2+(y-q['y'])**2<=36 for q in f['hits']) for f in frames[-3:])
                p['votes']=votes
                if votes>=2:
                    draw.ellipse((x-10,y-10,x+10,y+10),outline=dict(R='red',A='orange',G='lime')[c],width=2)
                    draw.text((x+11,y),c,fill='white',stroke_width=1,stroke_fill='black')
            buf=io.BytesIO();im.save(buf,'JPEG',quality=92)
            z.writestr('preview.jpg',buf.getvalue())
        else: report.setdefault('error','fewer than three samples')
    except Exception as e:
        report['error']=type(e).__name__+' '+str(e)[:120]
    z.writestr('measurements.json',json.dumps(report))
print(len(report['samples']),'samples;',report.get('error','review candidates'))
print(out.name)
