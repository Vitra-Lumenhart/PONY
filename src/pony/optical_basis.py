"""33 independently weighted chest-emitter responses from R001 geometry.
This is an uncalibrated linear radiance proxy, not radiometric truth. It reuses the
sampled pose atlas and leaves the camera response explicit and replaceable.
"""
import csv,gzip,math
from pathlib import Path

def load_view(path,view_id):
    if view_id<0:raise ValueError('negative view')
    with gzip.open(path,'rt',newline='') as f:
        rows=[r for r in csv.DictReader(f) if int(r['view_id'])==view_id and r['led_id'].startswith('RGB chest')]
    rows.sort(key=lambda x:x['led_id'])
    if len(rows)!=11 or len({r['led_id'] for r in rows})!=11:raise ValueError('view must have exactly 11 unique chest emitters')
    return rows

def basis(rows,camera_matrix=((1,0,0),(0,1,0),(0,0,1))):
    """For each source emitter and RGB channel, output geometry and 3 sensor-plane
    channel coefficients. The default matrix is an ideal unit response; replacing it
    requires lens/sensor calibration. Channel response must be a nonnegative 3×3 matrix.
    """
    if len(rows)!=11 or len(camera_matrix)!=3 or any(len(r)!=3 or any(not math.isfinite(x) or x<0 for x in r) for r in camera_matrix):
        raise ValueError('invalid input or camera matrix')
    out=[]
    for row in rows:
        flux=float(row['relative_flux']) if row['reason']=='visible' else 0.0
        for i,channel in enumerate('RGB'):
            out.append({'emitter':row['led_id'],'channel':channel,'xy_norm':[float(row['u_norm']),float(row['v_norm'])],
                        'blur_px_reference':float(row['coc_px_1920']),'visibility':row['reason'],
                        'sensor_rgb_per_unit':[flux*camera_matrix[k][i] for k in range(3)]})
    return out

def combine(columns,drive):
    """Linear pre-clipping signal per emitter. Drive units 0..1; do not assume PWM linearity on real hardware."""
    if len(columns)!=33 or len(drive)!=33 or any(not math.isfinite(x) or not 0<=x<=1 for x in drive):
        raise ValueError('33 finite emitter-channel drives in [0,1] required')
    out={}
    for b,power in zip(columns,drive):
        rgb=out.setdefault(b['emitter'],[0.,0.,0.])
        for k,v in enumerate(b['sensor_rgb_per_unit']):rgb[k]+=v*power
    return out

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser();p.add_argument('atlas',type=Path);p.add_argument('view_id',type=int);a=p.parse_args()
    print(json.dumps({'status':'synthetic_uncalibrated','view_id':a.view_id,'basis':basis(load_view(a.atlas,a.view_id))},indent=2))
