import numpy as np,cv2
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,binary_erosion as er
from masks import lab
from even import even
from guy import S,sole_y
import json;VW=json.load(open('../views.json'))
d=np.load('maps.npz');pos,nor,pid=d['pos'],d['nor'],d['pid'];T=pid.shape[0]
X=pos[...,0];Y=VW['ground']-pos[...,2];Z=-pos[...,1];n=nor/np.maximum(np.linalg.norm(nor,axis=2,keepdims=True),1e-6);nx,nz=n[...,0],-n[...,1]
ax=np.abs(X);region=d["region"]
sg=np.where(X<0,-1,1)
HI=VW.get('hi',1.)  # views/hi holds the picture at full size, HI times larger than the shape units
V=dict(front=(X+VW['cx_front'],Y,nz),back=(VW['cx_back']-X,Y,-nz),side=(VW['z0_side']-Z,Y,nx*sg))
# side view of the shoulder and body is mostly hidden by the arm there
SW={1:1.,2:1.,3:1.,4:1.,5:.0,6:.9,7:1.}
col=np.zeros((T,T,3),'f4');W=np.zeros((T,T),'f4')
for name,(sx,sy,f) in V.items():
    raw,L=lab(name);rgb=even(raw,L,lab);gain=(rgb.astype('f4')+1)/(raw.astype('f4')+1)
    for p in (1,3,4,5,6,7):
        i=pid==p;k=er(L==p,iterations={1:2,2:1,3:2,4:3,5:2,6:2,7:1}.get(p,3))
        if not i.any() or not k.any():continue
        # colours of this part spread outward so nothing else can bleed in
        if HI!=1:big=np.array(Image.open(f'../views/hi/{name}.png'))[...,:3];big=np.clip(big*cv2.resize(gain,big.shape[1::-1]),0,255).astype(np.uint8);k=cv2.resize(k.astype(np.uint8),big.shape[1::-1],interpolation=cv2.INTER_NEAREST)>0
        else:big=rgb
        ix=edt(~k,return_distances=False,return_indices=True);fill=big[ix[0],ix[1]];far=edt(~k)/HI;sm=cv2.GaussianBlur(fill,(0,0),4*HI);a=np.clip((far-1)/6,0,1)[...,None];fill=(fill*(1-a)+sm*a).astype(np.uint8)
        tx,ty=sx,sy
        if p==3 and name=='side':
            # Along the torso use the unobstructed strip beside the arm.
            tx=sx-np.clip((sx-182)*.72,0,66)*np.clip((Y-363)/35,0,1)
        if p==7:
            base=sole_y(Z)
            # Match the stripe on the near boat shoe to the sole geometry.
            if name=='side':
                bottom=np.interp(Z,[-65,-45,-15,12,48,75,85],[932,940,944,948,951,950,944])
                ty=bottom-1+(Y-base)*.76
                tx=np.clip(sx,150,284)
            elif name=='front':
                # The pale sole is intact along the front toe. The cutout
                # clips the light stripe in the other two views.
                stripe=S(-9,-6.5,Y-base)
                tx=tx+(319-.15*Z-tx)*stripe
                ty=ty+(950+.52*(Y-base)-ty)*stripe
            else:
                ty=sy-5
        c=cv2.remap(fill,((tx+.5)*HI-.5).astype('f4'),((ty+.5)*HI-.5).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f4')
        w=np.clip(f+.15,0,1)**({1:7,2:5}.get(p,4))+1e-6
        if name=='side':
            w=w*SW[p]
            if p==6: w=np.maximum(w,.85*S(.12,.55,-f))
            if p==4: w=np.maximum(w,.55*S(.25,.8,-f)*S(561,530,Y))
        if p==1:
            # Keep eyes, brows and mouth together even at grazing incidence.
            face=S(75,91,Y)*S(242,223,Y)*S(-22,9,Z)
            cheek=S(34,52,ax)*S(67,39,Z)
            cheek=np.maximum(cheek,S(185,211,Y)*S(16,39,ax)*S(65,31,Z))
            cheek=np.maximum(cheek,S(.45,.7,nx*sg)*S(58,42,Z)*S(150,175,Y))
            if name=='front': ww=1-cheek
            if name=='side': ww=cheek
            if name=='back': ww=0
            w=w*(1-face)+ww*face
            nose=S(138,150,Y)*S(190,183,Y)*S(17,12,ax)*S(63,68,Z)*S(.45,.8,nx*sg)
            w=w*(1-nose)+nose*(name=='side')
            if name=='side': w*=S(279,255,Y)
            if name=='back': w*=S(-9,-33,Z)
            # Side projection follows the visible plane of the nose.
            wing=0*S(149,166,Y)*S(184,174,Y)*S(2,12,ax)*S(25,16,ax)*S(64,75,Z)
            w=w*(1-wing)+wing*(name=='side')
            # Use the unobstructed back locks all the way to the lower tips.
            nape=S(195,222,Y)*S(-15,-42,Z)*S(21,38,ax)
            w=(1-nape)*w+nape*(name=='back')
            ear_front=.85*S(-15,-5,Z)*S(.05,.75,nz)
            w=np.where(region==1,ear_front if name=='front' else (1-ear_front)*(name=='side'),w)
        if name=='side' and p==3:
            w*=np.maximum(S(85,105,ax)*S(385,370,Y),.7*S(365,398,Y)*S(535,515,Y))
        if p==7:
            sole=S(-8,-6,Y-base)
            # Keep the lace bow continuous across the angled instep.
            bow=S(913,899,Y)*S(0,20,Z)
            w=w*(1-bow)+bow*(name=='front')
            w=w*(1-sole)+sole*(name=='front')
        w=w*i;col+=c*w[...,None];W+=w
# Thin tubing is narrower than the projection filter. Sample along the
# corresponding strips of cord, yellow temple and dark glass in the front photo.
m=pid==2
kind,t,q=d['surface'][m].T
u=np.select([kind<1.5,kind<2.5],[195.4+.55*q,188.4+.65*q],216-18*t)
v=np.select([kind<1.5,kind<2.5],[276+10*t,320+24*t],365-2*t+q*1.7)
source=np.array(Image.open('../views/hi/front.png'))[...,:3]
col[m]=cv2.remap(source,((u+.5)*HI-.5).astype('f4'),((v+.5)*HI-.5).astype('f4'),cv2.INTER_LINEAR).reshape(-1,3)
W[m]=1
col/=np.maximum(W,1e-9)[...,None];tex=np.clip(col,0,255).astype(np.uint8)
ix=edt(pid==0,return_distances=False,return_indices=True);tex=tex[ix[0],ix[1]]
Image.fromarray(tex).save('tex.png');print('ok')
