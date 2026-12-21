"""Physical-unit and body-frame boundary for a separately acquired IMU recording.
No Pidog() construction, I2C, or configuration changes. Confirm range and map by survey.
"""
import math
from dataclasses import dataclass

@dataclass(frozen=True)
class FrameMap:
    # Each entry maps a body axis to a signed 1-indexed sensor axis.
    # Example (not actual PONY): (1, 2, 3)
    body_from_sensor: tuple[int, int, int]
    def __post_init__(self):
        p=self.body_from_sensor
        if len(p)!=3 or sorted(abs(x) for x in p)!=[1,2,3]:
            raise ValueError('expected signed permutation of 1,2,3')
        perm=[abs(x) for x in p]
        inversions=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        determinant=(-1 if inversions%2 else 1)*math.prod(1 if x>0 else -1 for x in p)
        if determinant!=1:raise ValueError('map must preserve right-handedness')
    def apply(self,xyz):
        if len(xyz)!=3 or not all(math.isfinite(v) for v in xyz):raise ValueError('invalid vector')
        return tuple(float(xyz[abs(k)-1])*(1 if k>0 else -1) for k in self.body_from_sensor)

def decode_raw(acc_counts,gyro_counts,*,frame,acc_lsb_per_g,gyro_lsb_per_dps,
               acc_bias=(0,0,0),gyro_bias=(0,0,0)):
    """Explicit per-axis calibration; only for genuinely raw counts, not SDK-calibrated output."""
    arrays=(acc_counts,gyro_counts,acc_bias,gyro_bias,acc_lsb_per_g,gyro_lsb_per_dps)
    if any(len(v)!=3 or not all(math.isfinite(x) for x in v) for v in arrays):
        raise ValueError('all input vectors must have three finite values')
    if min(acc_lsb_per_g)<=0 or min(gyro_lsb_per_dps)<=0:raise ValueError('invalid scale')
    return (frame.apply(tuple((x-b)/s for x,b,s in zip(acc_counts,acc_bias,acc_lsb_per_g))),
            frame.apply(tuple((x-b)/s for x,b,s in zip(gyro_counts,gyro_bias,gyro_lsb_per_dps))))
