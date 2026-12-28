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
    sand_detail(rgb,h,path)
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
    for name,y in [('breakers',16)]:
        strip=np.asarray(Image.open(path+name+'.png'))
        base=len(small)-y-len(strip)
        small[base-8:base+len(strip)+8]=np.pad(strip,((8,8),(16,16),(0,0)),mode='edge')
    Image.fromarray(np.clip(np.round(small),0,255).astype('u1')).save(path+'things.png')

def sand_detail(rgb,h,path):
    """Carry the ground tile over the atlas side of all four lawn edges.

    Bake filtering softens the small hollows. Restore the same world-space
    detail around the court, preserving the low-frequency lighting and the
    occlusion cast across the boundary. The dunes rise beyond these edges.
    """
    tile=np.asarray(Image.open(path+'tile.png'),dtype='f')[::-1,:,0]/255
    n=len(tile)
    # Average the tile over the neighbourhood lost to the atlas filter.
    # The broad sample spans more feet per texel and needs a smaller kernel.
    def residual(radius):
        local=sum(np.roll(tile,(round(radius*np.cos(a)),round(radius*np.sin(a))),
                          axis=(0,1)) for a in np.arange(12)*(np.pi/6))/12
        return tile-local
    fine,broad=residual(13),residual(5)
    def sample(data,u,v):
        s=u*n-.5
        t=v*n-.5
        x=np.floor(s).astype(int)
        y=np.floor(t).astype(int)
        a,b=s-x,t-y
        return ((1-a)*(1-b)*data[y%n,x%n]+a*(1-b)*data[y%n,(x+1)%n]+
                (1-a)*b*data[(y+1)%n,x%n]+a*b*data[(y+1)%n,(x+1)%n])
    pts=h['p'].reshape(-1,3,3)
    uv=h['uv'].reshape(-1,3,2)*[len(rgb),-len(rgb)]+[0,len(rgb)]
    # Only terrain has upward-facing triangles with a square foot
    # or more in plan. Exclude the separate sea strip and the lookout.
    normal=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
    field=(normal[:,1]>=1.99)&(pts[:,:,2].min(1)>=-30)
    x,y,z=pts.mean(1).T
    lookout=(abs(x+18.19)<3.5)&(abs(z+27.16)<3.5)&(y>1.)
    field&=~lookout
    field&=np.maximum(abs(pts[:,:,0]),abs(pts[:,:,2]-3)).min(1)<51
    used=np.zeros(rgb.shape[:2],bool)
    for pos,triangle in zip(pts[field],uv[field]):
        if triangle[:,1].max()>1600: continue
        x0,y0=np.floor(triangle.min(0)).astype(int)
        x1,y1=np.ceil(triangle.max(0)).astype(int)
        i,j=np.mgrid[y0:y1,x0:x1]
        a,b,c=triangle
        u,v=np.stack([j+.5-a[0],i+.5-a[1]],-1).reshape(-1,2).dot(np.linalg.inv([b-a,c-a])).T
        mask=(u>=0)&(v>=0)&(u+v<=1)&~used[i,j].ravel()
        i,j=i.ravel()[mask],j.ravel()[mask]
        x,_,z=(pos[0]+u[mask,None]*(pos[1]-pos[0])+v[mask,None]*(pos[2]-pos[0])).T
        used[i,j]=True
        grain=sample(fine,x/6,z/6)+.8*sample(broad,z/17+.3,x/17+.3)
        dist=np.maximum(abs(x)-17.5,abs(z-3)-20.5)
        fade=np.interp(dist,[0,2,6,12,24,30],[1,.95,.78,.54,.26,0])
        # Match the ground's contrast in sRGB after texture interpolation.
        relief=np.clip(grain*.52,-.21,.10)
        color=rgb[i,j]*(1+((relief-.004)*fade)[:,None])
        rgb[i,j]=np.minimum(color,202.)
