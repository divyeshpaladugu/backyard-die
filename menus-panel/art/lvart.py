# sticker art for the level options: a changing edge, and a stack that gets thicker
from PIL import Image,ImageFilter,ImageDraw,ImageChops
import numpy as np,glob,os
from scipy import ndimage as N
P=26;S=2
def hexs(h):return np.array([int(h[i:i+2],16) for i in(0,2,4)])
for f in glob.glob('site/cards/t/*.webp'):
    k=os.path.basename(f)[:-5];im=Image.open(f).convert('RGBA');W,H=im.size
    c=Image.new('RGBA',(W+2*P,H+2*P));c.paste(im,(P,P));A=np.array(c);al=A[...,3]/255
    d=N.distance_transform_edt(al<.5)   # outside distance
    yy,xx=np.mgrid[:A.shape[0],:A.shape[1]];g=xx+yy*.6
    def edge(kind,w=15):
        m=np.clip(w+.5-d,0,1)*(1)
        o=np.zeros(A.shape[:2]+(3,))
        if kind=='blue':o[:]=hexs('1f6dff')
        elif kind=='silver':
            t=(g//26)%4;o[:]=hexs('9aa7bf');o[t==1]=hexs('f4f7fc');o[t==2]=hexs('62718f')
        elif kind=='gold':
            t=(g//26)%4;o[:]=hexs('f0a800');o[t==1]=hexs('ffe680');o[t==2]=hexs('c97f00')
        elif kind=='holo':
            C=['ff5fa2','ffc814','5fe39a','3fd0ff','a06bff'];t=((g//22)%5).astype(int)
            for i,h in enumerate(C):o[t==i]=hexs(h)
        ink=np.clip(w+4.5-d,0,1);r=np.zeros(A.shape);r[...,:3]=hexs('0f1a3a')*(1-m[...,None])+o*m[...,None];r[...,3]=ink*255
        b=Image.fromarray(r.astype('uint8'));b.alpha_composite(c);return b
    for n in('blue','silver','gold','holo'):edge(n).save(f'site/cards/l/{k}-{n}.webp',quality=86)
    # stack: every level puts one more sticker underneath
    Q=70;c=Image.new('RGBA',(W+2*Q,H+2*Q));c.paste(im,(Q,Q))
    for L in range(1,9):
        st=8.5;n=L-1;q=Image.new('RGBA',c.size)
        sil=np.array(c)[...,3]
        for i in range(n,0,-1):
            dx=int(round(-i*st*.55));dy=int(round(i*st))
            m=Image.fromarray(sil)
            ink=Image.new('RGBA',q.size,(15,26,58,255));ink.putalpha(m)
            wh=Image.new('RGBA',q.size,((255,250,240,255) if i%2 else (190,204,232,255)));wh.putalpha(m)
            q.alpha_composite(Image.fromarray(np.roll(np.array(ink),(dy+2,dx),(0,1))));q.alpha_composite(Image.fromarray(np.roll(np.array(wh),(dy-1,dx),(0,1))))
        q.alpha_composite(c);q=q.crop(q.getbbox());q.save(f'site/cards/l/{k}-s{L}.webp',quality=86)
