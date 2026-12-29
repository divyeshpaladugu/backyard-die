# the die table on the Play page, in focus, lit by the place behind it. python playtable.py PLACE table|cooler samples
from kit import *
import numpy as np
PL,WHAT,SMP=sys.argv[1],sys.argv[2],int(sys.argv[3])
KEY={'backyard':((1,.95,.82),2.6,(.62,.78,1),.8),'frat-house':((.70,.72,1),1.5,(.42,.46,1),.62),'tailgate':((1,.82,.62),2.0,(.62,.62,1),.6),'beach':((1,.74,.56),2.2,(.72,.6,1),.62),'rooftop':((.72,.70,1),1.3,(.42,.42,1),.58)}[PL]
s=reset();s.cycles.samples=SMP;s.cycles.max_bounces=5
for o in list(s.collection.objects):bpy.data.objects.remove(o)
W,H=(1170,1122) if WHAT=='table' else (540,440)
s.render.resolution_x=W;s.render.resolution_y=H
Db=13.;h=2.07;F=2418/780
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);s.collection.objects.link(cam);s.camera=cam;cam.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36
if WHAT=='table':cam.location=(0,0,h);c.lens=36*F;c.shift_y=-.804
else:cam.location=(0,0,h);c.lens=36*F*780/262;c.shift_y=0;cam.rotation_euler=(math.pi/2-math.atan((h-.62)/12.2),0,0)
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(*KEY[2],1);bg.inputs[1].default_value=KEY[3]*(.6 if WHAT=='table' else 1)
l=bpy.data.lights.new('l','SUN');l.energy=KEY[1];l.angle=.2;l.color=KEY[0];o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.rotation_euler=(math.radians(42),math.radians(-18),math.radians(-24))
# the picture behind stands there and glows, so the table shines with its colors
m=bpy.data.materials.new('b');m.use_nodes=True;n=m.node_tree;n.nodes.clear();e=n.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=.62 if WHAT=='table' else 1.2;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'/tmp/m/r2/site/img/bg/play-{PL}.jpg');q=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(t.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],q.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,19,3.0),rotation=(math.pi/2,0,0));b=bpy.context.object;b.scale=(9,16,1);b.data.materials.append(m);b.visible_camera=False
def boards(col,rough=.32):
    m=mat(col,rough,coat=.55);n=m.node_tree;P=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');P.inputs['Coat Roughness'].default_value=.16
    g=n.nodes.new('ShaderNodeNewGeometry');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,.55,1);nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=7;rp=n.nodes.new('ShaderNodeValToRGB');a=hexc(col);rp.color_ramp.elements[0].position=.3;rp.color_ramp.elements[1].position=.72;rp.color_ramp.elements[0].color=(a[0]*.8,a[1]*.8,a[2]*.84,1);rp.color_ramp.elements[1].color=(min(1,a[0]*1.25+.01),min(1,a[1]*1.25+.01),min(1,a[2]*1.15),1)
    bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.02
    n.links.new(g.outputs['Position'],mp.inputs[0]);n.links.new(mp.outputs[0],nz.inputs['Vector']);n.links.new(nz.outputs[0],rp.inputs[0]);n.links.new(rp.outputs[0],P.inputs['Base Color']);n.links.new(nz.outputs[0],bp.inputs['Height']);n.links.new(bp.outputs[0],P.inputs['Normal']);return m
white=mat('#fffaf0',.35,coat=.3);red=mat('#e3170f',.3,coat=.4);ink=mat('#141c33',.5)
def cup(x,y,k=1.12):
    p=[(0,0),(.135,0),(.14,.02),(.15,.12),(.158,.13),(.17,.26),(.178,.27),(.192,.44),(.215,.45),(.222,.468),(.212,.485),(.197,.478),(.187,.46)];o=lathe([(a*k,b*k) for a,b in p[:9]],red,(x,y,0));lathe([(a*k,b*k) for a,b in p[8:]],white,(x,y,0));lathe([(.186*k,.462*k),(.15*k,.1*k),(0,.1*k)],white,(x,y,0))
if WHAT=='table':
    bm=boards('#1c3fae');n_=6
    for i in range(n_):cube(bm,((i-(n_-1)/2)*4/n_,Db-5,-.09),(4/n_-.022,10,.18),.018)
    cube(ink,(0,Db-5,-.12),(3.98,9.98,.1),0)
    # a white stripe near the far edge, painted on
    cube(white,(0,Db-.06,-.012),(4.0,.05,.03),.004)
    for x in(-1.7,1.7):cup(x,Db-.42)
else:
    # the cooler, small and round-edged, standing on the same table
    tl=mat('#12a89c',.3,coat=.5);dk=mat('#0c837a',.35,coat=.3);cy=12.2
    fl=mat('#2350d8',.5);
    cube(tl,(0,cy,.36),(1.02,.66,.68),.075);cube(dk,(0,cy,.045),(.98,.62,.09),.03);cube(white,(0,cy,.755),(1.09,.73,.17),.06);cube(white,(0,cy,.85),(.86,.5,.07),.03)
    cube(yel:=mat('#ffc814',.35,coat=.4),(0,cy-.375,.70),(.17,.05,.15),.02)
    for a in(-1,1):cyl(white,(a*.535,cy,.6),.06,.05,.012,(0,math.pi/2,0),v=32);cube(white,(a*.575,cy-.0,.82),(.05,.07,.46),.02)
    cyl(white,(0,cy,1.03),.04,1.2,.012,(0,math.pi/2,0),v=24)
s.render.filepath=f'/tmp/m/r2/out/pt/{WHAT}-{PL}.png';bpy.ops.render.render(write_still=True)
