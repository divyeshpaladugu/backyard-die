"""Texture-space finishing for the cached Cycles bake. No camera data is used."""
import numpy as np
from PIL import Image

def denoise(rgb,paint):
    # Small bilateral filter. Keep grain, knots, dark joints and shadow edges.
    h,w=paint.shape
    data=np.pad(rgb,((2,2),(2,2),(0,0)),mode='edge')
    total=rgb.copy()
    weights=np.ones((h,w),'f')
    for y in range(-2,3):
        for x in range(-2,3):
            d=x*x+y*y
            if not d or d>5: continue
            b=data[2+y:2+y+h,2+x:2+x+w]
            q=(b-rgb)
            delta=np.einsum('ijk,ijk->ij',q,q)
            a=np.exp(-delta/(3*2*14**2)-d/3.2)
            total+=b*a[...,None]
            weights+=a
    strength=np.where(paint,1.,.35).astype('f')
    return rgb+(total/weights[...,None]-rgb)*strength[...,None]

def finish_hard(h,path):
    raw=np.array(Image.open(path+'hard.png').convert('RGB'),dtype='f')
    covered=raw.max(2)>0
    raw[covered]=np.maximum(raw[covered],[18,15,11])
    rgb=denoise(raw,covered)
    # Fill unused black space from nearby colors at progressively coarser
    # levels. Prevent black borders appearing as the phone selects lower mips.
    mask=rgb.max(2)>0
    levels=[]
    small=rgb
    while not mask.all() and len(mask)>1:
        levels.append((small,mask))
        n=len(mask)//2
        count=mask.reshape(n,2,n,2).sum((1,3))
        small=small.reshape(n,2,n,2,3).sum((1,3))/np.maximum(1,count[...,None]).astype('f')
        mask=count>0
    while levels:
        large,mask=levels.pop()
        img=Image.fromarray(np.round(small).astype('u1'))
        fill=np.asarray(img.resize((len(large),len(large)),Image.Resampling.BILINEAR))
        large[~mask]=fill[~mask]
        small=large
    Image.fromarray(np.clip(np.round(small),0,255).astype('u1')).save(path+'things.png')

