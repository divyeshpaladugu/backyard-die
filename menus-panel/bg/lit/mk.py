# t-<place>.png (from scene.py table-<place>) -> table-<place>.webp, the picture the Play page uses
from PIL import Image
import numpy as np,cv2
r=np.random.default_rng(1);yy,xx=np.mgrid[0:1688,0:780].astype(np.float32);E=1076
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
# tint of the shade on the legs, how blue to keep the paint, how far to dim it under the words
P={'backyard':((34,40,30),.36,.88),'frat-house':((16,20,62),.10,.74),'tailgate':((40,26,48),.30,.84),'beach':((70,40,50),.34,.76),'rooftop':((14,16,48),.36,1.0)}
u=(xx-390)/np.maximum(yy-700,1);s=np.zeros_like(u)
for k in np.arange(-6,7)*.36+.18:s+=np.exp(-((u-k)*np.maximum(yy-700,1)/(1.6+(yy-1040).clip(0)/130))**2)
def table(n):
    leg,keep,dim=P[n];t=cv2.imread(f't-{n}.png',-1).astype(np.float32);t=cv2.resize(t,(780,1688),interpolation=cv2.INTER_CUBIC)[...,[2,1,0,3]]
    al=np.clip(t[...,3:],0,255)/255;c=t[...,:3];wood=(yy>1078)&~((yy<1106)&((abs(xx-61)<36)|(abs(xx-720)<36)))
    l=c@np.array([.3,.59,.11],np.float32);blue=l[...,None]*np.array([.50,.92,2.35],np.float32)
    w=B(wood.astype(np.float32),2)[...,None];c=c*(1-keep*w)+blue*keep*w
    c=c*(1-w*(1-np.interp(yy,[1078,1200,1330,1688],[1,.5+dim/2,dim,dim*.94])[...,None]))
    c=c*(1-.3*B(s*wood,1.2))[...,None]
    p=B(c*al,1.7);q=B(al.astype(np.float32),1.7)[...,None]
    f=(np.exp(-((E-yy).clip(0)/30)**1.2)*(yy<=E+3)*.5)[...,None]*(1-q);A=q+f;C=(p+f*np.array(leg))/np.maximum(A,1e-4)+r.normal(0,1.1,yy.shape)[...,None]
    im=Image.fromarray(np.clip(np.concatenate([C,A*255],2),0,255).astype('uint8')).crop((0,940,780,1688));im.save(f'table-{n}.webp',quality=90)
    print(n,'#%02x%02x%02x'%tuple(int(v) for v in np.asarray(im)[-6:,:,:3].mean((0,1))))
if __name__=='__main__':
    for n in P:table(n)
