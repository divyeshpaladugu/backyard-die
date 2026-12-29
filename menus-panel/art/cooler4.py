# the cooler your stickers are on. It stands on the table, so it brings its own shadow. python cooler4.py FACE_PX samples out
from kit import *
FP,SMP,OUT=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
U=64.;s=reset();s.cycles.samples=SMP;s.cycles.max_bounces=6
for o in list(s.collection.objects):bpy.data.objects.remove(o)
W=390/U;fh=FP/U;LID=.62;TOP=.36;pad=.45;Hh=fh+LID+TOP+pad+.12
s.render.resolution_x=1170;s.render.resolution_y=round(1170*Hh/W)
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);s.collection.objects.link(cam);s.camera=cam;c.type='ORTHO';c.ortho_scale=max(W,Hh);c.sensor_fit='HORIZONTAL';c.ortho_scale=W
T=math.radians(9);zc=Hh/2-pad;cam.location=(0,-20*math.cos(T),zc+20*math.sin(T));cam.rotation_euler=(math.pi/2-T,0,0)
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.50,.58,1,1);bg.inputs[1].default_value=.5
def sun(e,col,r,a=.12):l=bpy.data.lights.new('l','SUN');l.energy=e;l.angle=a;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.rotation_euler=[math.radians(v) for v in r]
def area(loc,e,sx,sy,col,aim=(0,0,1)):l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.energy=e;l.size=sx;l.size_y=sy;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(aim)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
sun(1.55,(1,.90,.74),(48,-14,-20));area((-6,-5,5),105,1.6,5,(1,.93,.82));area((6,-3,3),80,1,5,(.66,.72,1));area((0,5,6),150,7,1.2,(1,.78,.5))
def plastic(h,r=.34):
    m=mat(h,r,coat=.35);n=m.node_tree;P=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');P.inputs['Coat Roughness'].default_value=.12
    g=n.nodes.new('ShaderNodeNewGeometry');z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=90;z.inputs['Detail'].default_value=2;b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.05;b.inputs['Distance'].default_value=.01;n.links.new(g.outputs['Position'],z.inputs[0]);n.links.new(z.outputs[0],b.inputs['Height']);n.links.new(b.outputs[0],P.inputs['Normal']);return m
TE=plastic('#0b9e93');DK=plastic('#0a7d78');WH=plastic('#ece9e6',.3);K=mat('#1b2236',.45,coat=.3)
w=5.3;d=2.6
# body: a foot, the tub, a raised rim frame round the front so the stickers sit in a shallow panel
cube(DK,(0,0,.09),(w-.16,d-.16,.2),.07);cube(TE,(0,0,.12+fh/2-.02),(w,d,fh-.12),.3)
for z,h in((.3,.10),(fh-.12,.10)):cube(TE,(0,-.03,z),(w+.06,d+.02,h),.05)
for x in(-1,1):cube(TE,(x*(w/2-.09),-.03,fh/2+.08),(.16,d+.02,fh-.34),.07)
# lid: a crisp seam, a deep lip, a stepped top
cube(K,(0,0,fh+.02),(w-.1,d-.1,.08),.02);cube(WH,(0,0,fh+.22),(w+.2,d+.2,.36),.14);cube(WH,(0,0,fh+.42),(w-.5,d-.5,.26),.11)
# latch
cube(WH,(0,-d/2-.13,fh+.1),(.74,.13,.40),.055);cube(K,(0,-d/2-.205,fh+.02),(.42,.03,.07),.012)
# handle: straight, thick, resting back on the lid
for x in(-1,1):
    cyl(WH,(x*(w/2+.16),-.1,fh-.32),.2,.16,.04,(0,math.pi/2,0));cube(DK,(x*(w/2+.2),.05,fh+.25),(.12,.2,1.22),.05,(math.radians(-10),0,0))
cube(DK,(0,.16,fh+.84),(w+.52,.2,.17),.075)
g=bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,0));bpy.context.object.is_shadow_catcher=True
s.render.filepath=OUT;bpy.ops.render.render(write_still=True);print('SIZE',s.render.resolution_x/3,s.render.resolution_y/3)
