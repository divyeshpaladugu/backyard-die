import numpy as np,json,struct,cv2
from PIL import Image
from guy import *
G=json.load(open('../views.json'))['ground'];K=512.;d=np.load('mesh.npz');co,no,F,U,pt=d['co'],d['no'],d['F'],d['U'],d['pt'];X=co[:,0];y=G-co[:,2];Z=-co[:,1];ax=np.abs(X);nv=len(co)
vp=np.zeros(nv,int);vp[F.ravel()]=np.repeat(pt,3)
BN=['root','hips','spine','chest','neck','head']+[b+s for s in('.L','.R') for b in('upperarm','forearm','hand','thigh','shin','foot')]
W=np.zeros((nv,len(BN)));ix={b:i for i,b in enumerate(BN)}
P=[X.astype('f4'),y.astype('f4'),Z.astype('f4')];Q=[ax.astype('f4'),P[1],P[2]]
def put(m,b,w):
    for s,k in(('.L',X>=0),('.R',X<0)): W[m&k,ix[b+s]]+=np.broadcast_to(w,nv)[m&k]
def along(b,o=0): h,t=map(np.array,J[b]);u=(t-h)/np.linalg.norm(t-h);return (ax-h[0])*u[0]+(y-h[1])*u[1]+(Z-h[2])*u[2]
torso={'chest':S(425,375,y),'spine':S(375,425,y)*S(525,475,y),'hips':S(475,525,y)}
m=vp==1;h=S(258,222,y);c=S(236,276,y);W[m,ix['head']]=h[m]*(1-c)[m];W[m,ix['chest']]=c[m];W[m,ix['neck']]=np.clip(1-h*(1-c)-c,0,1)[m]
# only the neck bends. The head, beard, ears and hair all turn as one piece.
rg=np.zeros(nv,int);rg[F.ravel()]=np.repeat(d['rg'],3);hd=(vp==1)&(rg!=4);W[hd]=0;W[hd,ix['head']]=1
W[vp==2,ix['head']]=1
m=vp==3;td=loft(P,TOR,2.25,capk=10);sd=chain(Q,[(140,325,-39),(200,424,-42)],[45,48],4);aw=S(-16,16,td-sd)*S(-15,40,along('upperarm'))
for b,w in torso.items():W[m,ix[b]]=(w*(1-aw))[m]
put(m,'upperarm',aw)
m=vp==4;e=S(-24,24,along('forearm'));w=S(-14,14,along('hand'));put(m,'upperarm',1-e);put(m,'forearm',e*(1-w));put(m,'hand',w*e)
m=vp==5;t=S(585,672,y)*.95;W[m,ix['hips']]=(1-t)[m];sl=S(-14,14,X);W[m,ix['thigh.L']]=(t*sl)[m];W[m,ix['thigh.R']]=(t*(1-sl))[m]
m=vp==6;k=S(705,768,y);a=S(868,896,y);put(m,'thigh',1-k);put(m,'shin',k*(1-a));put(m,'foot',k*a);m=vp==7;put(m,'foot',1.)
# soften the weights along the surface a little
E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);dg=np.maximum(np.bincount(E.ravel(),minlength=nv),1)[:,None]
for _ in range(3):
    s=np.zeros_like(W);np.add.at(s,E[:,0],W[E[:,1]]);np.add.at(s,E[:,1],W[E[:,0]]);W=.5*W+.5*s/dg
W/=W.sum(1,keepdims=True)
top=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,top,1);w/=w.sum(1,keepdims=True);wi=np.round(w*255).astype(int);wi[:,0]+=255-wi.sum(1)
key=np.c_[F.ravel(),np.round(U.reshape(-1,2)*65535)].astype(np.int64);u,inv=np.unique(key,axis=0,return_inverse=True);v=u[:,0];assert len(u)<65536
g=lambda q,s=1:[round(s*q[0]/K,4),round((G-q[1])/K,4),round(q[2]/K,4)]
rest={}
for b in BN:
    if '.' in b: n,s=b.split('.');rest[b]=[g(q,1 if s=='L' else -1) for q in J[n]]
    else: rest[b]=[g(q) for q in J[b]]
hd=json.dumps(dict(size=1,v=len(u),i=F.size,bones=BN,rest=rest,uv=1),separators=(',',':')).encode();hd+=b' '*(-(len(hd)+4)%4)
pos=np.c_[X[v],G-y[v],Z[v]]/K;nn=np.zeros((len(u),4),'i1');nn[:,:3]=np.round(np.c_[no[v,0],no[v,2],-no[v,1]]*127);cc=np.full((len(u),4),255,'u1')
cc[:,3]=np.where(vp[v]==3,2,0);uv=np.c_[u[:,1],u[:,2]].astype('<u2')
idx=inv.reshape(-1).astype('<u2')
open('model.bin','wb').write(struct.pack('<I',len(hd))+hd+pos.astype('<f4').tobytes()+nn.tobytes()+cc.tobytes()+top[v].astype('u1').tobytes()+wi[v].astype('u1').tobytes()+uv.tobytes()+idx.tobytes())
np.savez('rig.npz',W=W)
# team colours
t=np.clip(np.array(Image.open('tex.png')).astype('f4')*1.13,0,255).astype(np.uint8);pid=np.load('maps.npz')['pid'];from scipy.ndimage import distance_transform_edt as edt
j=edt(pid==0,return_distances=False,return_indices=True);sh=(pid[j[0],j[1]]==3)
h=cv2.cvtColor(t,cv2.COLOR_RGB2HSV);red=((h[...,0]<11)|(h[...,0]>165))&(h[...,1]>95)&sh
b=h.copy();b[...,0][red]=108;b[...,1][red]=np.clip(b[...,1][red].astype(int)*1.12,0,255);b=cv2.cvtColor(b,cv2.COLOR_HSV2RGB)
Image.fromarray(t).save('model-red.jpg',quality=92);Image.fromarray(b).save('model-blue.jpg',quality=92);print('verts',len(u),'tris',len(F))
