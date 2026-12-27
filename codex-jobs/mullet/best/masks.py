"""Picture regions in the 525 x 991 cutouts. Hair and skin share part 1."""
import numpy as np,cv2
from PIL import Image
from functools import lru_cache
@lru_cache(None)
def areas(view):
    a=np.array(Image.open(view+'.png'));rgb=a[...,:3]
    y,x=np.indices(a.shape[:2]);m=a[...,3]>200
    L=np.zeros(m.shape,np.uint8)
    def poly(p):
        z=np.zeros_like(L);cv2.fillPoly(z,[np.array(p,np.int32)],1)
        return z>0
    def path(p):
        return np.interp(x,*np.array(p).T)
    L[m]=6
    if view=='side':
        L[m&(y<708)]=5
        L[m&(y<551)]=3
        arm=poly([(271,403),(285,395),(308,391),(332,394),(337,415),(339,433),
          (322,479),(292,537),(293,573),(285,625),(245,641),(218,638),
          (215,598),(223,567),(248,525),(258,470),(272,421)])
        L[m&arm]=4
        edge=path([(210,256),(231,254),(253,240),(284,224),(313,234),(333,242),(355,260)])
        L[m&(y<edge)]=1
        visor=poly([(120,97),(185,97),(201,68),(222,79),(273,97),(348,132),
                    (340,155),(295,137),(247,120),(231,124),(175,136),(120,136)])
        curls=(y<101)|poly([(236,116),(279,120),(302,143),(354,149),(400,123),(400,270),(343,270),
                 (295,226),(280,213),(282,180),(291,167),(292,149),(284,141),
                 (268,142),(257,151),(252,167),(246,163),(242,143)])
    else:
        back=view=='back';u=np.abs(x-(262 if back else 264))
        L[m&(y<708)]=5
        L[m&(u>146)&(y<647)]=4
        hem=(555 if back else 554)-np.clip(u/120,0,1)**2*(3 if back else 9)
        sleeve=(y<394-.36*(u-150))&(u>108)
        L[m&(((u<np.interp(y,[380,414,495,550],[113,111,114,123]))&(y<hem))|sleeve)]=3
        if back:
            L[m&(y<np.interp(u,[0,30,65,91],[255,251,242,235]))]=1
            visor=(y>np.interp(u,[0,27,48,65,72],[141,140,132,121,112]))&(y<np.interp(u,[0,34,54,68,72],[158,156,151,142,131]))&(u<71)
            curls=np.ones_like(m)
        else:
            L[m&(y<np.interp(u,[0,29,42,49,60,76,92],[293,269,254,226,230,241,230]))]=1
            visor=(y>np.interp(u,[0,26,44,57,67,71],[69,73,80,90,102,117]))&(y<np.interp(u,[0,19,40,55,64,71],[104,106,115,126,130,127]))&(u<71)
            curls=(y<97)|(u>np.interp(y,[100,122,142,165,186,210,234],[47,50,54,55,55,52,47]))
            curls&=~((u<75)&(u>60)&(y>142)&(y<184))
    if view!='back':
        b_rgb=rgb[...,2]
        visor&=b_rgb>105
        visor&=(rgb[...,0].astype(int)-b_rgb<62)
    if view=='side':
        visor|=poly([(143,107),(157,117),(171,122),(186,126),(186,132),(167,130),(150,123)])
    L[(L==1)&visor]=2
    r,g,b=rgb.astype(int).transpose(2,0,1)
    L[m&(y>889)&((b>r-6)|(r<84))]=7
    return rgb,L,curls&(L==1)
def lab(view):
    return areas(view)[:2]

def hair(rgb):
    # Registered cutouts separate lit curls from shaded skin under the brim.
    for name in ('front','back','side'):
        picture,_,curls=areas(name)
        if rgb is picture:return curls
    r,g,b=cv2.GaussianBlur(rgb,(0,0),1).astype(int).transpose(2,0,1)
    return cv2.medianBlur(((r<121)&(r-g<39)).astype(np.uint8),7)>0
