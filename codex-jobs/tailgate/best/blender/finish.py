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
    grass_detail(rgb,h,path)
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

def grass_detail(rgb,h,path):
    """Restore blade and straw variation lost to bake filtering at the
    lawn boundary. Only the y=0 pasture quads use this texture pass.
    Sample the same two tile scales as the game. Keep shadows and broad
    color variation in the bake, adding only the high spatial frequencies.
    """
    tile = np.asarray(Image.open(path+'tile.png'),dtype='f')[::-1,:,:2]/255
    n=len(tile)
    # Use local tile differences so the added grain has zero mean even in
    # the middle of a large straw patch or patch of bare earth.
    local=sum(np.roll(tile,(a,b),axis=(0,1)) for a,b in
              ((-9,3),(9,-3),(-3,-9),(3,9),(-6,6),(6,-6),(6,6),(-6,-6)))/8
    grain=tile-local
    def texture(u,v):
        return grain[np.floor(n*v).astype(int)%n,np.floor(n*u).astype(int)%n]
    pts=h['p'].reshape(-1,3,3)
    uv=h['uv'].reshape(-1,3,2)*[len(rgb),-len(rgb)]+[0,len(rgb)]
    field=(pts[:,:,1]==0).all(1)&(np.abs(pts[:,:,0]).max(1)>16)
    for pos,triangle in zip(pts[field],uv[field]):
        x0,y0=np.floor(triangle.min(0)).astype(int)
        x1,y1=np.ceil(triangle.max(0)).astype(int)
        i,j=np.mgrid[y0:y1,x0:x1]
        a,b,c=triangle
        u,v=np.stack([j+.5-a[0],i+.5-a[1]],-1).reshape(-1,2).dot(np.linalg.inv([b-a,c-a])).T
        mask=(u>=0)&(v>=0)&(u+v<=1)
        i,j=i.ravel()[mask],j.ravel()[mask]
        x,_,z=(pos[0]+u[mask,None]*(pos[1]-pos[0])+v[mask,None]*(pos[2]-pos[0])).T
        close=texture(x/6,z/6)
        broad=texture(z/17+.3,x/17+.3)
        green=close[:,0]+.8*broad[:,0]
        dirt=close[:,1]+.6*broad[:,1]
        contrast=np.stack([.62*green+.24*dirt,.40*green+.19*dirt,
                           .68*green+.29*dirt],axis=1)
        dist=np.maximum(abs(x),abs(z-3))
        # Softer as texel footprints grow on the distant strips.
        fade=np.interp(dist,[17.5,23.,30.,50.,76.],[.52,.45,.32,.20,.08])
        rgb[i,j]*=np.clip(1+fade[:,None]*contrast,.63,1.39)
