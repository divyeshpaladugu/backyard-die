# the four guys in Blender, posed by pointing each bone somewhere. from guy3d import guy
import bpy,struct,json,math
import numpy as np
D='/tmp/m/r2/site/'
PAR={'hips':'root','spine':'hips','chest':'spine','neck':'chest','head':'neck'}
for s in 'LR':PAR.update({f'upperarm.{s}':'chest',f'forearm.{s}':f'upperarm.{s}',f'hand.{s}':f'forearm.{s}',f'thigh.{s}':'hips',f'shin.{s}':f'thigh.{s}',f'foot.{s}':f'shin.{s}'})
def arc(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b
    if c<-.9999:return np.diag([1,-1,-1.])
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def rot(ax,t):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def guy(name,outfit,pose,loc=(0,0,0),yaw=0,size=2.0,hips=(0,.3,0)):
    """pose: bone -> direction (his left x, up y, toward you z), optional 4th number turns it about itself. hips: where his hips are, metres. Returns the object and where the bones ended up"""
    b=open(f'{D}rig/{name}.bin','rb').read();h=struct.unpack('<I',b[:4])[0];K=json.loads(b[4:4+h]);N=K['v'];o=4+h
    P=np.frombuffer(b,'<f4',N*3,o).reshape(-1,3).astype(float);o+=N*12+N*4+N*4
    SI=np.frombuffer(b,'u1',N*4,o).reshape(-1,4);o+=N*4;SW=np.frombuffer(b,'u1',N*4,o).reshape(-1,4)/255.;o+=N*4
    UV=np.frombuffer(b,'<u2',N*2,o).reshape(-1,2)/65535.;o+=N*4;I=np.frombuffer(b,'<u2',K['i'],o).reshape(-1,3)
    R={k:(np.array(v[0]),np.array(v[1])) for k,v in K['rest'].items()};G={'root':np.eye(3)};X={'root':np.zeros(3)}
    for q in K['bones'][1:]:
        p=PAR[q];X[q]=X[p]+G[p]@(R[q][0]-R[p][0]) if p!='root' else np.array(hips,float)
        d=pose.get(q)
        if d is None and q[-2:] in('.L','.R'):
            d=pose.get(q[:-2])
            if d is not None and q[-1]=='R':d=(-d[0],*d[1:3],*(-x for x in d[3:]))
        if d is None:G[q]=G[p]
        else:
            r=R[q][1]-R[q][0];G[q]=(rot(d[:3],d[3]) if len(d)>3 else np.eye(3))@arc(r,np.array(d[:3],float))
    B=K['bones'];V=np.zeros_like(P);w=SW/SW.sum(1,keepdims=True)
    for j,q in enumerate(B):
        t=(P-R[q][0])@G[q].T+X[q] if q!='root' else P
        for c in range(4):m=(SI[:,c]==j)*w[:,c];V+=t*m[:,None]
    # weld the seams so shading is smooth, keep uv per corner
    key=np.round(P,5);_,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();Q=V[first]
    F=inv[I];ok=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]);F=F[ok];I2=I[ok]
    me=bpy.data.meshes.new(name);me.from_pydata([(v[0],-v[2],v[1]) for v in Q.tolist()],[],F.tolist());u=me.uv_layers.new();u.data.foreach_set('uv',UV[I2].astype('f4').ravel())
    me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update()
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;bs=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');bs.inputs['Roughness'].default_value=.75;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{D}tex/{name}-{outfit}.jpg');n.links.new(t.outputs[0],bs.inputs['Base Color']);me.materials.append(m)
    ob=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(ob);ob.location=loc;ob.rotation_euler=(0,0,yaw);ob.scale=(size,)*3
    return ob,{k:(v[0],-v[2],v[1]) for k,v in X.items()}
FLOAT_CHILL={'spine':(0,.8,-.6),'chest':(0,.84,-.54),'neck':(0,.9,-.44),'head':(.08,.84,-.54),'thigh':(.42,.42,.8),'shin':(.3,-.45,.85),'foot':(.25,.35,.9),'upperarm':(1,.5,-.35),'forearm':(-.75,.5,-.5),'hand':(-.95,.1,-.3)}
FLOAT_PHONE={'spine':(0,.78,-.62),'chest':(0,.86,-.5),'neck':(0,.92,-.38),'head':(-.12,.88,-.46),'thigh':(.5,.5,.72),'shin':(.35,-.5,.8),'foot':(.3,.35,.9),'upperarm.L':(.9,-.5,.1),'forearm.L':(.8,-.12,.55),'hand.L':(.7,-.35,.6),'upperarm.R':(-.6,-.6,.5),'forearm.R':(.3,.75,.55),'hand.R':(.25,.8,.5)}
