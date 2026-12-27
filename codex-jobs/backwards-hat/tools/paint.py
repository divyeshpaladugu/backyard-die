"""Project reference pixels only onto matching material regions."""
import numpy as np,cv2,json
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,binary_erosion as er
from masks import lab
from even import even
from guy import cuff,visor_y,loft,TOR,SL
VW=json.load(open('../views.json'))
d=np.load('maps.npz');pos,nor,pid=d['pos'],d['nor'],d['pid']
region=d['region'];surface=d['surface']
X=pos[...,0];Y=VW['ground']-pos[...,2];Z=-pos[...,1]
n=nor/np.maximum(np.linalg.norm(nor,axis=2,keepdims=True),1e-6)
nx,nz=n[...,0],-n[...,1]
sg=np.where(X<0,-1,1);ax=np.abs(X)
HI=VW['hi']
mat=pid.copy()
# cloth that joins sleeve and body stretches when the arm goes up, so it must not be cuff white
free=(loft([X,Y,Z],TOR,2.25,capk=7)-loft([ax,Y,Z],SL,2.12,capk=6))>20
mat[region==1]=10
mat[(region==2)|((pid==3)&(ax>102)&(Z<10)&(Y<386)&(cuff(X,Y,Z)>-12)&free)]=8
mat[(pid==6)&(Y>798.6)]=9
mat[region==3]=0
V=dict(front=(X+VW['cx_front'],nz),back=(VW['cx_back']-X,-nz),side=(VW['z0_side']-Z,nx*sg))
col=np.zeros_like(pos);W=np.zeros_like(Y)
for name,(sx,f) in V.items():
    raw,L=lab(name);rgb=even(raw,L,lab);gain=(rgb.astype('f4')+1)/(raw.astype('f4')+1)
    big=np.array(Image.open(f'../views/hi/{name}.png'))[...,:3]
    big=np.clip(big*cv2.resize(gain,big.shape[1::-1]),0,255).astype(np.uint8)
    for p in range(1,11):
        i=mat==p
        k=er(L==p,iterations={1:2,2:2,3:4,4:4,5:4,6:3,7:2,8:2,9:2,10:1}[p])
        if not k.any():continue
        k=cv2.resize(k.astype(np.uint8),big.shape[1::-1],interpolation=cv2.INTER_NEAREST)>0
        ix=edt(~k,return_distances=False,return_indices=True);fill=big[ix[0],ix[1]]
        far=edt(~k)/HI;sm=cv2.GaussianBlur(fill,(0,0),4*HI)
        a=np.clip((far-1)/6,0,1)[...,None];fill=(fill*(1-a)+sm*a).astype(np.uint8)
        x,y,z=X[i],Y[i],Z[i];u=sx[i];v=y.copy()
        w=np.clip(f[i]+.15,0,1)**({1:6,2:5}.get(p,4))+1e-6
        if name=='side':
            if p==1:
                w*=np.where(y>250,0.,1.)*(1-.99*np.clip((z-27)/16,0,1)*np.clip((55-abs(x))/12,0,1))
            if p==3:w*=np.clip((abs(x)-98)/17,0,1)*np.clip((382-y)/24,0,1)
            if p==5:w*=.02
            if p==10:w+=.65
        elif p==1:
            w*=1-.95*np.clip((abs(x)-50)/7,0,1)*(abs(nx[i])>.55)
        if p==9:v+=dict(front=0,back=4,side=4)[name]
        # Sample very long UV islands in strips to stay within remap's limits.
        coords=np.stack([u,v],axis=-1).astype('f4')*HI-.5
        c=np.vstack([cv2.remap(fill,q[:,None,:],None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[:,0]
                     for q in np.array_split(coords,len(coords)//30000+1)])
        col[i]+=c*w[:,None];W[i]+=w
col/=np.maximum(W,1e-9)[...,None]
# Accessory surfaces use small clean swatches of the corresponding material
# in the reference. The rim and lens keep independent boundaries at all yaws.
def sample(name,u,v):
    a=np.array(Image.open(f'../views/hi/{name}.png'))[...,:3]
    q=np.stack([u,v],-1).astype('f4')*HI-.5
    return np.vstack([cv2.remap(a,s[:,None,:],None,cv2.INTER_LINEAR)[:,0] for s in np.array_split(q,len(q)//30000+1)])
i=region==3
kind,r,t=surface[i].T
lens=sample('front',263+(abs(X[i])-29)*.71,133+t*15)
frame=sample('side',190+t*.5,121.1+r*1.5)
cord=sample('back',232+t*.2,242.3+1.65*r)
col[i]=np.where((kind>3.5)[:,None],cord,np.where(((kind<1.5)&(r<.894))[:,None],lens,frame))
# Dark underside of the bill seen in profile.
under=(pid==2)&(region==0)&(Z<-39)&(Y>132)&(Y>visor_y(X,Z)+.55)&(n[...,2]<-.25)
col[under]=sample('side',317+X[under]*.13,173+X[under]*.04)
# Preserve the placket and its pearl buttons, which are smaller than the
# erosion used along the polo silhouette.
placket=(pid==3)&(abs(X)<10)&(Y>284)&(Y<329)&(Z>50)
col[placket]=sample('front',234+X[placket],Y[placket])
tex=np.clip(col,0,255).astype(np.uint8)
ix=edt(pid==0,return_distances=False,return_indices=True)
Image.fromarray(tex[ix[0],ix[1]]).save('tex.png')
