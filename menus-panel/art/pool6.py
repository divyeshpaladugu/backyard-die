# the season pool, rebuilt. python pool6.py pool PX SAMPLES PART PARTS | python pool6.py NAME PX SAMPLES
# 40 px a unit on the phone, seen from 40 degrees up. v = height on the page in units, 0 = middle of the screen
import sys,math
A=sys.argv[1:];src=open('/tmp/m/r2/season5.py').read();src=src[:src.index("if NAME.startswith('f-')")]
sys.argv=['x',A[0],A[1],A[2],*(A[3:5] if len(A)>4 else ())];exec(src)
import mathutils
from guy3d import guy,FLOAT_CHILL,FLOAT_PHONE
import os;OUTD='/tmp/m/r2/out/p6';os.makedirs(OUTD,exist_ok=True)
def go(n):s.render.filepath=f'{OUTD}/{n}.png';bpy.ops.render.render(write_still=True)
TILT=40;ALL=126.1;Z=35.1;BR=(40.9,83.7);PA,PB=2.0,123.3;VT,VB=5.0,-6.4;WZ=-.5
gold=mat('#ffbe1c',.2,.55,coat=.5);cyan=mat('#aee9fb',.5,emit=.1)
def node(n,t):return n.nodes.new('ShaderNode'+t)
def water():
    m=mat('#1fb0e4',.12);n=m.node_tree;L=n.links.new;P=P_(m);g=node(n,'NewGeometry')
    nz=node(n,'TexNoise');nz.inputs['Scale'].default_value=.55;L(g.outputs['Position'],nz.inputs['Vector'])
    sb=node(n,'VectorMath');sb.operation='SUBTRACT';sb.inputs[1].default_value=(.5,.5,.5);L(nz.outputs['Color'],sb.inputs[0])
    def warp(k):
        sc=node(n,'VectorMath');sc.operation='SCALE';sc.inputs[3].default_value=k;L(sb.outputs[0],sc.inputs[0]);ad=node(n,'VectorMath');L(g.outputs['Position'],ad.inputs[0]);L(sc.outputs[0],ad.inputs[1]);return ad.outputs[0]
    # depth: lighter in the shallow end, deeper after each bridge
    sx=node(n,'SeparateXYZ');L(g.outputs['Position'],sx.inputs[0]);mr=node(n,'MapRange');mr.inputs['From Max'].default_value=ALL;L(sx.outputs['X'],mr.inputs[0])
    rp=node(n,'ValToRGB');e=rp.color_ramp.elements;cs=['#52d3ea','#52d3ea','#1b93dc','#1b93dc','#2fb0ea','#2fb0ea'];ps=[0,(BR[0]-1.5)/ALL,(BR[0]+1.5)/ALL,(BR[1]-1.5)/ALL,(BR[1]+1.5)/ALL,1]
    while len(e)<6:e.new(.5)
    for i in range(6):e[i].position=ps[i];e[i].color=hexc(cs[i])
    L(mr.outputs[0],rp.inputs[0])
    # the floor's tiles, bent by the water
    b=node(n,'TexBrick');b.offset=0
    for k,v in(('Color1',(1,1,1,1)),('Color2',(.965,.98,1,1)),('Mortar',(.72,.86,.94,1)),('Scale',1),('Brick Width',1.3),('Row Height',1.3),('Mortar Size',.035),('Mortar Smooth',.6)):b.inputs[k].default_value=v
    L(warp(.75),b.inputs['Vector']);mx=node(n,'Mix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L(rp.outputs[0],mx.inputs[6]);L(b.outputs[0],mx.inputs[7])
    # light on the floor: thin small veins, faint
    vo=node(n,'TexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=1.5;L(warp(1.0),vo.inputs['Vector'])
    vr=node(n,'MapRange');vr.inputs['From Min'].default_value=.0;vr.inputs['From Max'].default_value=.06;vr.inputs['To Min'].default_value=.14;vr.inputs['To Max'].default_value=0;L(vo.outputs[0],vr.inputs[0])
    m2=node(n,'Mix');m2.data_type='RGBA';L(vr.outputs[0],m2.inputs[0]);L(mx.outputs[2],m2.inputs[6]);m2.inputs[7].default_value=hexc('#d8f8ff');L(m2.outputs[2],P.inputs['Base Color']);return m
def flat(m,l,z):
    o=cube(m,l,z,0);bpy.ops.object.shade_flat();return o
def catcher():
    o=cube(white,(0,0,-.02),(60,60,.04),0);o.is_shadow_catcher=True
def cut(z=0.):   # take away what is under the water
    import bmesh
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    for o in list(s.collection.objects):
        if o.type!='MESH' or o.is_shadow_catcher:continue
        M=o.matrix_world.copy();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));zs=[(M@v.co).z for v in me.vertices]
        if not zs or min(zs)>=z:continue
        b=bmesh.new();b.from_mesh(me);b.transform(M);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,z),plane_no=(0,0,1),clear_inner=True);b.to_mesh(me);b.free();o.modifiers.clear();o.parent=None;o.data=me;o.matrix_world=mathutils.Matrix()
def ripple(rx,ry,w=.09,e=2.0,z=.012,m=None):   # the pale line where a thing meets the water
    n=96;v=[];f=[]
    for i in range(n):
        a=i/n*math.tau;c_,s_=math.cos(a),math.sin(a);q=lambda t:math.copysign(abs(t)**(2/e),t);wb=w*(1+.3*math.sin(5*a+1)+.2*math.sin(9*a))
        for k in(0,wb):v.append(((rx+k)*q(c_),(ry+k)*q(s_),z))
    for i in range(n):j=(i+1)%n;f.append((2*i,2*j,2*j+1,2*i+1))
    o=mesh(v,f,m or cyan);o.visible_shadow=False;return o
def torus(l,R_,r_,ms,k=8,tw=.25):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r_,location=l,major_segments=96,minor_segments=24);o=fin(ms[0])
    for m in ms[1:]:o.data.materials.append(m)
    for p in o.data.polygons:p.material_index=int(math.floor((math.atan2(p.center.y,p.center.x)/math.tau*k+tw)*len(ms)))%len(ms)
    return o
def rope(p,q,m,r=.07,sag=.25,n=24):
    P=[Vector(p).lerp(Vector(q),i/n)-Vector((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)];cv=bpy.data.curves.new('r','CURVE');cv.dimensions='3D';cv.bevel_depth=r;sp=cv.splines.new('POLY');sp.points.add(n)
    for i,a in enumerate(P):sp.points[i].co=(*a,1)
    o=bpy.data.objects.new('r',cv);s.collection.objects.link(o);o.data.materials.append(m);return o
def go2(n):
    c_=[o for o in s.collection.objects if o.type=='MESH' and o.is_shadow_catcher]
    next(o for o in s.collection.objects if o.type=='LIGHT' and o.data.energy>2).rotation_euler=(math.radians(32),math.radians(12),math.radians(34))
    for o in c_:o.hide_render=True
    go(n)
    for o in s.collection.objects:
        if o.type in('MESH','CURVE','FONT'):o.visible_camera=o in c_
        if o in c_:o.hide_render=False
    s.cycles.samples=16;go(n+'-sh')
exec(open('/tmp/m/r2/pool6b.py').read())
