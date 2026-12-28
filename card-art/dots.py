"""Paints the dots on a blank die: each side is given by its four corners, so the dots are centered and in perspective.
A real die: touching sides are never equal and never add up to 7."""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
P={1:[(.5,.5)],2:[(.25,.25),(.75,.75)],3:[(.25,.25),(.5,.5),(.75,.75)],4:[(.27,.27),(.27,.73),(.73,.27),(.73,.73)],
   5:[(.25,.25),(.25,.75),(.75,.25),(.75,.75),(.5,.5)],6:[(.27,.22),(.27,.5),(.27,.78),(.73,.22),(.73,.5),(.73,.78)]}
def warp(q):
    """unit square (0,0)(1,0)(1,1)(0,1) to the four corners"""
    A=[];B=[]
    for (u,v),(x,y) in zip(((0,0),(1,0),(1,1),(0,1)),q):A+=[[u,v,1,0,0,0,-u*x,-v*x],[0,0,0,u,v,1,-u*y,-v*y]];B+=[x,y]
    h=np.append(np.linalg.solve(np.array(A,float),np.array(B,float)),1).reshape(3,3)
    return lambda u,v:(lambda p:(p[0]/p[2],p[1]/p[2]))(h@(u,v,1))
def paint(im,sides,r=.105,ink=(22,19,20),alpha=1,seed=1):
    """sides: [(number, [four corners]), ...]"""
    n=[s[0] for s in sides];assert len(set(n))==len(n) and all(a+b!=7 for i,a in enumerate(n) for b in n[i+1:]),n
    rng=np.random.default_rng(seed);S=4;m=Image.new('L',(im.width*S,im.height*S));d=ImageDraw.Draw(m)
    for num,q in sides:
        w=warp(q)
        for u,v in P[num]:
            R=r*(1.45 if num==1 else 1);a=np.linspace(0,2*np.pi,72,endpoint=False);k=rng.normal(size=4)*.005
            rr=R*(1+k[0]*np.cos(2*a)+k[1]*np.sin(3*a)+k[2]*np.cos(5*a)+k[3]*np.sin(7*a))
            d.polygon([tuple(c*S for c in w(u+s*np.cos(t),v+s*np.sin(t))) for s,t in zip(rr,a)],fill=255)
    m=m.resize(im.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(.35))
    if alpha<1:m=m.point(lambda v:int(v*alpha))
    im.paste(Image.new('RGB',im.size,ink),(0,0),m);return im
