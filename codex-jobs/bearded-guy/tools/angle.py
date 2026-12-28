# Adds the three-quarter picture to the paint. Front and side meet at the cheek, where neither sees the surface well; the
# three-quarter picture looks straight at it. The current model is drawn from that angle, the picture is lined up to the
# drawing with optical flow, and it is then painted onto the near side and mirrored to the far side.
import bpy,numpy as np,cv2,json,math,os
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,map_coordinates
V=json.load(open('../views.json'));G=V['ground'];A=os.path.abspath
bpy.ops.wm.open_mainfile(filepath=A('guy.blend'));sc=bpy.context.scene;o=[q for q in bpy.data.objects if q.type=='MESH'][0]
t=bpy.data.materials.new('t');t.use_nodes=True;N=t.node_tree;im=N.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(A('tex.png'));e=N.nodes.new('ShaderNodeEmission');N.links.new(im.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],[n for n in N.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs[0]);o.data.materials.clear();o.data.materials.append(t)
sc.view_settings.view_transform='Standard';sc.render.film_transparent=True;sc.render.engine='CYCLES';sc.cycles.use_denoising=False;sc.cycles.max_bounces=0
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.clip_end=9000;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
def shot(yaw,w,h,cx,s):
    sc.cycles.samples=s;sc.render.resolution_x=w;sc.render.resolution_y=h;cam.ortho_scale=max(w,h);a=math.radians(yaw);u=w/2-cx
    co.location=(3000*math.sin(a)+u*math.cos(a),-3000*math.cos(a)+u*math.sin(a),G-h/2);co.rotation_euler=(math.pi/2,0,a);sc.render.filepath=A('r_a.png');bpy.ops.render.render(write_still=True);return np.array(Image.open('r_a.png'))
P=np.array(Image.open('three.png'));h,w=P.shape[:2];m=P[...,3]>128;xs=np.where(m)[1];mid=(xs.min()+xs.max())/2;best=(0,)
for yaw in range(14,39,4):
    for cx in np.arange(mid-24,mid+25,8):
        b=shot(yaw,w,h,cx,1)[...,3]>128;q=(m[:400]&b[:400]).sum()/(m[:400]|b[:400]).sum();best=max(best,(q,yaw,cx))
_,yaw,cx=best;print('angle',yaw,'centre',round(cx,1));R=shot(yaw,w,h,cx,16)
# line the picture up with the drawing
flat=lambda q:(q[...,:3]*(q[...,3:]/255.)+128*(1-q[...,3:]/255.)).astype(np.uint8)
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);D.setFinestScale(1);D.setVariationalRefinementAlpha(40)
f=D.calc(cv2.cvtColor(flat(R),cv2.COLOR_RGB2GRAY),cv2.cvtColor(flat(P),cv2.COLOR_RGB2GRAY),None);f=cv2.GaussianBlur(f,(0,0),3);n=np.linalg.norm(f,axis=2,keepdims=True);f*=np.minimum(1,14/np.maximum(n,1e-6))
hi=V.get('hi',1.);big=np.array(Image.open('../views/hi/three.png' if hi!=1 else 'three.png'));k=big[...,3]>250;k=cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0;ix=edt(~k,return_distances=False,return_indices=True);fill=big[...,:3][ix[0],ix[1]]
d=np.load('maps.npz');pos,nor,pid=d['pos'],d['nor'],d['pid'];X=pos[...,0];Y=G-pos[...,2];Z=-pos[...,1];nn=nor/np.maximum(np.linalg.norm(nor,axis=2,keepdims=True),1e-6);sg=np.where(X<0,-1,1);ax=np.abs(X);a=math.radians(yaw);c,s=math.cos(a),math.sin(a)
u=ax*c-Z*s+cx;dep=ax*s+Z*c;face=nn[...,0]*sg*s-nn[...,1]*c
# hidden surface test, drawn from the triangles
M=np.load('mesh.npz');cv=M['co'];F=M['F'];uv=np.c_[cv[:,0]*c+cv[:,1]*s+cx,G-cv[:,2]];dv=cv[:,0]*s-cv[:,1]*c;zb=np.full((h,w),-1e9,'f4');top=np.full((h,w),0,np.uint8);pt=M['pt']
for i in range(len(F)):
    q=uv[F[i]];x0,y0=np.maximum(np.floor(q.min(0)).astype(int),0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int),(w-1,h-1))
    if x1<x0 or y1<y0:continue
    XX,YY=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));(p,r),(p2,r2),(p3,r3)=q;D_=(r2-r3)*(p-p3)+(p3-p2)*(r-r3)
    if abs(D_)<1e-9:continue
    l=((r2-r3)*(XX-p3)+(p3-p2)*(YY-r3))/D_;m_=((r3-r)*(XX-p3)+(p-p3)*(YY-r3))/D_;l3=1-l-m_;j=(l>-.02)&(m_>-.02)&(l3>-.02);z=l*dv[F[i,0]]+m_*dv[F[i,1]]+l3*dv[F[i,2]]
    B=zb[y0:y1+1,x0:x1+1];j&=z>B;B[j]=z[j];top[y0:y1+1,x0:x1+1][j]=pt[i]
rm=lambda q,uu,vv,i=cv2.INTER_LINEAR:cv2.remap(q,uu.astype('f4'),vv.astype('f4'),i,borderMode=cv2.BORDER_REPLICATE)
seen=(rm(zb,u-.5,Y-.5,cv2.INTER_NEAREST)<dep+5)
# keep clear of edges between parts, where a small slip would bring the neighbour's colour
from masks import lab
from even import even
# the picture is evened with the part each pixel lands on, then sampled
gx,gy=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'));P3=cv2.remap(cv2.resize(fill,(w,h),interpolation=cv2.INTER_AREA),gx+f[...,0],gy+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);gain=np.clip((even(P3,top,lab).astype('f4')+1)/(P3.astype('f4')+1),.4,2.5)
edge=np.zeros((h,w),np.uint8);edge[:,1:]|=(top[:,1:]!=top[:,:-1]);edge[1:]|=(top[1:]!=top[:-1]);clear=edt(edge==0).astype('f4');room=np.clip((rm(clear,u-.5,Y-.5)-np.where(np.isin(pid,(3,5)),7,2))/np.where(np.isin(pid,(3,5)),12,5),0,1)
ff=rm(f,u-.5,Y-.5);col=rm(fill,(u+ff[...,0])*hi-.5,(Y+ff[...,1])*hi-.5,cv2.INTER_CUBIC).astype('f4')*rm(gain,u-.5,Y-.5)
S=lambda a_,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a_)/(b_-a_),0,1))
side=nn[...,0]*sg;front=-nn[...,1]
# how much the angled picture is used: most where the surface turns between front and side
W=S(.35,.7,face)*S(*V.get('angle_from',[34,50]),ax)
W=np.where(pid==1,W*S(.05,.3,front)*S(V.get('angle_ear',[8,22])[0],V.get('angle_ear',[8,22])[1],Z),W)
W=np.where(pid==2,0,W);  # a printed pattern would show twice
W=np.where(pid==3,S(.4,.7,face)*S(92,112,ax)*S(142,130,ax),W);W=np.where(np.isin(pid,(5,)),S(.35,.65,face)*S(80,104,ax),W)
W=np.where(np.isin(pid,(4,6)),S(.45,.8,face)*S(.25,.6,side)*.9,W);W=np.where(pid==7,0,W)*seen*room
T=np.array(Image.open('tex.png')).astype('f4');np.savez('angle.npz',W=W.astype('f2'));T=T*(1-W[...,None])+np.clip(col,0,255)*W[...,None]
# the neck is covered by the beard in every picture, so its top would be painted beard red. Give it the skin just below.
import guy
from even import split_hair
S_=S;ng=(pid==1)&(d['region']==4);skin=np.median(T[ng&(Y>288)&(Y<312)&(ax<30)&(front>.3)],0);q=(ng*S(292,272,Y)*S(-34,-14,Z))[...,None];shade=.72+.28*S(225,285,Y)[...,None];T=T*(1-q)+skin*shade*q
# hair at the back of the neck takes its colour from hair only
i=np.where((pid==1)&(d['region']==0)&(Y>140)&(Z<6));Q=np.stack([X[i],Y[i],Z[i]]).astype('f4');gap=guy.skull(Q)-guy.hair(Q);C=0;K=0
for v,sx,fw in(('back',V['cx_back']-X[i],np.clip(-front[i]+.1,0,1)),('side',V['z0_side']-Z[i],np.clip(side[i]+.1,0,1)*.8)):
    raw,L=lab(v);hm=(split_hair(raw,L)==11)&(np.array(Image.open(v+'.png'))[...,3]>250);hm=cv2.erode(hm.astype(np.uint8),np.ones((5,5)))
    r=(even(raw,L,lab).astype('f4')+1)/(raw.astype('f4')+1);H=np.array(Image.open(f'../views/hi/{v}.png'))[...,:3] if hi!=1 else raw;H=np.clip(H*cv2.resize(r,H.shape[1::-1]),0,255)
    jx=edt(~(cv2.resize(hm,H.shape[1::-1],interpolation=cv2.INTER_NEAREST)>0),return_distances=False,return_indices=True);H=H[jx[0],jx[1]]
    c=np.stack([map_coordinates(H[...,j],[(Y[i]+.5)*hi-.5,(sx+.5)*hi-.5],order=1,mode='nearest') for j in range(3)],1);w_=(fw**3+1e-5)[:,None];C=C+c*w_;K=K+w_
q=(S(0,2.5,gap)*S(140,165,Y[i])*S(6,-4,Z[i]))[:,None];T[i]=T[i]*(1-q)+C/K*q
# the sleeve's shadow leaves a dark hole on the arm just below the cuff
cut=(ax-178)*.545+(Y-400)*.838;near=(pid==4)*S(75,50,cut);sk=np.median(T[(pid==4)&(cut>10)&(cut<60)],0);dark=S(.93,.78,T.mean(2)/sk.mean());q=(near*np.clip(cv2.GaussianBlur((dark*(pid==4)).astype('f4'),(0,0),3)*2.2,0,1))[...,None];T=T*(1-q)+sk*q
T=np.clip(T,0,255).astype(np.uint8);ix=edt(pid==0,return_distances=False,return_indices=True);Image.fromarray(T[ix[0],ix[1]]).save('tex.png')
