"""Topgro capture coordinator. Pull fresh frames from an existing optical feed."""
import argparse, json, time, subprocess, sys, re
from pathlib import Path
import numpy as np
from light import Field

def slot(now,period=180):
    i = int(now//period)
    return i,'AB'[i%2]

def read_frame(config,now):
    from PIL import Image
    with open(config['snapshot'],'rb') as stream:
        # Feed publishes atomic JPEGs with capture-time mtime on the client clock.
        import os
        t = os.fstat(stream.fileno()).st_mtime
        if not -1<=now-t<=5: raise ValueError('Stale capture')
        with Image.open(stream) as image:
            if list(image.size)!=config['size']:raise ValueError('Calibration size mismatch')
            return t,np.asarray(image.convert('RGB'))

def push(target,i,payload):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*',target):
        raise ValueError('Use a verified SSH alias')
    subprocess.run(['ssh','-T','-oBatchMode=yes','-oStrictHostKeyChecking=yes',
                    target,'sh /tmp/pony-light-store.sh '+str(i)],
                   input=payload,check=True,timeout=15)

def tick(settings,root,now,send=push):
    i,name = slot(now)
    root.mkdir(mode=0o700,parents=True,exist_ok=True)
    path = root/f'{i}-{name}.json'
    ack = path.with_suffix('.sent')
    cfg = settings[name]
    if ack.exists():return
    if not path.exists():
        t,rgb = read_frame(cfg,now)
        frame = settings['frame']
        row = Field(frame).capture('Cloarks-'+name,t,cfg['pose'],rgb,cfg['K'],
                                  {'slot':i,'calibration':cfg['revision']})
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(row,separators=(',',':'),allow_nan=False))
        tmp.replace(path)
    if cfg.get('sd_alias'):
        send(cfg['sd_alias'],i,path.read_bytes())
    ack.touch()
    print(name,i,path,flush=True)

def replay(root,frame):
    field = Field(frame)
    for path in sorted(root.glob('*.json')):
        row = json.loads(path.read_text())
        if row['frame']!=frame or row['schema']!='pony.light.1':continue
        field.accumulate(row)
    return field

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('settings',type=Path)
    parser.add_argument('archive',type=Path)
    parser.add_argument('--loop',action='store_true')
    args = parser.parse_args()
    settings = json.loads(args.settings.read_text())
    while True:
        try:tick(settings,args.archive,time.time())
        except (OSError,ValueError,subprocess.SubprocessError) as error:
            if not args.loop:raise
            print(error,file=sys.stderr,flush=True)
        if not args.loop:break
        time.sleep(10)
