import bpy,math,random,sys
from mathutils import Vector
def hexc(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4) for c in v)+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=64;s.cycles.use_denoising=True
    s.cycles.max_bounces=10;s.cycles.transparent_max_bounces=12;s.cycles.film_transparent_glass=True
    s.render.film_transparent=True;s.render.resolution_x=s.render.resolution_y=360;s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True
    bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.75,.87,1,1);bg.inputs[1].default_value=.65
    def area(loc,e,sz,c=(1,1,1)):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=c;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-4,-4,6),420,3,(1,.93,.8));area((5,-2,2),110,3,(.8,.9,1));area((2,5,4),260,2)
    c=bpy.data.cameras.new('c');c.lens=85;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=(0,-9,3.4);o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler();s.camera=o
    return s
def mat(c,rough=.35,metal=0,glass=0,emit=0,ior=1.45,coat=0):
    m=bpy.data.materials.new('m');m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');i=b.inputs
    i['Base Color'].default_value=hexc(c);i['Roughness'].default_value=rough;i['Metallic'].default_value=metal;i['Transmission Weight'].default_value=glass;i['IOR'].default_value=ior;i['Coat Weight'].default_value=coat
    if emit:i['Emission Color'].default_value=hexc(c);i['Emission Strength'].default_value=emit
    return m
def fin(m,bev=0,sm=True,seg=4):
    o=bpy.context.object;o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE'
    if sm:bpy.ops.object.shade_smooth()
    if bev:o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def cube(m,l=(0,0,0),s=(1,1,1),bev=.16,r=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=r);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return fin(m,bev,seg=6)
def cyl(m,l=(0,0,0),r=1,h=.2,bev=.04,rot=(0,0,0),r2=None,v=64):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=l,rotation=rot);return fin(m,bev)
def ball(m,l=(0,0,0),r=1,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=l);o=fin(m);o.scale=s;return o
def tor(m,l,R,r,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=l,rotation=rot,major_segments=64,minor_segments=16);return fin(m)
def mesh(v,f,m,bev=0,sm=False):
    d=bpy.data.meshes.new('x');d.from_pydata(v,[],f);o=bpy.data.objects.new('x',d);bpy.context.scene.collection.objects.link(o)
    bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent();bpy.ops.object.mode_set(mode='OBJECT');return fin(m,bev,sm,seg=3)
def lathe(p,m,l=(0,0,0),n=64):
    v=[];f=[];k=len(p)
    for i in range(n):
        a=i/n*math.tau
        for r,z in p:v.append((r*math.cos(a)+l[0],r*math.sin(a)+l[1],z+l[2]))
    for i in range(n):
        for j in range(k-1):f.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    return mesh(v,f,m,0,True)
def ext(pts,h,m,bev=.04,rot=(math.pi/2,0,0),l=(0,0,0)):
    n=len(pts);v=[(x,y,-h/2) for x,y in pts]+[(x,y,h/2) for x,y in pts];f=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    o=mesh(v,f,m,bev,False);o.rotation_euler=rot;o.location=l;return o
def grp(objs,l=(0,0,0),r=(0,0,0),s=1):
    e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
    for o in objs:
        if not o.parent:o.parent=e
    e.location=l;e.rotation_euler=r;e.scale=(s,)*3;return e
F=[[(0,0)],[(-1,-1),(1,1)],[(-1,-1),(0,0),(1,1)],[(-1,-1),(1,1),(-1,1),(1,-1)],[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],[(-1,-1),(1,1),(-1,1),(1,-1),(-1,0),(1,0)]]
def die(m,pm,l=(0,0,0),r=(.12,.0,.6),s=1,bev=.15,inner=False):
    o=[cube(m,bev=bev)]
    for i,n in enumerate([0,5,1,4,2,3]):
        k=-1 if i%2 else 1;a=i>>1
        for u,w in F[n]:
            u*=.25;w*=.25;d=.5*k
            p=(d,u,w) if a==0 else (u,d,w) if a==1 else (u,w,d);q=(.03,.095,.095) if a==0 else (.095,.03,.095) if a==1 else (.095,.095,.03)
            b=ball(pm,p,1,q);o.append(b)
    return grp(o,l,r,s)
def shot(name,s):
    s.render.filepath=f'/tmp/m/r2/it/{name}.png';bpy.ops.render.render(write_still=True)
