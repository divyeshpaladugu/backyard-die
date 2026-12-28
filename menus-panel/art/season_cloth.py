import numpy as np
from PIL import Image,ImageDraw
import math
def bird(d,x,y,s,c,f=1):
    q=lambda a,b:(x+f*a*s,y+b*s)
    d.ellipse([min(q(-5,-4)[0],q(7,5)[0]),y-4*s,max(q(-5,-4)[0],q(7,5)[0]),y+5*s],fill=c)
    P=[(-4,0),(-7,-3),(-6.5,-6),(-4,-8),(-3.4,-11),(-5.4,-13),(-7.6,-12)];d.line([q(*p) for p in P],fill=c,width=round(2.1*s),joint='curve')
    d.ellipse([q(-6.6,0)[0]-1.9*s,y-14.6*s,q(-6.6,0)[0]+1.9*s,y-10.8*s],fill=c);d.polygon([q(-8,-12.8),q(-10.6,-9.6),q(-7.4,-11)],fill=c);d.polygon([q(5,-2),q(10,-3),q(6,3)],fill=c)
    d.line([q(1,4),q(1,14)],fill=c,width=round(1.1*s));d.line([q(3,4),q(3,8),q(-.5,9.5)],fill=c,width=round(1.1*s),joint='curve')
def tile(S=512,bg='#ff6a9b',c='#fff3e2',n=2):
    im=Image.new('RGB',(S,S),bg);d=ImageDraw.Draw(im);u=S/n
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            for ox,oy,f,k in((.27,.3,1,c),(.77,.8,-1,'#ffd3e2')):bird(d,(i+ox)*u,(j+oy)*u,u/43,k,f)
    return im
def sheet(p):tile(512,n=3).save(p);return p
