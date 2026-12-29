# a banner as a real cloth hung on a rope. python hang.py ART.jpg OUT.png
from kit import *
A,OUT=sys.argv[-2:]
s=reset();s.render.resolution_x=720;s.render.resolution_y=330;s.cycles.samples=96
for o in [o for o in s.collection.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
l=bpy.data.lights.new('s','SUN');l.energy=2.6;l.color=(1,.96,.88);l.angle=.08;o=bpy.data.objects.new('s',l);s.collection.objects.link(o);o.rotation_euler=(.75,-.5,.1)
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.85,.9,1,1);bg.inputs[1].default_value=.75
c=s.camera;c.data.type='ORTHO';c.data.ortho_scale=13.6;d=Vector((2.2,-12,2.2));c.location=Vector((0,0,.12))+d*2;c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
W,H,NX,NZ=11.4,4.5,150,46;v=[];f=[];uv=[]
sag=lambda u:.34*(4*u*(1-u))
for j in range(NZ+1):
    for i in range(NX+1):
        u=i/NX;w=j/NZ;x=(u-.5)*W;amp=.16+.42*(1-w)
        y=amp*math.sin(u*15+.6*(1-w))+.05*math.sin(u*37+w*4)*(1-w*.5);v.append((x,y,H/2-(1-w)*H-sag(u)+.06*math.sin(u*15)*(1-w)));uv.append((u,w))
for j in range(NZ):
    for i in range(NX):a=j*(NX+1)+i;f.append((a,a+1,a+NX+2,a+NX+1))
me=bpy.data.meshes.new('c');me.from_pydata(v,[],f);L=me.uv_layers.new()
for q in me.loops:L.data[q.index].uv=uv[q.vertex_index]
for q in me.polygons:q.use_smooth=True
o=bpy.data.objects.new('c',me);s.collection.objects.link(o)
m=mat('#ffffff',.75);N=m.node_tree;P=next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED');T=N.nodes.new('ShaderNodeTexImage');T.image=bpy.data.images.load(A);T.extension='EXTEND';N.links.new(T.outputs[0],P.inputs['Base Color']);me.materials.append(m)
sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.07
POLE=__import__('os').environ.get('POLE')
# hem, rings and rope
wh=mat('#fffaf0',.7);brass=mat('#e0a63a',.25,1);rope=mat('#d8b98a',.8)
def tube(pts,r,m):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    b=bpy.data.objects.new('t',cu);s.collection.objects.link(b);cu.materials.append(m)
top=[(( i/60-.5)*W,.16*math.sin(i/60*15),H/2-sag(i/60)) for i in range(61)]
tube(top,.11,wh)
rp=[(x,y-.02,z+.30) for x,y,z in top];tube([(-W/2-.75,0,H/2+.62)]+rp+[(W/2+.75,0,H/2+.62)],.11,rope)
for i in range(0,61,10):x,y,z=top[i];tor(brass,(x+(.1 if i==0 else -.1 if i==60 else 0),y,z+.14),.2,.045,(math.pi/2,0,.5))
if POLE:
    s.render.resolution_y=500;c.location.z-=1.15
    for a in(-1,1):cyl(wh,(a*(W/2+.6),0,-1.1),.17,7.6,.05,v=20);ball(mat('#ffbe1c',.25,.5),(a*(W/2+.6),0,2.85),.34)
s.render.filepath=OUT;bpy.ops.render.render(write_still=True)
