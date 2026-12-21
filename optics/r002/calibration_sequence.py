"""R002 ALL-LIGHT sequence generator. Offline by default; no hardware imports."""
import json
from pathlib import Path
OUT=Path(__file__).resolve().parent
def build():
    frames=[]
    def step(label, rgb=None, user=0, act=0, hold=1.6, phase=''):
        frames.append(dict(frame_id=len(frames),label=label,phase=phase,hold_s=hold,chest_rgb=rgb or [[0,0,0] for _ in range(11)],hat_user=user,pi_act=act,
            passive_indicators='observe actual state; never force'))
    def dark(label='baseline',hold=1.6):step(label,hold=hold,phase='baseline')
    dark('initial baseline',3)
    for i in range(11):
        for c,k in enumerate('RGB'):
            f=[[0]*3 for _ in range(11)];f[i][c]=48
            step(f'chest {i+1:02d} {k}',f,phase='individual basis')
            dark()
    step('HAT USER only',user=1,phase='optional isolated indicator');dark()
    step('Pi ACT only',act=1,phase='optional isolated indicator');dark()
    for a in (16,32,48):
        for desc, rgb in [('red',[a,0,0]),('green',[0,a,0]),('blue',[0,0,a]),('white',[a,a,a])]:
            step(f'all chest {desc} {a}/255',[rgb[:] for _ in range(11)],phase='aggregate exposure bracket');dark()
    step('all qualified controllable emitters',[ [32,32,32] for _ in range(11)],user=1,act=1,hold=2.5,phase='full constellation')
    dark('final controlled dark; passive status unchanged',3)
    return frames
def inventory():
    rows=[]
    for i in range(11):
        rows.append(dict(id=f'RGB chest candidate {i+1:02d}',basis=['R','G','B'],role='active',confidence='11 documented; physical order and coordinates pending',adapter='RGBStrip.display'))
    for name in ('CHG','PWR','BAT1','BAT2','USER'):
        rows.append(dict(id='HAT '+name+' candidate',basis=['native spectrum unknown'],
             role='optional_active' if name=='USER' else 'passive_status',confidence='documented HAT V5 indicator; coordinate/spectrum unmeasured',adapter='qualified BCM26 polarity' if name=='USER' else 'observe only'))
    for name in ('PWR','ACT','ETH LINK','ETH ACT'):
        rows.append(dict(id='Pi '+name+' candidate',basis=['native spectrum unknown'],role='optional_active' if name=='ACT' else 'passive_status',
             confidence='Pi4 onboard LEDs; Ethernet positions and colors are hypotheses',adapter='explicit qualified ACT sysfs only' if name=='ACT' else 'observe only'))
    return rows
if __name__=='__main__':
    f=build(); inv=inventory()
    assert len(inv)==20 and sum(len(i['basis']) for i in inv)==42
    assert len([x for x in f if x['phase']=='individual basis'])==33
    assert all(0<=v<=48 for x in f for pix in x['chest_rgb'] for v in pix)
    assert all(len(x['chest_rgb'])==11 for x in f)
    t=0
    for x in f:x['planned_start_s']=round(t,3);t+=x['hold_s']
    (OUT/'sequence.json').write_text(json.dumps(dict(schema='little-wonder.optical.sequence.v2',run_type='simulation plan',duration_s=round(t,3),frames=f),indent=2))
    (OUT/'inventory.json').write_text(json.dumps(dict(known_candidates=inv,unlocated_candidates=['camera module indicator if present','touch module indicator if present','IMU module indicator if present','sound module indicator if present','any board-revision-specific emitters or light pipes'],policy='survey all installed boards; no assumption that unlocated modules have an LED; observe only until identified'),indent=2))
    print('PLAN PASS',len(f),'frames',round(t,3),'seconds',len(inv),'candidate sites')
