"""Offline RGB intensity centroid detector, not a calibrated pose estimator.
Accepts packed RGB8, with explicit thresholds; does not access a camera.
A single component is never assumed to identify a specific LED.
"""
from collections import deque

def blobs(rgb, width, height, *, channel=0, threshold=180, separation=30, min_pixels=2):
    if width<=0 or height<=0 or len(rgb)!=width*height*3 or channel not in range(3) or not 0<=threshold<=255 or not 0<=separation<=255 or min_pixels<1:
        raise ValueError("invalid image or thresholds")
    mask=bytearray(width*height)
    for i in range(width*height):
        p=rgb[3*i:3*i+3]
        mask[i]=p[channel]>=threshold and p[channel]-max(p[j] for j in range(3) if j!=channel)>=separation
    out=[]
    for seed in range(len(mask)):
        if not mask[seed]:continue
        mask[seed]=0;q=deque([seed]);n=0;sw=sx=sy=0
        while q:
            i=q.popleft();x=i%width;y=i//width;w=rgb[3*i+channel]
            n+=1;sw+=w;sx+=w*x;sy+=w*y
            for j in ((i-1 if x else -1),(i+1 if x+1<width else -1),(i-width if y else -1),(i+width if y+1<height else -1)):
                if j>=0 and mask[j]:mask[j]=0;q.append(j)
        if n>=min_pixels and sw:out.append({"channel":"RGB"[channel],"pixels":n,"centroid_px":[sx/sw,sy/sw],"intensity_sum":sw,"emitter_id":None})
    return sorted(out,key=lambda b:b["intensity_sum"],reverse=True)
