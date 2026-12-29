# party lights for the climb in real 3D: same camera angle, sun and sky as places3d.py. python bulb3d.py on|off [first] [last] | wire
from kit import *
import os
A=sys.argv[1];OUT='/tmp/m/r2/b3';os.makedirs(OUT,exist_ok=True)
D=Vector((13,-46,31)).normalized()   # towards the camera, as in places3d.py
RT=Vector((0,0,1)).cross(D).normalized();UP=D.cross(RT).normalized()
def setup(w,h,scale,smp,look=(0,0,0)):
    s=reset();s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=smp
    for o in [o for o in s.collection.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
    l=bpy.data.lights.new('s','SUN');l.energy=3.3;l.color=(1,.94,.82);l.angle=.05;o=bpy.data.objects.new('s',l);s.collection.objects.link(o);o.rotation_euler=(.72,-.42,.1)
    bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.72,.85,1,1);bg.inputs[1].default_value=.75
    c=s.camera;c.data.type='ORTHO';c.data.ortho_scale=scale;c.location=Vector(look)+D*30;c.rotation_euler=(-D).to_track_quat('-Z','Y').to_euler();return s
def tube(pts,r,m,cyc=False,res=5):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=res;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    sp.use_cyclic_u=cyc;o=bpy.data.objects.new('t',cu);bpy.context.scene.collection.objects.link(o);cu.materials.append(m);sp.use_smooth=True;return o
if A=='wire':
    # one full twist of the two-strand cord, straight up the picture, tiles top to bottom
    P=3.0;s=setup(160,480,P,128);m=mat('#20232e',.42,coat=.35)
    for k in(0,1):
        pts=[]
        for i in range(-60,61):
            v=i/40*P;a=v/P*math.tau+k*math.pi;pts.append(UP*v+RT*(.2*math.cos(a))+D*(.2*math.sin(a)))
        tube(pts,.235,m)
    s.render.filepath=OUT+'/wire.png';bpy.ops.render.render(write_still=True);sys.exit()
ANG=[(sd,ln,yw,tip) for sd in(-1,1) for ln,yw,tip in((12,.3,-.10),(20,1.1,.22),(26,2.0,-.22),(33,.7,.12),(40,1.6,-.05))]
a,b=int(sys.argv[2]),int(sys.argv[3])
for n in range(a,b):
    sd,ln,yw,tip=ANG[n];s=setup(560,400,8.4,140,UP*-1.75);on=A=='on'
    rub=mat('#20232e',.42,coat=.35);sock=mat('#262a38',.32,coat=.6);brass=mat('#d9a13a',.28,1)
    # moulded joint on the cord, a short lead that leaves sideways and bends down
    ball(rub,(0,0,0),.3,(1,1,1.15))
    out=(RT*sd+D*.25).normalized();L=math.radians(ln);down=(-UP*math.cos(L)+RT*sd*math.sin(L)+D*tip*1.6).normalized()
    p0=Vector((0,0,0));p1=out*.42;p2=out*.62-UP*.18;p3=p2+down*.45
    pts=[(1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3 for t in[i/16 for i in range(17)]];tube(pts,.13,rub)
    ob=[lathe([(0,0),(.2,0),(.27,-.05),(.31,-.3),(.42,-.38),(.44,-.46),(.44,-1.0),(.4,-1.06),(0,-1.06)],sock)]
    for z in(-.56,-.7,-.84):ob.append(tor(sock,(0,0,z),.445,.035))
    ob.append(lathe([(.36,-1.04),(.4,-1.1),(.36,-1.15),(.4,-1.2),(.35,-1.26),(0,-1.26)],brass))
    pr=[(.33,-1.18),(.36,-1.3),(.5,-1.52),(.72,-1.8),(.86,-2.12),(.88,-2.42),(.78,-2.72),(.56,-2.95),(.28,-3.08),(0,-3.12)]
    # round the outline off (Catmull-Rom), so no corners show
    q_=[pr[0]]+pr+[(-pr[-2][0],pr[-2][1])];pr=[tuple(.5*(2*q_[i][k]+(q_[i+1][k]-q_[i-1][k])*u+(2*q_[i-1][k]-5*q_[i][k]+4*q_[i+1][k]-q_[i+2][k])*u*u+(3*q_[i][k]-q_[i-1][k]-3*q_[i+1][k]+q_[i+2][k])*u**3) for k in(0,1)) for i in range(1,len(q_)-2) for u in[j/6 for j in range(6)]]+[(0,-3.12)]
    if on:
        g=mat('#ffb62e',.12,coat=.45);N=g.node_tree;P=next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED');lw=N.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.4;r=N.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.08;e[0].color=hexc('#ffec9e');e[1].position=.92;e[1].color=hexc('#ea7600');k=e.new(.4);k.color=hexc('#ffbf38')
        N.links.new(lw.outputs['Facing'],r.inputs[0]);N.links.new(r.outputs[0],P.inputs['Emission Color']);P.inputs['Emission Strength'].default_value=.86;P.inputs['Base Color'].default_value=hexc('#5a2c00');ob.append(lathe(pr,g))
    else:
        # smoky clear glass: see-through in the middle, darker at the rim, with the wire inside
        g=mat('#c9d6f2',.05,coat=1);N=g.node_tree;P=next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED');lw=N.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;r=N.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.05;e[0].color=(.34,)*3+(1,);e[1].position=.9;e[1].color=(.95,)*3+(1,)
        c2=N.nodes.new('ShaderNodeValToRGB');q=c2.color_ramp.elements;q[0].color=hexc('#dfe8fb');q[1].color=hexc('#6f83b8');q[1].position=.9
        N.links.new(lw.outputs['Facing'],r.inputs[0]);N.links.new(r.outputs[0],P.inputs['Alpha']);N.links.new(lw.outputs['Facing'],c2.inputs[0]);N.links.new(c2.outputs[0],P.inputs['Base Color']);ob.append(lathe(pr,g))
        f=mat('#4a3a2c',.4,.4);ob.append(lathe([(0,-1.2),(.12,-1.2),(.1,-1.75),(0,-1.8)],mat('#eef3ff',.2)))
        ob+=[tube([(.36*math.sin(i/40*math.tau*1.0-math.pi)*(1 if i%40 else 0) if 0 else -.38*math.cos(i/40*math.pi),0,-1.72-.62*math.sin(i/40*math.pi)+.1*math.sin(i/40*math.pi*7)) for i in range(41)],.04,f)]
    e_=grp(ob);e_.rotation_mode='QUATERNION';e_.rotation_quaternion=(-down).to_track_quat('Z','Y')@__import__('mathutils').Quaternion((0,0,1),yw);e_.location=p3
    s.render.filepath=f'{OUT}/{A}-{n}.png';bpy.ops.render.render(write_still=True)
