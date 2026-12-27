"""Projection regions. Labels 8–10 separate materials within a game part."""
import numpy as np
import cv2
from PIL import Image

def hair(rgb):
    r,g,b=cv2.split(cv2.GaussianBlur(rgb,(0,0),1.2).astype('f4'))
    return cv2.medianBlur(((r<49)&(r-b<27)).astype('uint8'),5)>0

def lab(view):
    a=np.array(Image.open(view+'.png'))
    rgb=a[...,:3].copy()
    y,x=np.indices(a.shape[:2]);L=np.zeros(x.shape,np.uint8)
    r,g,b=rgb.astype(int).transpose(2,0,1)
    white=(b>99)&(r-b<63)
    def poly(points):
        return cv2.fillPoly(np.zeros_like(L),[np.int32(points)],1)>0
    if view=='side':
        L[y<270]=1
        L[poly([(140,263),(185,255),(235,219),(281,203),(337,215),(344,530),(130,532)])]=3
        L[poly([(154,531),(325,529),(327,643),(140,643)])]=5
        L[y>=643]=6
        L[poly([(227,376),(248,366),(286,364),(310,369),(304,430),(285,478),
                (253,540),(256,582),(244,625),(213,639),(183,635),(181,604),(176,598),
                (187,559),(209,529),(222,486),(229,445),(241,412)])]=4
        L[(y>=803)]=9
        L[poly([(90,875),(209,875),(222,864),(253,896),(277,894),
                (293,878),(340,868),(340,980),(90,980)])]=7
        L[(y<140)&white]=2
        L[(y<180)&(x>=262)&white]=2
        L[poly([(140,112),(162,115),(238,120),(239,127),(163,124),
                (175,155),(149,152)])]=0
        L[poly([(226,130),(238,121),(254,129),(255,155),(240,170),(221,168)])]=10
        L[(x>250)&(y>130)&(y<251)&(r-g>40)&(g>b*1.45)]=0
    else:
        back=view=='back'
        dx=np.abs(x-(233.5 if back else 234))
        L[y<290]=1
        L[(y>=290)]=4
        L[(y>=530)&(dx<119)]=5
        L[(y>=646)]=6
        L[(y>= (804 if back else 800))]=9
        L[(y>= (881 if back else 873))]=7
        hem=532-5*(dx/107)**2 if back else 535-9*(dx/107)**2
        neck=208 if back else np.maximum(202,278-1.27*dx)
        sleeve=382-.265*(dx-100)
        sh=(y>=neck)&(y<=hem)&((dx<=np.interp(y,[360,407,477,531],[102,97,100,108]))|(y<=sleeve))
        L[sh]=3
        L[(y<180)&white]=2
        L[(dx>=57)&(y>=124)&(y<=171)&~white]=10
        L[(dx>49)&(y>165)&(y<218)&(r-g>42)&(g>b*1.35)]=0
        if not back:
            L[(y<159)&(y>109)&(dx<58)&((y<127)|((dx>=6)&(y<159)))]=0
            L[(dx>53)&(dx<63)&(y>113)&(y<129)]=0
        else:
            L[(y>215)&(y<249)&(dx<62)&(g>b*1.3)&(r>g*1.4)]=0
    L[white&(y>201)&(y<386)]=8
    L[(L==3)&(r-g<45)&(y<271)]=0
    L[(L==1)&(y>210)&(r>145)&(r>g*1.9)]=0
    L[a[...,3]<220]=0
    return rgb,L
