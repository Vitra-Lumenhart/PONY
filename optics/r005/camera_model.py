"""PONY camera model: OpenCV convention x-right, y-down, z-forward; metric world."""
import numpy as np

def look_at(c,t,up=(0,0,1)):
    c=np.asarray(c,float); t=np.asarray(t,float)
    z=t-c;z/=np.linalg.norm(z)
    up=np.asarray(up,float)
    if abs(np.dot(z,up)/np.linalg.norm(up))>.999:up=np.array([0,1,0.])
    x=np.cross(z,up);x/=np.linalg.norm(x)
    y=np.cross(z,x)
    return np.stack((x,y,z))

def intrinsic(width,height,hfov_deg):
    f=width/(2*np.tan(np.deg2rad(hfov_deg)/2))
    return [f,f,(width-1)/2,(height-1)/2]

def project(points,centers,rotations,K,D):
    """points (E,3), centers (V,3), rotations (V,3,3), K (V,4), D (V,5).
    Returns pixel positions, positive depth. Brown-Conrady k1,k2,p1,p2,k3.
    """
    q=np.einsum('vij,vej->vei',rotations,points[None,:,:]-centers[:,None,:])
    depth=q[:,:,2]
    with np.errstate(divide='ignore',invalid='ignore',over='ignore'):
        x=q[:,:,0]/depth;y=q[:,:,1]/depth;r=x*x+y*y
        k1,k2,p1,p2,k3=np.asarray(D).T[:, :, None]
        d=1+k1*r+k2*r*r+k3*r*r*r
        xd=x*d+2*p1*x*y+p2*(r+2*x*x)
        yd=y*d+p1*(r+2*y*y)+2*p2*x*y
        fx,fy,cx,cy=np.asarray(K).T[:,:,None]
        uv=np.stack((fx*xd+cx,fy*yd+cy),axis=-1)
    return uv,depth

def fibonacci_sphere(n):
    if n<4:raise ValueError("need at least four views")
    i=np.arange(n,dtype=float)
    z=1-2*(i+.5)/n
    phi=i*np.pi*(3-np.sqrt(5))
    r=np.sqrt(1-z*z)
    return np.column_stack((r*np.cos(phi),r*np.sin(phi),z))
