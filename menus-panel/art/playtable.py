# the die table on the Play page, in focus, lit by the place behind it. python playtable.py PLACE table|cooler samples
from kit import *
import numpy as np
PL,WHAT,SMP=sys.argv[1],sys.argv[2],int(sys.argv[3]);CUP=WHAT[4:] if WHAT[:4]=='cup-' else '';OUT=WHAT;WHAT='table' if CUP or WHAT=='table' else WHAT  # table: no cups, only their shadows. cup-COLOR: only the two cups
KEY={'backyard':((1,.95,.82),2.6,(.62,.78,1),.8),'frat-house':((.70,.72,1),1.5,(.42,.46,1),.62),'tailgate':((1,.82,.62),2.0,(.62,.62,1),.6),'beach':((1,.74,.56),2.2,(.72,.6,1),.62),'rooftop':((.72,.70,1),1.3,(.42,.42,1),.58)}[PL]
s=reset();s.cycles.samples=SMP;s.cycles.max_bounces=5
for o in list(s.collection.objects):bpy.data.objects.remove(o)
W,H=(1170,1122) if WHAT=='table' else (540,440)
KEY=(tuple(.4*v+.6 for v in KEY[0]),KEY[1]*1.15,tuple(.35*v+.65*.85 for v in KEY[2]),KEY[3]*1.5) if CUP else KEY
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
import struct
d=open('/tmp/m/r2/site/items/cup.bin','rb').read();n_v,n_i=struct.unpack('<II',d[:8]);V=np.frombuffer(d,'<f4',n_v*3,8).reshape(-1,3);UV=np.frombuffer(d,'<f4',n_v*2,8+n_v*24).reshape(-1,2);I=np.frombuffer(d,'<u2',n_i,8+n_v*32).reshape(-1,3)
def cup(x,y):  # the cup from the match, in the color you have equipped
    e=bpy.data.meshes.new('c');e.from_pydata([(p[0],-p[2],p[1]) for p in V.tolist()],[],I.tolist());L=e.uv_layers.new();ix=np.empty(len(e.loops),int);e.loops.foreach_get('vertex_index',ix);L.data.foreach_set('uv',UV[ix].astype('f4').ravel());o=bpy.data.objects.new('c',e);s.collection.objects.link(o);[setattr(p,'use_smooth',True) for p in e.polygons];k=.56/float(np.ptp(V[:,1]));o.scale=(k,)*3;o.location=(x,y,-float(V[:,1].min())*k)
    ma=mat('#ffffff',.2 if CUP=='gold' else .38,0,coat=.9 if CUP=='gold' else .35);tt=ma.node_tree.nodes.new('ShaderNodeTexImage');tt.image=bpy.data.images.load(f"/mnt/project-files/menus/unity/pictures/cups/cup-{CUP or 'red'}.png",check_existing=True);P=next(z for z in ma.node_tree.nodes if z.type=='BSDF_PRINCIPLED');ma.node_tree.links.new(tt.outputs[0],P.inputs['Base Color']);e.materials.append(ma)
    if CUP=='gold':  # the approved gold shine: a picture of a gold ball, looked up by which way the cup faces. The white inside stays plain
        N=ma.node_tree;Y=lambda k,**a:[(q:=N.nodes.new('ShaderNode'+k)),[setattr(q,b,v) for b,v in a.items()]][0];ge=Y('NewGeometry');vt=Y('VectorTransform',vector_type='NORMAL',convert_from='WORLD',convert_to='CAMERA');mp=Y('Mapping');mp.inputs[1].default_value=(.5,.5,0);mp.inputs[3].default_value=(.49,.49,0);gi=Y('TexImage');gi.image=bpy.data.images.load('/mnt/project-files/menus/unity/pictures/cups/gold-shine.jpg',check_existing=True);em=Y('Emission');em.inputs[1].default_value={'backyard':1.05,'frat-house':.88,'tailgate':.95,'beach':.95,'rooftop':.85}[PL]
        sp=Y('SeparateColor');a=Y('Math',operation='SUBTRACT');g=Y('Math',operation='GREATER_THAN');g.inputs[1].default_value=.15;ms=Y('MixShader');ou=next(z for z in N.nodes if z.type=='OUTPUT_MATERIAL')
        for u,v in((ge.outputs['Normal'],vt.inputs[0]),(vt.outputs[0],mp.inputs[0]),(mp.outputs[0],gi.inputs[0]),(gi.outputs[0],em.inputs[0]),(tt.outputs[0],sp.inputs[0]),(sp.outputs[0],a.inputs[0]),(sp.outputs[2],a.inputs[1]),(a.outputs[0],g.inputs[0]),(g.outputs[0],ms.inputs[0]),(P.outputs[0],ms.inputs[1]),(em.outputs[0],ms.inputs[2]),(ms.outputs[0],ou.inputs[0])):N.links.new(u,v)
    if not CUP:o.visible_camera=False;o.visible_glossy=False
if WHAT=='table':
    bm=boards('#1c3fae');n_=6
    for i in range(n_):cube(bm,((i-(n_-1)/2)*4/n_,Db-5,-.09),(4/n_-.022,10,.18),.018)
    cube(ink,(0,Db-5,-.12),(3.98,9.98,.1),0)
    # a white stripe near the far edge, painted on
    cube(white,(0,Db-.06,-.012),(4.0,.05,.03),.004)
    if CUP:
        for o in s.collection.objects:o.visible_camera=False
        s.render.use_border=True;s.render.border_min_x=0;s.render.border_max_x=1;s.render.border_min_y=1-262/H;s.render.border_max_y=1
    for x in(-1.7,1.7):cup(x,Db-.42)
else:
    # the cooler, small and round-edged, standing on the same table
    tl=mat('#12a89c',.3,coat=.5);dk=mat('#0c837a',.35,coat=.3);cy=12.2
    fl=mat('#2350d8',.5);
    cube(tl,(0,cy,.36),(1.02,.66,.68),.075);cube(dk,(0,cy,.045),(.98,.62,.09),.03);cube(white,(0,cy,.755),(1.09,.73,.17),.06);cube(white,(0,cy,.85),(.86,.5,.07),.03)
    cube(yel:=mat('#ffc814',.35,coat=.4),(0,cy-.375,.70),(.17,.05,.15),.02)
    for a in(-1,1):cyl(white,(a*.535,cy,.6),.06,.05,.012,(0,math.pi/2,0),v=32);cube(white,(a*.575,cy-.0,.82),(.05,.07,.46),.02)
    cyl(white,(0,cy,1.03),.04,1.2,.012,(0,math.pi/2,0),v=24)
s.render.filepath=f'/tmp/m/r2/out/pt/{OUT}-{PL}.png';bpy.ops.render.render(write_still=True)
