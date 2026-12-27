import bpy,numpy as np,cv2,time
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,binary_erosion as er
from masks import lab
N=['flaps','ears','head','hair','hat','shirt','arms','shorts','legs','flips'];ID=dict(flaps=3,ears=1,hair=1,head=1,hat=2,shirt=3,arms=4,shorts=5,legs=6,flips=7)
TRI=dict(flaps=800,ears=630,head=3900,hair=6500,hat=2100,shirt=4040,arms=4210,shorts=2570,legs=3410,flips=1600);T=2048
from json import load;G=load(open('../views.json'))['ground']
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;obs=[]
for n in N:
    d=np.load(f'm_{n}.npz');v=d['v'];f=d['f'][:,::-1];w=np.c_[v[:,0],-v[:,2],G-v[:,1]]
    m=bpy.data.meshes.new(n);m.vertices.add(len(w));m.vertices.foreach_set('co',w.astype('f4').ravel());m.loops.add(f.size);m.loops.foreach_set('vertex_index',f.astype('i4').ravel());m.polygons.add(len(f));m.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i4'));m.update(calc_edges=True)
    o=bpy.data.objects.new(n,m);sc.collection.objects.link(o);md=o.modifiers.new('d','DECIMATE');md.ratio=TRI[n]/len(f);md.use_symmetry=False
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.modifier_apply(modifier='d');obs.append(o)
    # Decimation can move the tallest curl and sole contact vertices.
    if n in ('hair', 'flips'):
        if n=='hair':
            max(m.vertices,key=lambda v:v.co.z).co.z=922
        for vert in m.vertices:
            vert.co.z=min(922, max(0,vert.co.z))
            if n=='flips' and vert.co.z<.85: vert.co.z=0
        m.update()
    a=m.attributes.new('part','INT','FACE');a.data.foreach_set('value',np.full(len(m.polygons),ID[n],'i4'))
    if 'params' in d:
        a=m.attributes.new('surface','FLOAT_VECTOR','POINT')
        a.data.foreach_set('vector',d['params'].astype('f4').ravel())
    # Auxiliary region ids are used only during the bake.
    region={'ears':1,'flaps':2,'hair':3}.get(n,0)
    a=m.attributes.new('region','INT','FACE')
    a.data.foreach_set('value',np.full(len(m.polygons),region,'i4'))
bpy.ops.object.join();o=bpy.context.object;m=o.data;m.shade_smooth()
# Give features seen at close range more texels in the shared atlas.
# Temporarily enlarge complete disconnected components only for UV packing.
original=np.empty(len(m.vertices)*3,'f4');m.vertices.foreach_get('co',original)
parts=np.zeros(len(m.vertices),dtype=np.uint8)
for poly in m.polygons:parts[list(poly.vertices)]=m.attributes['part'].data[poly.index].value
scale=np.array([1,1.68,1.24,1,1,.95,.95,.72],dtype='f4')[parts]
m.vertices.foreach_set('co',(original.reshape(-1,3)*scale[:,None]).ravel());m.update()
uv=m.uv_layers.new(name='uv');bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.0025,area_weight=.3);
bpy.ops.object.mode_set(mode='OBJECT')
m.vertices.foreach_set('co',original);m.update()
nv=len(m.vertices);co=np.empty(nv*3,'f4');m.vertices.foreach_get('co',co);co=co.reshape(-1,3);no=np.empty(nv*3,'f4');m.vertices.foreach_get('normal',no);no=no.reshape(-1,3)
F=np.empty(len(m.loops),'i4');m.loops.foreach_get('vertex_index',F);F=F.reshape(-1,3);U=np.empty(len(m.loops)*2,'f4');m.uv_layers[0].data.foreach_get('uv',U);U=U.reshape(-1,3,2);pt=np.empty(len(F),'i4');m.attributes['part'].data.foreach_get('value',pt)
params=np.zeros((nv,3),'f4')
m.attributes['surface'].data.foreach_get('vector',params.ravel())
regions=np.zeros(len(F),'i4')
m.attributes['region'].data.foreach_get('value',regions)
region_map=np.zeros((T,T),np.uint8)
print('verts',nv,'tris',len(F));t0=time.time()
surface=np.zeros((T,T,3),'f4');pos=np.zeros((T,T,3),'f4');nor=np.zeros((T,T,3),'f4');pid=np.zeros((T,T),np.uint8)
# Neighbouring triangle margins can overlap. Give a texel to the
# triangle containing its centre before padding any neighbouring seam.
coverage=np.full((T,T),-.08,'f4')
for k in range(len(F)):
    q=np.c_[U[k,:,0]*T,(1-U[k,:,1])*T];x0,y0=np.floor(q.min(0)-1).astype(int);x1,y1=np.ceil(q.max(0)+1).astype(int);x0=max(x0,0);y0=max(y0,0)
    X,Y=np.meshgrid(np.arange(x0,min(x1,T))+.5,np.arange(y0,min(y1,T))+.5);(ax,ay),(bx,by),(cx,cy)=q;D=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
    if abs(D)<1e-9:continue
    u=((by-cy)*(X-cx)+(cx-bx)*(Y-cy))/D;v=((cy-ay)*(X-cx)+(ax-cx)*(Y-cy))/D;w=1-u-v;margin=np.minimum(np.minimum(u,v),w)
    window=coverage[y0:min(y1,T),x0:min(x1,T)]
    i=margin>window
    window[i]=margin[i]
    if not i.any():continue
    b=np.stack([u[i],v[i],w[i]],1);yy=(Y[i]-.5).astype(int);xx=(X[i]-.5).astype(int);pos[yy,xx]=b@co[F[k]];nor[yy,xx]=b@no[F[k]];pid[yy,xx]=pt[k];region_map[yy,xx]=regions[k]
    if regions[k]: surface[yy,xx]=b@params[F[k]]
print('raster',round(time.time()-t0,1))
np.savez('mesh.npz',co=co,no=no,F=F,U=U,pt=pt);np.savez('maps.npz',pos=pos,nor=nor,pid=pid,region=region_map,surface=surface)
bpy.ops.wm.save_as_mainfile(filepath=__import__('os').path.abspath('guy.blend'))
