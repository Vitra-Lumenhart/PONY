"""SI units, active rotations. The caller owns the hardware and monotonic clock."""
from collections import deque
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np

URDF = Path(__file__).resolve().parents[1]/'third_party/joel_pidog_ros2/pidog_description/urdf/pidog.urdf'
JOINTS = ('neck1_to_motor_9','neck2_to_motor_10','neck3_to_motor_11')

def transform(R=np.eye(3), p=(0,0,0)):
    t = np.eye(4)
    t[:3,:3], t[:3,3] = R,p
    return check(t)

def check(t):
    t = np.asarray(t,float)
    if (t.shape != (4,4) or not np.isfinite(t).all() or
        not np.allclose(t[3],[0,0,0,1]) or
        not np.allclose(t[:3,:3].T@t[:3,:3],np.eye(3),atol=1e-6) or
        np.linalg.det(t[:3,:3]) < 0):
        raise ValueError('Expected a rigid transform')
    return t

def rot(axis,angle):
    x,y,z = np.asarray(axis)/np.linalg.norm(axis)
    K = np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    return np.eye(3)+np.sin(angle)*K+(1-np.cos(angle))*K@K

def quat(wxyz):
    q = np.asarray(wxyz,float)
    if q.shape!=(4,) or not np.isfinite(q).all() or np.linalg.norm(q)<1e-9:
        raise ValueError('Invalid scalar-first quaternion')
    w,x,y,z = q/np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
                     [2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],
                     [2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])

class Neck:
    def __init__(self, zero_eye=None):
        # Blender reference body frame and provisional optical center in base_link
        self.base = transform(rot([0,0,1],-np.pi/2),[.00685,0,.097])
        self.chain = []
        tree = ET.parse(URDF)
        child = 'head'
        while child != 'body':
            j = tree.find(f".//child[@link='{child}']/..")
            child = j.find('parent').get('link')
            nums = lambda tag,key: np.fromstring(j.find(tag).get(key),sep=' ')
            R = np.eye(3)
            for axis,a in zip(np.eye(3),nums('origin','rpy')):
                R = rot(axis,a)@R
            axis = None if j.get('type')=='fixed' else nums('axis','xyz')
            self.chain.insert(0,(transform(R,nums('origin','xyz')),j.get('name'),axis))
        eye = transform(p=[.099992,.000876,.201813]) if zero_eye is None else check(zero_eye)
        self.mount = np.linalg.inv(self.head([0,0,0]))@eye

    def head(self, radians):
        angles = dict(zip(JOINTS,radians,strict=True))
        t = self.base.copy()
        for origin,name,axis in self.chain:
            t = t@origin
            if axis is not None:
                t = t@transform(rot(axis,angles[name]))
        return t

    def eye(self, radians):
        return self.head(radians)@self.mount

class Timeline:
    """Append settled joint estimates with body orientations, then query at exposure."""
    def __init__(self, device_to_base=np.eye(3)):
        self.mount = transform(device_to_base)[:3,:3]
        self.history = deque(maxlen=512)
        self.spawn = None
        self.neck = Neck()

    def push(self,t,wxyz,joints,position=(0,0,0),settled=True):
        if not np.isfinite(t) or (self.history and t<=self.history[-1][0]):
            raise ValueError('Non-increasing pose time')
        R = quat(wxyz)@self.mount.T
        if self.spawn is None:
            if np.any(position): raise ValueError('Initial translation must be zero')
            self.spawn = R.copy()
        self.history.append((t,np.asarray(wxyz,float)/np.linalg.norm(wxyz),
                             np.array(joints,float),np.array(position,float),settled))

    def exposure(self,t):
        for a,b in zip(self.history,list(self.history)[1:]):
            if a[0]<=t<=b[0]:
                if b[0]-a[0]>.1 or not (a[4] and b[4]) or not np.array_equal(a[2],b[2]):
                    raise ValueError('Moving or stale pose')
                f = (t-a[0])/(b[0]-a[0])
                q = (1-f)*a[1]+f*b[1]*(-1 if a[1]@b[1]<0 else 1)
                body = transform(self.spawn.T@quat(q)@self.mount.T,(1-f)*a[3]+f*b[3])
                return body@self.neck.eye(a[2])
        raise ValueError('Exposure needs bracketing poses')

def android(timeline,record,joints,settled):
    """Use a dedicated phone timeline. Phone and Pi clocks are independent."""
    if record['clock']!='android.elapsedRealtimeNanos':
        raise ValueError('Unexpected clock')
    timeline.push(record['ns']*1e-9,record['wxyz'],joints,settled=settled)
