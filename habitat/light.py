"""Shared 4π observations. All directions point outwards from the optical center."""
from collections import deque
import numpy as np
from pose import check

def fit(M):
    e,V = np.linalg.eigh(M)
    v = V[:,-1]
    if v[np.argmax(abs(v))]<0: v=-v
    axis = v.tolist() if e[-1]>1e-12 and e[-1]-e[-2]>.02*e[-1] else None
    return dict(eigenvalues=e[::-1].tolist(),axis=axis)

class Field:
    def __init__(self,frame):
        self.frame = frame
        self.cells = {}
        self.history = deque(maxlen=512)
        self.grid = {(i,j,0):None for i in range(-5,5) for j in range(-5,5)}

    def capture(self,source,utc,T,rgb,K,meta=None,tiles=(16,9)):
        T = check(T)
        w,h = tiles
        H,W,C = rgb.shape
        fx,fy,cx,cy = K
        if (C!=3 or rgb.dtype!=np.uint8 or H%h or W%w or min(fx,fy)<=0
            or not np.isfinite([*K,utc]).all()):
            raise ValueError('Use rectified uint8 RGB, finite intrinsics and divisible dimensions')
        # Average in linear light. Tiled to bound temporary memory for full-size cameras.
        x = np.arange(256)/255
        lut = np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4).astype('f')
        colors = np.stack([lut[row].reshape(H//h,w,W//w,3).mean((0,2))
                           for row in np.split(rgb,h)]).reshape(-1,3)
        u,v = np.meshgrid((np.arange(w)+.5)*W/w,(np.arange(h)+.5)*H/h)
        d = np.stack([np.ones_like(u),(cx-u)/fx,(cy-v)/fy],-1).reshape(-1,3)
        norm = np.linalg.norm(d,axis=1)
        d = (d/norm[:,None])@T[:3,:3].T
        sr = W*H/(w*h*fx*fy*norm**3)
        L = colors@np.array([.2126,.7152,.0722])
        M = (d.T*(L*sr))@d
        p = T[:3,3]
        k = np.floor(100*p).astype(int)
        row = dict(schema='pony.light.1',frame=self.frame,source=source,utc=float(utc),
                   eye=p.tolist(),cm=k.tolist(),pose=T.tolist(),K=list(map(float,K)),
                   image=[W,H],tiles=list(tiles),meta=meta or {},moment=M.tolist(),
                   arrows=np.column_stack([d,colors,sr]).round(8).tolist())
        self.accumulate(row)
        return row

    def accumulate(self,row):
        if row['schema']!='pony.light.1' or row['frame']!=self.frame:
            raise ValueError('Register frames before merging')
        k = np.asarray(row['cm'],int)
        M = np.asarray(row['moment'],float)
        if M.shape!=(3,3) or not np.isfinite(M).all() or not np.array_equal(
                k,np.floor(check(row['pose'])[:3,3]*100)):
            raise ValueError('Malformed observation')
        for size in (1,10,100):
            key = tuple(map(int,k//size))
            n,total = self.cells.get((size,key),(0,np.zeros((3,3))))
            self.cells[size,key] = n+1,total+M
            if size==100: self.grid[key] = fit((total+M)/(n+1))
        self.history.append(row)

    def estimate(self,size,key):
        n,M = self.cells[size,tuple(key)]
        return dict(samples=n,**fit(M/n))

    def predict(self,key):
        # Query only. Unknown walls and occlusion make this a weak spatial prior.
        weights = [(1/(1+np.sum((np.array(key)-k)**2)),M/n)
                   for (s,k),(n,M) in self.cells.items() if s==100]
        if not weights:return None
        return dict(predicted=True,**fit(sum(w*M for w,M in weights)/sum(w for w,_ in weights)))
