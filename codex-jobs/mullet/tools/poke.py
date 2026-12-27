# Poses the model like real play (tools/poses.json, recorded from matches) and looks for skin coming through the shirt.
# Prints, per move, the share of poses with skin showing and how deep. Zero everywhere is the goal. Draws the worst pose as poke.jpg.
import numpy as np,json,struct
from scipy.spatial import cKDTree as T
from PIL import Image,ImageDraw
b=open('model.bin','rb').read();n=struct.unpack('<I',b[:4])[0];H=json.loads(b[4:4+n]);d=np.load('mesh.npz');W=np.load('rig.npz')['W'];F=d['F'];pt=d['pt'];G=json.load(open('../views.json'))['ground']
co=np.c_[d['co'][:,0],d['co'][:,2],-d['co'][:,1]]/512;B=H['bones'];R=H['rest'];vp=np.zeros(len(co),int);vp[F.ravel()]=np.repeat(pt,3)
par=dict(hips='root',spine='hips',chest='spine',neck='chest',head='neck')
for s in('.L','.R'):
    for x,y in(('upperarm','chest'),('forearm','upperarm'+s),('hand','forearm'+s),('thigh','hips'),('shin','thigh'+s),('foot','shin'+s)):par[x+s]=y
def mats(p):
    r0=np.array(p['root']).reshape(3,3).T;r0/=np.linalg.norm(r0,axis=0);M={}
    for k in B:
        q=np.array(p[k]).reshape(3,3).T;q=q/np.linalg.norm(q,axis=0);u,_,v=np.linalg.svd(r0.T@q);q=u@v;h=np.array(R[k][0])
        if k in par:a,t=M[par[k]];w=a@h+t+np.array(p.get('lean'+k[-2:],[0,0,0]) if k.startswith('upperarm') else [0,0,0])
        else:w=h
        M[k]=(q,w-q@h)
    return M
shirt=np.where(vp==3)[0];sf=F[pt==3];arm=np.where(vp==4)[0]
# skin that starts out covered: inside the sleeve
ts=T(co[shirt])
def nrm(v):
    t=v[sf];c=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);o=np.zeros_like(v)
    for i in range(3):np.add.at(o,sf[:,i],c)
    return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-9)
# only the outer face of the cloth counts, not its lining
N0=nrm(co);U=np.array([(np.array(R['upperarm'+s][1])-R['upperarm'+s][0]) for s in('.L','.R')]);A=np.array([R['upperarm'+s][0] for s in('.L','.R')])
def out_dir(p):
    s=(p[:,0]<0).astype(int);u=U[s];t=np.clip(((p-A[s])*u).sum(1)/(u*u).sum(1),0,1);return p-A[s]-u*t[:,None]
sleeve=shirt[(np.abs(co[shirt,0])*512>json.load(open('../views.json')).get('sleeve_x',112))&((N0[shirt]*out_dir(co[shirt])).sum(1)>0)]
s=(co[arm,0]<0).astype(int);along=((co[arm]-A[s])*U[s]).sum(1)/(U[s]**2).sum(1);cov=arm[along<.52]
res={};worst=(0,None)
for kind,p in json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'poses.json'))):
    M=mats(p);v=np.zeros_like(co)
    for i,k in enumerate(B):
        w=W[:,i];m=w>.002;v[m]+=w[m,None]*(co[m]@M[k][0].T+M[k][1])
    N=nrm(v);t=T(v[sleeve]);dist,j=t.query(v[cov],k=4);nn=sleeve[j];h=((v[cov][:,None]-v[nn])*N[nn]).sum(2).min(1)*180   # cm, + is outside the cloth
    bad=(h>.25)&(dist[:,0]*180<7);dp=float(h[bad].max()) if bad.sum()>3 else 0.;res.setdefault(kind,[]).append(dp)
    if dp>worst[0]:worst=(dp,v,kind,cov[bad])
for k,l in res.items():l=np.array(l);print(f'poke {k}: {100*(l>0).mean():.0f}% of {len(l)} poses, deepest {l.max():.1f} cm')
json.dump({k:[float((np.array(l)>0).mean()),float(max(l))] for k,l in res.items()},open('poke.json','w'))
if worst[1] is not None:
    _,v,k,bv=worst;im=Image.new('RGB',(1500,760),'white');D=ImageDraw.Draw(im);C={1:(214,150,110),2:(90,95,60),3:(200,60,50),4:(235,180,140),5:(150,145,90),6:(235,180,140),7:(80,65,50)};bs=np.zeros(len(v),bool);bs[bv]=1
    for i,(a,cx) in enumerate(((0,250),(90,750),(180,1250))):
        a=np.radians(a);x=v[:,0]*np.cos(a)-v[:,2]*np.sin(a);z=v[:,0]*np.sin(a)+v[:,2]*np.cos(a);q=np.c_[cx+(x-x.mean())*380,720-v[:,1]*380];o=np.argsort(z[F].mean(1))
        t=np.c_[x,v[:,1],z][F];nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9)
        for f in o:
            if nn[f,2]<=0:continue
            s_=.55+.45*max(0,nn[f]@[.3,.6,.74]);c=(255,0,255) if bs[F[f]].any() else tuple(int(u*s_) for u in C[pt[f]]);D.polygon([tuple(e) for e in q[F[f]]],fill=c)
    im.save('poke.jpg',quality=90)
