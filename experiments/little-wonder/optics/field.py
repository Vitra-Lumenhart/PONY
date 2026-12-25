import numpy as np, math
from scipy.ndimage import gaussian_filter, maximum_filter, label, find_objects, binary_closing, binary_fill_holes
W,H=2304,1296
GRID_W,GRID_H=96,54
CELL=24
def linrgb(v):
    a=v.astype(np.float32)/255.
    return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
def sample_grid(frame):
    # Average code-linearized values before any resampling/JPEG; approximate transfer, not radiometry.
    return linrgb(frame).reshape(GRID_H,CELL,GRID_W,CELL,3).mean((1,3))
def cross_forward(grid,rows,cols):
    return grid[np.asarray(rows),:,:],grid[:,np.asarray(cols),:]
def cross_adjoint(horizontal,vertical,rows,cols,shape):
    out=np.zeros(shape,dtype=np.float64);coverage=np.zeros(shape[:2],dtype=np.float64)
    for i,y in enumerate(rows):
        out[y,:,:]+=horizontal[i];coverage[y,:]+=1
    for i,x in enumerate(cols):
        out[:,x,:]+=vertical[:,i,:];coverage[:,x]+=1
    return out,coverage
def light_sources(frame,grid):
    lum=grid@np.array([.2126,.7152,.0722],np.float32)
    smooth=gaussian_filter(lum,.65)
    # Absolute high code levels plus relative brightness. Proposals may be reflecting surfaces.
    threshold=max(.20,float(np.percentile(smooth,91))*.88)
    mask=binary_fill_holes(binary_closing(smooth>=threshold,iterations=1))
    # Closing can discard border-connected source cells; preserve the original threshold mask.
    mask|=smooth>=threshold
    labels,count=label(mask)
    out=[]
    for i,sl in enumerate(find_objects(labels),1):
        if sl is None:continue
        sy,sx=sl; comp=labels[sl]==i; area=int(comp.sum())
        if area<2:continue
        yy,xx=np.nonzero(comp);yy+=sy.start;xx+=sx.start
        weights=lum[yy,xx];cx=float(np.average(xx+.5,weights=weights));cy=float(np.average(yy+.5,weights=weights))
        # Sample only component cells; use a native-pixel brightness threshold within those cells.
        cells=frame.reshape(GRID_H,CELL,GRID_W,CELL,3).transpose(0,2,1,3,4)
        pixels=cells[yy,xx].reshape(-1,3)
        lp=linrgb(pixels); yp=lp@np.array([.2126,.7152,.0722],np.float32)
        top=yp>=np.percentile(yp,65); raw=pixels[top];linear=lp[top]
        med=np.median(raw,axis=0); mean=np.mean(linear,axis=0);chroma=mean/max(1e-8,float(mean.sum()))
        clip=float(np.mean(raw.max(-1)>=250));whiteclip=float(np.mean(raw.min(-1)>=245))
        # Relative green-reference gains are meaningful only for a known neutral, nonclipped target.
        gains=None
        if clip<.05 and min(mean)>.025 and (float(mean.max())/float(mean.min()))<2.5:
            gains=[round(float(mean[1]/mean[0]),3),1.,round(float(mean[1]/mean[2]),3)]
        out.append({"x":round(cx*CELL,1),"y":round(cy*CELL,1),
            "box":[sx.start*CELL,sy.start*CELL,sx.stop*CELL,sy.stop*CELL],
            "area_cells":area,"brightness":round(float(weights.mean()),4),"peak":round(float(weights.max()),4),
            "rgb":med.round(1).tolist(),"chromaticity":chroma.round(4).tolist(),
            "clip":round(clip,4),"white_clip":round(whiteclip,4),"neutral_gains_if_neutral":gains,
            "rank_weight":float(weights.sum())})
    out.sort(key=lambda z:z["rank_weight"],reverse=True)
    for i,o in enumerate(out[:8],1):o["id"]=f"L{i}";o.pop("rank_weight")
    return out[:8],lum
def light_analyze(frame,x,y):
    grid=sample_grid(frame)
    row=min(GRID_H-1,max(0,y//CELL));col=min(GRID_W-1,max(0,x//CELL))
    horizontal,vertical=cross_forward(grid,[row],[col])
    # Complete 96-cross virtual scan. Every column and row participates, repeated rows are normalized.
    rows=np.arange(GRID_W)%GRID_H;cols=np.arange(GRID_W)
    h,v=cross_forward(grid,rows,cols)
    adj,count=cross_adjoint(h,v,rows,cols,grid.shape)
    reconstructed=adj/np.maximum(count[...,None],1)
    sources,lum=light_sources(frame,reconstructed)
    raw=frame.reshape(-1,3)
    # Full-frame percentile proxies after code-linearization.
    return {"state":"LIVE LIGHT FIELD PROXY","cross":[int((col+.5)*CELL),int((row+.5)*CELL)],
      "horizontal":horizontal[0].round(4).tolist(),"vertical":vertical[:,0].round(4).tolist(),
      "grid":np.round(lum,4).tolist(),"coverage":round(float(np.mean(count>0)),4),
      "sources":sources,"scene":{"median":round(float(np.median(lum)),4),"p95":round(float(np.percentile(lum,95)),4),
      "clip":round(float(np.mean(raw.max(-1)>=250)),4),"white_clip":round(float(np.mean(raw.min(-1)>=245)),4)},
      "cell_px":CELL,"scan_crosses":len(rows)}
def light_selftest():
    rng=np.random.default_rng(4);g=rng.normal(size=(GRID_H,GRID_W,3));rows=[1,20,20];cols=[3,40,80]
    h,v=cross_forward(g,rows,cols);a=rng.normal(size=h.shape);b=rng.normal(size=v.shape)
    adj,n=cross_adjoint(a,b,rows,cols,g.shape)
    assert np.allclose(np.sum(h*a)+np.sum(v*b),np.sum(g*adj))
    rows=np.arange(GRID_W)%GRID_H;cols=np.arange(GRID_W);h,v=cross_forward(g,rows,cols)
    adj,n=cross_adjoint(h,v,rows,cols,g.shape);assert np.all(n>0) and np.allclose(adj/n[...,None],g)
    im=np.zeros((H,W,3),np.uint8)+30;im[96:240,144:336]=[220,210,190];im[800:960,1500:1776]=[200,220,240]
    z=light_analyze(im,W//2,H//2);assert len(z["sources"])==2,z["sources"]
    assert z["coverage"]==1 and len(z["horizontal"])==96 and len(z["vertical"])==54
    print("Light field verified: adjoint identity, full coverage and two bright regions")
if __name__=="__main__": light_selftest()
