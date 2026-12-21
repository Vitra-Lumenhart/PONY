"""Validate dimensions, calibration, optical flags, and file integrity."""
import hashlib,json,math,sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
m=json.loads((p/'manifest.json').read_text())
assert m['revision']=='R005A'
E=len(m['emitters']);V=len(m['cameras'])
assert [e['id'] for e in m['emitters'][:8]]==['HAT_BAT1','HAT_BAT2','HAT_MSTA','HAT_PWR','PI_PWR','SOUND_R','SOUND_G','IMU_PWR']
assert len(set(m['emitter_ids']))==E
assert set(m['actions'])=={'forward','turn_left','push_up'}
if m['camera_mode']=='full_sphere':
    assert abs(m['solid_angle_per_sample_sr']*V-4*math.pi)<1e-8
for name,a in m['actions'].items():
    f=p/a['file']
    assert hashlib.sha256(f.read_bytes()).hexdigest()==a['sha256']
    with np.load(f,allow_pickle=False) as d:
        T=a['frames']; uv=d['pixel_uv']; flags=d['flags']
        assert uv.shape==(T,V,E,2) and flags.shape==(T,V,E)
        assert d['emitter_world_m'].shape==(T,E,3)
        assert d['normal_world'].shape==(T,E,3)
        assert np.allclose(np.linalg.norm(d['normal_world'],axis=-1),1,atol=1e-6)
        assert d['root_T_world_from_model'].shape==(T,4,4)
        assert np.allclose(np.diff(d['t_s']),1/m['nominal_fps'])
        assert np.isin(flags,[0,1,2,3,7]).all()
        direct=flags==7
        assert np.isfinite(uv[direct]).all()
        assert np.all((uv[...,0][direct]>=0)&(uv[...,1][direct]>=0))
        assert np.all((uv[...,0]<d['width'][None,:,None])[direct])
        assert np.all((uv[...,1]<d['height'][None,:,None])[direct])
        assert int(direct[:,:,:8].sum())==a['normal_direct_count']
        assert np.isfinite(d['emitter_world_m']).all()
        print(f'PASS {name}: {T} frames x {V} cameras x {E} emitters; {int(direct[:,:,:8].sum())} normal direct observations')
assert (p/'preview.html').stat().st_size>1000
print('PASS atlas integrity' + (' (TEST ONLY)' if m['test_only'] else ''))
