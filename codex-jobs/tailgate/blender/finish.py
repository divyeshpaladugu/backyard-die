"""Texture-space finishing for the cached Cycles bake. No camera data is used."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

def surface_masks(h,size):
    # Map low-light floors to individual materials. In particular, dark
    # door panels need a lower floor than the surrounding painted wood.
    p=h['p'].reshape(-1,3,3)
    x,y,z=p.mean(1).T
    uv=np.floor(h['uv'].reshape(-1,3,2)*[size,-size]+[0,size]).astype('i')
    def footprint(mask):
        im=Image.new('L',(size,size))
        draw=ImageDraw.Draw(im)
        for face in uv[mask]:
            draw.polygon(face.ravel().tolist(),255)
        return np.asarray(im.filter(ImageFilter.MaxFilter(3)))>0
    trim=(p[:,:,2]<-20).all(1)
    door=(abs(x+1.55)<1.12)&(y>1.72)&(y<6.6)&(z>-23.48)&(z<-23.21)
    raised=door&(z> -23.336)&(z< -23.286)
    center=door&(z>=-23.286)
    couch=(x<-7)&(x>-15)&(z>-15)&(z<-7)&(y<2.25)
    masonry=(z>=-19.7)&(z<-16.66)&(y<1.51)
    return [footprint(q) for q in (trim,door,raised,center,couch,masonry)]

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
    paint,door,raised,center,couch,masonry=surface_masks(h,len(raw))
    # Keep enclosed seams in ambient shadow without black lines. Preserve
    # the step in brightness from the bevel to the center of each panel.
    covered=raw.max(2)>0
    raw[covered]=np.maximum(raw[covered],[18,15,11])
    for mask,floor in [(paint & ~door,[43,40,33]),(door & ~raised & ~center,[34,37,33]),
                       (raised,[16,19,16]),(center,[29,33,29]),
                       (couch,[62,48,36]),(masonry,[96,78,65])]:
        raw[mask]=np.maximum(raw[mask],floor)
    paint &= ~door
    rgb=denoise(raw,paint)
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
