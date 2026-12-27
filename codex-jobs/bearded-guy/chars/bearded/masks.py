import numpy as np,cv2
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt, binary_opening as bo, binary_erosion as er
def lab(view):
    a=np.array(Image.open(view+'.png'));rgb=a[...,:3];h,s,v=[c.astype(int) for c in cv2.split(cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV))]
    H,W=h.shape;y=np.arange(H)[:,None]*np.ones((1,W),int);x=np.arange(W)[None]*np.ones((H,1),int);m=a[...,3]>200
    L=np.zeros((H,W),np.uint8);red=((h<=4)|(h>=172))&(s>112)
    red=bo(red,iterations=2)
    olive=((h>=17)&(h<=60))
    L[m&(y<262)]=1;L[m&(y<152)&(olive|(s<75)&(v<120)|(v<60))]=2
    L[m&(y>=640)]=6;L[m&(y>=262)&(y<660)]=4
    L[m&(y>=540)&(y<697)&olive]=5
    L[m&(y>205)&(y<592)&red]=3
    L[m&(y>=890)&(((s<115)&(v<150)&(h>9))|(v<95))]=7
    def poly(p): z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.array(p,np.int32)],1);return z>0
    if view!='side':
        c=336 if view=='front' else 338
        half=[(336,337),(312,300),(288,262),(281,228),(268,236),(245,246),(200,260),(178,280),(118,374),(198,425),(212,398),(205,549),(240,573),(290,585),(336,591)]
        if view=='back':half=[(336,212),(290,213),(264,243)]+half[5:-3]+[(240,570),(280,584),(336,587)]
        p=[(q[0]-336+c,q[1]) for q in half]+[(c+336-q[0],q[1]) for q in half[::-1]];sh=poly(p)&(a[...,3]>200)
        L[(L==3)]=4;L[(L==4)&(np.abs(x-c)<120)&(y<360)]=1
        if view=='back':L[(L==1)&(y>215)]=0
        L[(L!=0)&~sh&(y>=262)&(np.abs(x-c)>118)&(y<660)&(L!=5)]=4;L[sh]=3
        L[(np.abs(x-c)<62)&(y>112)&(L==2)&((view=='front'))]=1
        L[(L==4)&(np.abs(x-c)<134)&(y>540)]=0
    else:
        arm=poly([(196,404),(230,388),(277,390),(279,440),(258,485),(222,545),(214,600),(208,642),(120,652),(117,600),(140,550),(165,520),(180,460),(190,425)])
        neck=poly([(0,0),(330,0),(330,205),(253,212),(200,236),(155,259),(135,268),(0,268)])
        L[m&(y<270)&~neck]=3;L[(L==2)&neck&(y>118)&(x<130)]=1
        L[m&(y>=262)&(y<590)&~neck&~olive]=3;L[arm&m]=4;L[(L==4)&~arm]=0
        L[(L==5)&arm]=4
    L[m&(y<42)]=2
    return rgb,L
if __name__=='__main__':
    P=np.array([[255,255,255],[255,170,120],[60,90,30],[200,0,0],[255,210,0],[0,140,140],[180,90,255],[0,0,0]],np.uint8)
    Image.fromarray(np.hstack([P[lab(v)[1]] for v in('front','side','back')])).save('lab.png')

def ear_contours(view):
    # Interior limits of the helix at each row, excluding the sideburn.
    if view=='side':
        return [(131,201,207),(134,196,212),(139,192,215),(144,195,216),
                (151,190,216),(157,190,214),(164,190,211),(170,191,206),
                (175,192,200),(177,193,196)]
    # The lit front edge of the left ear.
    return [(133,260,260),(138,257,262),(145,256,263),(150,257,266),
            (158,258,267),(166,260,268),(171,263,268),(174,266,268)]
