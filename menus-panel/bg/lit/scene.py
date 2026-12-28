import bpy,sys,math,random
from mathutils import Vector
which=sys.argv[1];out=sys.argv[2];SC=float(sys.argv[3]);SPP=int(sys.argv[4])
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=4
S.render.threads_mode='FIXED';S.render.threads=2
S.render.resolution_x=780;S.render.resolution_y=1688;S.render.resolution_percentage=int(SC*100)
S.view_settings.view_transform='Standard'
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return[(x/12.92 if x<.04 else((x+.055)/1.055)**2.4)for x in c]+[1]
def mat(c,e=0,r=.6):
    m=bpy.data.materials.new('m');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin(c);b.inputs['Roughness'].default_value=r
    if e:b.inputs['Emission Color'].default_value=lin(c);b.inputs['Emission Strength'].default_value=e
    return m
def put(m):o=bpy.context.object;o.data.materials.append(m);return o
def box(x,y,z,w,d,h,m,bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=put(m);o.scale=(w,d,h);bpy.ops.object.transform_apply(location=False)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def ball(x,y,z,r,m,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=20,ring_count=12);o=put(m);o.scale=s;bpy.ops.object.shade_smooth();return o
def cyl(x,y,z,r,h,m,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z));o=put(m);return o
def poly(v,f,m):
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);o=bpy.data.objects.new('p',me);S.collection.objects.link(o);me.materials.append(m);return o
def lamp(x,y,z,p,c,r=.1):
    l=bpy.data.lights.new('l','POINT');l.energy=p;l.color=lin(c)[:3];l.shadow_soft_size=r;o=bpy.data.objects.new('l',l);o.location=(x,y,z);S.collection.objects.link(o)
def area(loc,to,size,p,c):
    l=bpy.data.lights.new('a','AREA');l.energy=p;l.color=lin(c)[:3];l.size=size;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);o.visible_camera=False
def string(a,b,sag,n,r,m):
    for i in range(n):
        t=(i+.5)/n;ball(*[a[k]+(b[k]-a[k])*t-(sag*4*t*(1-t) if k==2 else 0)for k in range(3)],r,m)
def sky(y,stops,top=22):
    me=poly([(-60,y,-5),(60,y,-5),(60,y,50),(-60,y,50)],[(0,1,2,3)],None or mat('#000000'))
    m=bpy.data.materials.new('sky');m.use_nodes=True;n=m.node_tree;n.nodes.clear()
    g=n.nodes.new('ShaderNodeNewGeometry');s=n.nodes.new('ShaderNodeSeparateXYZ');mr=n.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=0;mr.inputs[2].default_value=top
    r=n.nodes.new('ShaderNodeValToRGB');e=n.nodes.new('ShaderNodeEmission');o=n.nodes.new('ShaderNodeOutputMaterial')
    n.links.new(g.outputs['Position'],s.inputs[0]);n.links.new(s.outputs[2],mr.inputs[0]);n.links.new(mr.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],o.inputs[0])
    el=r.color_ramp.elements;el[0].position,el[0].color=stops[0][0],lin(stops[0][1]);el[1].position,el[1].color=stops[-1][0],lin(stops[-1][1])
    for p,c in stops[1:-1]:q=el.new(p);q.color=lin(c)
    me.data.materials[0]=m
def world(c,s):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=lin(c);w.node_tree.nodes['Background'].inputs[1].default_value=s
def camera(A,focus=3.75,hy=700):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=(0,0,1.3);o.rotation_euler=(math.pi/2,0,0)
    c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=24*2325/1688;c.shift_y=-(844-hy)/1688
    c.dof.use_dof=True;c.dof.focus_distance=focus;c.dof.aperture_fstop=(c.lens/1000)/A;c.clip_end=300
WHITE=mat('#fffaf0');bulb=mat('#ffc66a',9);leaf=[mat('#1d5a55'),mat('#2a6b58'),mat('#1c4a62')]
def tree(x,y,z,r,n=16):
    for i in range(n):
        a=random.uniform(0,6.28);k=random.uniform(.2,1)*r;ball(x+math.cos(a)*k,y+random.uniform(-.5,.5)*r,z+math.sin(a)*k*.9,r*random.uniform(.3,.5),leaf[i%3])
def house(Y):
    wall=mat('#b9c3ee');trim=mat('#eef0ff');glass=mat('#e8923f',.62);dark=mat('#26357e');roof=mat('#3b4aa6')
    box(0,Y+1.6,2.2,4.5,2,4.4,wall)
    for i in range(17):box(0,Y+.59,.6+i*.17,4.5,.03,.02,mat('#7f8cd0'))
    box(0,Y,.3,5.1,2.6,.5,mat('#8b97d8'))
    for i in range(3):box(0,Y-1.4-.3*i,.42-.14*i,1.5,.32,.14,trim)
    for x in(-2.2,-.85,.85,2.2):
        cyl(x,Y-1,1.85,.15,2.6,trim,.125);box(x,Y-1,3.12,.42,.42,.12,trim);box(x,Y-1,.62,.42,.42,.12,trim)
    box(0,Y-.3,3.35,5,1.9,.34,trim);box(0,Y-.35,3.56,5.3,2.1,.1,trim)
    a=Y-1.3
    poly([(-2.65,a,3.6),(2.65,a,3.6),(0,a,4.85),(-2.65,Y+3,3.6),(2.65,Y+3,3.6),(0,Y+3,4.85)],[(0,1,2)],mat('#a3aeea'))
    for s in(-1,1):
        o=box(s*1.36,Y+.6,4.26,3.05,4.1,.15,roof);o.rotation_euler=(0,s*math.atan2(1.25,2.65),0)
        o=box(s*1.36,a-.05,4.2,3.0,.12,.15,trim);o.rotation_euler=(0,s*math.atan2(1.25,2.65),0)
    box(0,a-.03,4.02,.34,.08,.4,trim);box(0,a-.08,4.02,.24,.06,.3,mat('#8a78b8',.25))
    # door open to a lit hall, windows
    box(0,Y+.58,1.65,1.2,.1,2.2,trim);box(0,Y+.52,1.6,.86,.1,2.0,glass)
    for x in(-1.52,1.52):
        box(x,Y+.58,1.85,.86,.08,1.5,trim);box(x,Y+.53,1.85,.66,.08,1.3,glass);box(x,Y+.48,1.85,.05,.05,1.3,trim);box(x,Y+.48,1.85,.66,.05,.05,trim)
        for s in(-1,1):box(x+s*.55,Y+.5,1.85,.2,.06,1.5,dark)
    for x in(-1.95,1.95,-1.3,1.3):
        for i in range(5):box(x*1.0+(i-2)*.12,Y-1,.95,.04,.04,.5,trim)
    lamp(0,Y-.3,2.9,38,'#ff9e48');lamp(-1.5,Y-.4,2.9,18,'#ff9e48');lamp(1.5,Y-.4,2.9,18,'#ff9e48');lamp(0,Y-2.4,1.2,40,'#ffb45c')

HY=700
def P(px,py,d):return((px-390)*d/2325,d,1.3+(HY-py)*d/2325)
def ustring(d=8,n=11,a=(214,20),b=(566,20),low=212,r=.027,m=bulb):   # hangs between the two cards, never behind them
    A=P(*a,d);B=P(*b,d);string(A,B,(low-(a[1]+b[1])/2)*d/2325,n,r,m)
def gable(x,y,z,w,d,h,m):poly([(x-w/2,y,z),(x+w/2,y,z),(x,y,z+h),(x-w/2,y+d,z),(x+w/2,y+d,z),(x,y+d,z+h)],[(0,1,2),(0,2,5,3),(1,4,5,2)],m)
# One table per place. The place itself hangs behind it as a glowing picture the camera can't see, so the paint and
# cup rims pick up its colours; the sun or bulbs sit where that place's light comes from; two stand-ins cast the guys' shadows.
# world colour, strength, backdrop glow, lights: ('sun', from, power, colour, softness) or ('area', from, size, power, colour)
LIT={
 'backyard':  ('#ffeccb',.85,1.1,[('sun',(3.4,3.6,4.2),5.6,'#ffd08a',.10)]),
 'frat-house':('#7f90ff',.62,1.5,[('area',(-1.6,.6,2.2),1.6,46,'#c4ccff'),('area',(0,7.5,2.0),1.6,150,'#ff9a48')]),
 'tailgate':  ('#c4a4dc',.66,1.4,[('area',(-3,1.4,3),2,62,'#ffc49a'),('area',(-1.1,7.5,4.6),.7,120,'#fff0d8'),('area',(1.1,7.5,4.6),.7,120,'#fff0d8')]),
 'beach':     ('#ffc9c2',.95,1.3,[('sun',(1.5,4.6,3.0),4.4,'#ffb380',.12)]),
 'rooftop':   ('#4a62d0',.55,1.5,[('area',(-1.6,.6,2.2),1.6,36,'#b4beff'),('area',(-1.9,6.5,2.1),.6,60,'#ffb45e'),('area',(1.9,6.5,2.1),.6,60,'#ffb45e'),('area',(0,8,3),3,60,'#ff7cb8')])}
if which.startswith('table-'):
    p=which[6:];wc,ws,glow,lights=LIT[p]
    camera(.02);world(wc,ws);S.render.film_transparent=True
    S.render.use_border=True;S.render.border_min_x=0;S.render.border_max_x=1;S.render.border_min_y=0;S.render.border_max_y=760/1688
    im=bpy.data.images.load('/tmp/bg/lit/wood.png')
    m=mat('#2450a8',0,.5);n=m.node_tree;n.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.07;t=n.nodes.new('ShaderNodeTexImage');t.image=im;n.links.new(t.outputs[0],n.nodes['Principled BSDF'].inputs['Base Color'])
    me=poly([(-.8,.7,.75),(.8,.7,.75),(.8,3.4,.75),(-.8,3.4,.75)],[(0,1,2,3)],m);uv=me.data.uv_layers.new();
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=c
    box(0,3.41,.742,1.6,.03,.022,mat('#6f97e8'),.006)
    for x in(-.466,.466):
        red=mat('#e02a1a',0,.35);cyl(x,3.28,.81,.034,.118,red,.047);bpy.ops.mesh.primitive_torus_add(major_radius=.047,minor_radius=.0045,location=(x,3.28,.869));put(WHITE);cyl(x,3.28,.862,.044,.004,mat('#9cc4e8',0,.1))
    d=11;w=780*d/2325;h=1688*d/2325;top=1.3+700*d/2325
    q=poly([(-w/2,d,top-h),(w/2,d,top-h),(w/2,d,top),(-w/2,d,top)],[(0,1,2,3)],mat('#000000'));uv=q.data.uv_layers.new()
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=c
    b=bpy.data.materials.new('back');b.use_nodes=True;n=b.node_tree;n.nodes.clear();t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'/tmp/bg/lit/r-{p}.png');e=n.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=glow;o=n.nodes.new('ShaderNodeOutputMaterial')
    n.links.new(t.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],o.inputs[0]);q.data.materials[0]=b;q.visible_camera=False;q.visible_shadow=False
    sk=mat('#8a6a58',0,.9)
    for x in(-.287,.294):
        for o in(ball(x,3.78,1.12,1,sk,(.25,.15,.42)),ball(x,3.78,1.62,.15,sk),cyl(x,3.78,.4,.17,.8,sk)):o.visible_camera=False
    for l in lights:
        if l[0]=='sun':
            L_=bpy.data.lights.new('s','SUN');L_.energy=l[2];L_.color=lin(l[3])[:3];L_.angle=l[4];o=bpy.data.objects.new('s',L_);S.collection.objects.link(o);o.rotation_euler=(-Vector(l[1])+Vector((0,0,0))).to_track_quat('-Z','Y').to_euler()
        else:area(l[1],(0,3,.75),l[2],l[3],l[4])
if which=='frat-house':
    camera(.06);world('#5a6fe0',.55);area((-5,2,6),(0,6,.8),3,260,'#b8c4ff')
    sky(70,[(0,'#ff9d7a'),(.16,'#f2849a'),(.36,'#8a68cf'),(.6,'#3a4fbe'),(1,'#1b3592')])
    house(16);box(0,30,-.05,80,80,.1,mat('#2f7a5c'));box(0,13,.0,1.5,6,.03,mat('#8c93cf'))
    tree(-3.7,19,3.0,1.5);tree(3.8,19,3.3,1.6);tree(-3.1,14.5,.45,.55);tree(3.1,14.5,.45,.55);tree(-2.0,14.3,.35,.35,8);tree(2.0,14.3,.35,.35,8)
    ustring();area((-6,4,9),(0,16,2),4,900,'#8fa2ff')
if which=='backyard':
    HY=640;camera(.055,hy=HY);world('#cfe0c0',.5)
    sky(70,[(0,'#ffca70'),(.3,'#ffbf66'),(.55,'#ffd79a'),(.8,'#b9d2c0'),(1,'#7db4c4')])
    box(0,30,-.05,80,80,.1,mat('#5f9a3a'))
    fm=[mat('#aeb4b4'),mat('#a0a8aa'),mat('#b9bbb4')]
    for i in range(-16,17):
        x=i*.3;box(x,10,1.12,.275,.06,2.1,fm[i%3]);cyl(x,10,2.17,.137,.12,fm[i%3],.05)
    for z in(.55,1.75):box(0,9.93,z,10,.07,.13,fm[1])
    for x in(-3.0,-.02,3.0):box(x,9.9,1.2,.2,.16,2.5,fm[0])
    # neighbour's roof, far trees, the oak
    box(1.5,15,2.4,3.4,2,2.6,mat('#a9c4cc'));gable(1.5,13.9,3.6,4,2.4,1.2,mat('#4d7c98'));box(.75,13.95,3.0,.62,.1,.62,mat('#f4f1e2'));box(.75,13.9,3.0,.48,.1,.48,mat('#5d86a0'))
    leaf=[mat('#5f9440'),mat('#7aa848'),mat('#4a8446')]
    for x in(-5,-3.4,-1.7,.1,4.6):tree(x,20,2.6,1.5,12)
    leaf=[mat('#3f7a32'),mat('#558f36'),mat('#2f6a38')]
    cyl(-1.02,8.6,2.2,.23,4.6,mat('#7a6a5c'),.15)
    o=cyl(-.55,8.6,3.35,.1,1.5,mat('#7a6a5c'),.06);o.rotation_euler=(0,.85,0)
    for c in((-1.5,3.6,.75),(-.75,3.7,.65),(-.15,3.95,.5),(.6,4.1,.45),(1.4,4.0,.5),(-1.9,3.2,.5),(1.9,3.7,.55)):tree(c[0],8.8,c[1],c[2],14)
    tree(-2.1,9.4,.35,.45,9);tree(2.0,9.4,.35,.45,9);tree(.25,9.6,.18,.22,7)
    for i in range(14):ball(random.uniform(-2.4,2.4),9.0+random.uniform(-.4,.4),.35,.045,mat(random.choice(['#ffd23c','#fff2de','#ff8a5c'])))
    ustring(d=7.5);area((7,5,7),(0,10,1),1.5,1500,'#ffc06a');area((-4,1,6),(0,9,1),4,260,'#d5e8ff')
if which=='tailgate':
    HY=640;camera(.05,hy=HY);world('#6f7fc0',.5)
    sky(140,[(0,'#ff9a4e'),(.3,'#f77f58'),(.62,'#b0607e'),(.88,'#5a5aa0'),(1,'#33448a')],41)
    box(0,60,-.05,300,130,.1,mat('#4f8a3e'))
    # stadium bowl
    con=mat('#a08cc0',.2);dk=mat('#57488c',.2);wh=mat('#fff0cf',2.2)
    for i in range(-14,15):
        a=i*.075;x=math.sin(a)*38;y=88-math.cos(a)*38
        o=box(x,y,8.7,2.95,1,2.0,con);o.rotation_euler=(0,0,a)
        o=box(x,y+.8,4.5,2.95,1,8,dk);o.rotation_euler=(0,0,a);o=box(x,y-.2,4.2,.7,1.4,8,con);o.rotation_euler=(0,0,a)
        o=box(x,y+.2,5.2,2.95,1,.5,con);o.rotation_euler=(0,0,a)
    for px in(262,518):
        X,Y_,Z=P(px,150,50);box(X,Y_,Z/2,.28,.28,Z,con);box(X,Y_-.1,Z,2.5,.2,1.4,dk)
        for u in range(4):
            for v in range(2):ball(X+(u-1.5)*.6,Y_-.4,Z+(v-.5)*.64,.21,wh)
    # tent with party lights, a red pickup under it
    tw=mat('#fff3dc');d=13
    ex=1.75;pz=3.42;ez=2.45
    poly([(-ex,d-1.7,ez),(ex,d-1.7,ez),(ex,d+1.7,ez),(-ex,d+1.7,ez),(0,d,pz)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],tw)
    for i in range(10):box(-ex+(i+.5)*ex*.2,d-1.72,ez-.12,ex*.2,.04,.28,mat('#e02a1a')if i%2 else tw)
    for x in(-ex,ex):box(x,d-1.7,1.3,.07,.07,2.6,tw)
    string((-ex,d-1.9,ez-.25),(ex,d-1.9,ez-.25),.22,9,.045,bulb)
    red=mat('#c92f24',0,.3);box(0,d,.85,1.7,2.4,.65,red,.08);box(0,d+.4,1.5,1.4,1.2,.75,red,.15);box(0,d-.22,1.55,1.15,.06,.45,mat('#7f9fc8',.3));box(0,d-1.24,.55,1.7,.08,.14,mat('#d9dcec'))
    for x in(-.75,.75):box(x,d-1.25,.95,.14,.05,.34,mat('#ff5a3c',2))
    for x in(-.7,.7):bpy.ops.mesh.primitive_cylinder_add(radius=.33,depth=.25,location=(x,d-.7,.33),rotation=(0,math.pi/2,0));put(mat('#26305c'))
    leaf=[mat('#e07a2a'),mat('#f0a032'),mat('#c94f2a')]
    tree(-3.6,17,2.6,1.5);tree(3.6,17,2.8,1.5);tree(-6,28,4,2.2);tree(6,28,4,2.2)
    lamp(0,d-.6,2.4,75,'#ffb868',.3);area((-6,3,9),(0,13,2),4,700,'#ffc49a');area((5,2,6),(0,13,1),4,300,'#a9b4ff')
if which=='beach':
    HY=405;camera(.05,hy=HY);world('#ffb8b0',.55)
    sky(150,[(0,'#ffe0a0'),(.12,'#ffb98a'),(.42,'#ff8f94'),(.78,'#e2709e'),(1,'#b564a8')])
    box(0,12,-.05,80,24,.1,mat('#f3cfa6'))
    sea=mat('#2a9fae',.38,1);sea.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0;poly([(-200,13.5,.02),(200,13.5,.02),(200,149,.02),(-200,149,.02)],[(0,1,2,3)],sea)
    foam=mat('#fff4ea',.25)
    for y,h in((13.4,.05),(15.2,.05),(18.5,.07)):box(0,y,h/2,60,.5,h,foam)
    glit=mat('#ffd9a0',1.1)
    for i in range(26):
        y=random.uniform(26,90);box(random.gauss(0,.012*y),y,.06,.02*y*random.uniform(.4,1.3),.4,.03,glit)
    # clouds
    cm=mat('#ffc2b4',.35)
    for px,py,w in((250,300,1),(120,95,1.2),(660,390,.8),(420,95,.9)):
        for q in range(7):
            X,Y_,Z=P(px+(q-3)*26*w,py+random.uniform(-6,6),120);ball(X,Y_,Z,1.5*w*(1-abs(q-3)*.2),cm,(1.6,1,.55))
    # pier, left to middle
    w=mat('#7a6fa8');X0,_,Z0=P(-20,384,30);X1,_,_=P(296,384,30)
    box((X0+X1)/2,30,Z0,X1-X0,1.6,.22,w)
    for i in range(9):x=X0+(X1-X0)*(i+.5)/9;box(x,29.6,Z0/2,.13,.13,Z0,w);box(x,29.3,Z0+.3,.07,.07,.5,w)
    box((X0+X1)/2,29.3,Z0+.52,X1-X0,.07,.07,w);box(X1-.75,30,Z0+.75,1.1,1.2,1.2,mat('#fff0dc'));gable(X1-.75,29.3,Z0+1.3,1.5,1.4,.7,mat('#e2503c'))
    # lifeguard stand
    d=14;X,_,Zf=P(420,322,d);W_=mat('#fff3e0');T=mat('#2a9d9a');R_=mat('#e8432f')
    box(X,d,Zf,1.35,1.3,.09,W_)
    for sx in(-.55,.55):
        o=box(X+sx,d-.4,Zf/2,.1,.1,Zf,W_);o=box(X+sx,d+.4,Zf/2,.1,.1,Zf,W_)
    o=box(X,d-.4,Zf/2,.07,.06,1.6,W_);o.rotation_euler=(0,.8,0);o=box(X,d-.4,Zf/2,.07,.06,1.6,W_);o.rotation_euler=(0,-.8,0)
    box(X,d+.15,Zf+.48,.95,.8,.9,T);box(X,d-.27,Zf+.55,.5,.05,.42,mat('#ffcf8a',.7));gable(X,d-.6,Zf+.92,1.35,1.4,.36,R_)
    box(X,d-.6,Zf+.36,1.35,.04,.05,W_)
    for sx in(-.65,-.33,.33,.65):box(X+sx,d-.6,Zf+.2,.05,.04,.36,W_)
    box(X-.62,d,Zf+1.0,.03,.03,1.5,W_);box(X-.8,d,Zf+1.6,.34,.02,.24,mat('#ffc814',.3))
    area((2,60,14),(0,10,1),8,9000,'#ffb27a');area((-5,1,7),(0,11,1.5),4,650,'#ffd8c8')
if which=='rooftop':
    HY=640;camera(.055,hy=HY);world('#2a3f8c',.45)
    sky(170,[(0,'#e0679a'),(.22,'#9a4f9c'),(.45,'#3f4796'),(.75,'#1b2c6c'),(1,'#101f52')],46)
    box(0,8,-.05,30,14,.1,mat('#3f6a90'))
    br=[mat('#50609a'),mat('#465690')]
    for r_ in range(7):
        for i in range(-10,11):box(i*.42+(r_%2)*.21,10,.09+r_*.17,.405,.3,.155,br[(i+r_)%2],.01)
    box(0,10,1.27,9,.42,.1,mat('#8a9ac8'))
    win=[mat('#ffb45e',1.3),mat('#ffd08a',1.1),mat('#6fb8d8',.7)]
    for i,(px,top,w,d) in enumerate([(30,330,150,50),(150,400,120,42),(255,425,110,38),(352,290,104,55),(452,235,92,60),(545,385,120,44),(640,300,120,52),(750,370,130,46)]):
        X,Y_,Z=P(px,top,d);w*=d/2325;box(X,Y_+2,Z/2,w,3,Z,mat(['#2a4390','#344f9e','#243a80'][i%3],.12))
        nx=4;s_=w/(nx+.6)
        for u in range(nx):
            for v in range(int(Z/(s_*1.5))):
                if random.random()<.3:box(X+(u-(nx-1)/2)*s_,Y_+.42,Z-.8*s_-v*s_*1.5,s_*.5,.1,s_*.75,random.choice(win))
    # water tower
    d=15;X,_,Z=P(330,382,d);wd=mat('#8a6f9c');wd2=mat('#765d8c');mt=mat('#33437e')
    for i in range(22):
        a=i/22*6.283;o=box(X+math.cos(a)*.72,d+math.sin(a)*.72,Z+.65,.2,.1,1.3,wd if i%2 else wd2);o.rotation_euler=(0,0,a+math.pi/2)
    for z in(.15,.65,1.15):cyl(X,d,Z+z,.79,.06,mt)
    cyl(X,d,Z+1.6,.92,.62,mat('#5f7fc0'),.02);cyl(X,d,Z-.04,.86,.1,mt)
    for sx in(-.6,.6):
        for sy in(-.5,.5):box(X+sx,d+sy,Z/2,.09,.09,Z,mt)
    for q in(-.62,.62):o=box(X,d-.5,Z*.62,.05,.05,1.75,mt);o.rotation_euler=(0,q,0)
    ball(X,d,Z+1.97,.06,mat('#ff4a38',9))
    string(P(-60,372,8.5),P(840,372,8.5),.27,13,.026,bulb)
    leaf=[mat('#2f7a6a'),mat('#256a68'),mat('#3a8a6c')];tree(-1.9,9.2,.8,.5,14);tree(1.9,9.2,.8,.5,14);tree(.05,9.4,.45,.28,9)
    area((5,4,7),(-1,14,3),3,900,'#ff9ec0');area((-5,3,8),(0,12,2),4,650,'#8fb0ff');lamp(0,8.6,2,45,'#ffb868',.3)
if which=='shop':
    camera(.07,3.2);world('#8fb6d8',.32);box(0,9,3,30,.2,14,mat('#17808c'))
    for i in range(-9,10):
        m=mat('#e02a1a') if i%2 else mat('#fff2de');box(i*.42,7.5,3.5,.42,.05,.5,m);bpy.ops.mesh.primitive_cylinder_add(radius=.21,depth=.05,location=(i*.42,7.535,3.22),rotation=(math.pi/2,0,0));put(m)
    string((-1.5,6.5,3.0),(1.5,6.5,3.0),.3,9,.026,bulb)
    lamp(-1.5,8,2.9,34,'#ffc27a',.3);lamp(1.5,8,2.9,34,'#ffc27a',.3);area((-3,1,6),(0,8,1.5),4,330,'#ffffff')
if which=='room':
    camera(.07,3.2);world('#8f9cf0',.4);box(0,9,3,30,.2,14,mat('#4a5fc4'))
    string((-1.45,6.6,3.25),(1.45,6.6,3.25),.42,9,.03,bulb)
    lamp(-1.1,8,3.7,50,'#ffbe7e',.3);lamp(1.3,8,3.7,50,'#ffbe7e',.3);area((3,1,6),(0,8,1.5),4,300,'#c8ccff')
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.filepath=out;bpy.ops.render.render(write_still=True)
