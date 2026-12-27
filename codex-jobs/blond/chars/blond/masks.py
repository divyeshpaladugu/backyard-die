"""Picture-space boundaries in the 453 x 980 views."""
import numpy as np, cv2
from PIL import Image

def hair(rgb):
    h,s,v=cv2.split(cv2.cvtColor(cv2.GaussianBlur(rgb,(0,0),1.15),cv2.COLOR_RGB2HSV))
    y,x=np.indices(h.shape)
    # Straw highlights lose saturation, deep grooves shift toward brown.
    gold=((h>=13)&(h<28)&(s>89)|(h>=15)&(h<27)&(s>48))|((h>=10)&(h<25)&(v<146)&(s>70))
    return (y<81)|((y<237)&(cv2.medianBlur(gold.astype('u1'),7)>0))

def lab(view):
    a=np.array(Image.open(view+'.png'));rgb=a[...,:3]
    h,s,v=cv2.split(cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV))
    y,x=np.indices(h.shape);m=a[...,3]>210
    def poly(points):
        return cv2.fillPoly(np.zeros_like(h),[np.array(points,np.int32)],1)>0
    L=np.zeros_like(h)
    L[y<259]=1
    L[(y>=259)&(y<533)]=3
    L[(y>=533)&(y<639)]=5
    L[y>=639]=6
    teal=(h>=66)&(h<118)
    L[(y>515)&(y<650)&teal]=5
    L[(y>522)&(y<543)&~teal]=3
    L[(y>620)&~teal]=6
    if view=='side':
        neck=poly([(0,0),(452,0),(452,242),(284,242),(275,226),(255,230),
                   (237,238),(218,250),(200,263),(183,280),(0,280)])
        L[(y<285)&~neck]=3;L[neck]=1
        arm=poly([(236,381),(244,375),(276,371),(292,376),(294,419),
                  (274,473),(251,527),(253,560),(248,618),(230,630),
                  (190,636),(180,589),(191,550),(212,524),(232,443),(244,412)])
        L[arm]=4
        L[(y>=278)&(y<374)&(x<np.interp(y,[278,305,320,356,374],[187,181,173,161,168]))]=2
        shoe=poly([(0,870),(224,870),(216,885),(236,906),(248,901),(268,899),
                   (276,882),(452,882),(452,979),(0,979)])
    else:
        front=view=='front';u=np.abs(x-(226.5 if front else 225.5))
        if front:
            L[(y>218)&(y<306)]=3
            boundary=np.interp(y,[218,232,247,270,286,302],[88,40,39,32,15,0])
            L[(y<302)&(u<boundary)]=1
            L[(y<=233)&(u>=40)&((h>=8)&(h<32))]=1
            cord=np.interp(y,[246,270,288,309,324,355],[39,32,31,35,36,35])
            L[(y>244)&(y<359)&(np.abs(np.abs(x-225)-cord)<4.5)]=2
            L[(np.abs(x-225)<37)&(y>351+.19*(36-np.abs(x-225)))&(y<373)]=2
        else:
            L[(y>222)&(y<260)&((h<8)|(h>26)|(y>235))]=3
        arm=(u>np.interp(y,[360,375,389,410,510,650],[158,126,94,98,126,129]))
        L[arm&(y>360)&(y<650)]=4
        shoe=(y>882)&((u<54)|(u>82)|(y>np.interp(u,[54,66,78,84],[893,901,887,883])))
        if front:shoe|=(y>873)&(u>68)&(u<90)&(h>=9)&(v<160)
    L[shoe]=7
    L[~m]=0
    return rgb,L
