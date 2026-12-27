import numpy as np,cv2
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,binary_erosion as er
from masks import lab
from even import even
import json;VW=json.load(open('../views.json'))
d=np.load('maps.npz');pos,nor,pid=d['pos'],d['nor'],d['pid'];T=pid.shape[0]
X=pos[...,0];Y=VW['ground']-pos[...,2];Z=-pos[...,1];n=nor/np.maximum(np.linalg.norm(nor,axis=2,keepdims=True),1e-6);nx,nz=n[...,0],-n[...,1]
sg=np.where(X<0,-1,1)
HI=VW.get('hi',1.)  # views/hi holds the picture at full size, HI times larger than the shape units
V=dict(front=(X+VW['cx_front'],Y,nz),back=(VW['cx_back']-X,Y,-nz),side=(VW['z0_side']-Z,Y,nx*sg))
# side view of the shoulder and body is mostly hidden by the arm there
SW={1:1.,2:1.,3:1.,4:1.,5:.0,6:.9,7:1.}
col=np.zeros((T,T,3),'f4');W=np.zeros((T,T),'f4')
for name,(sx,sy,f) in V.items():
    raw,L=lab(name);rgb=even(raw,L,lab);gain=(rgb.astype('f4')+1)/(raw.astype('f4')+1)
    for p in range(1,8):
        i=pid==p;k=er(L==p,iterations={1:4,2:3,7:1}.get(p,8))
        if not i.any() or not k.any():continue
        # colours of this part spread outward so nothing else can bleed in
        if HI!=1:big=np.array(Image.open(f'../views/hi/{name}.png'))[...,:3];big=np.clip(big*cv2.resize(gain,big.shape[1::-1]),0,255).astype(np.uint8);k=cv2.resize(k.astype(np.uint8),big.shape[1::-1],interpolation=cv2.INTER_NEAREST)>0
        else:big=rgb
        ix=edt(~k,return_distances=False,return_indices=True);fill=big[ix[0],ix[1]];far=edt(~k)/HI;sm=cv2.GaussianBlur(fill,(0,0),4*HI);a=np.clip((far-1)/6,0,1)[...,None];fill=(fill*(1-a)+sm*a).astype(np.uint8)
        c=cv2.remap(fill,(sx*HI).astype('f4'),(sy*HI).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f4')
        w=np.clip(f+.15,0,1)**({1:7,2:5}.get(p,4))+1e-6
        if name=='side':w=w*SW[p]
        if name=='side' and p==1:w=w*np.where(Y>258,.0,1)*(1-.97*np.clip((Z-28)/14,0,1)*np.clip((60-np.abs(X))/8,0,1)*(Y<182))
        if name!='side' and p==1:w=w*(1-.9*np.clip((np.abs(X)-58)/6,0,1)*(np.abs(nx)>.55))
        if name=='side' and p==3:w=w*np.clip((np.abs(X)-118)/14,0,1)*np.clip((400-Y)/25,0,1)
        
        if p==7 and VW.get('flat_shoes',1):c=c*0+np.where(Y>936,1,0)[...,None]*np.array([74,60,46],'f4')+np.where(Y>936,0,1)[...,None]*np.array([98,84,64],'f4')
        w=w*i;col+=c*w[...,None];W+=w
col/=np.maximum(W,1e-9)[...,None];tex=np.clip(col,0,255).astype(np.uint8)
ix=edt(pid==0,return_distances=False,return_indices=True);tex=tex[ix[0],ix[1]]
Image.fromarray(tex).save('tex.png');print('ok')
