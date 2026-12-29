# the season: one long water slide between floating pools. The giant cup at the top pours into it. python season3d.py OUT px samples part parts
from kit import *
import numpy as np,json
OUT,PX,SMP,PART,PARTS=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
TH=math.radians(33);C,SN=math.cos(TH),math.sin(TH);WU=12.3;HU=116;R=random.Random(7)
VS=[5.6,36.6,70.1,105.0];ROT=[-21,21,-21,21]  # where each place's middle is, up the page, and how it is turned
s=reset();s.cycles.samples=SMP;s.cycles.max_bounces=4
for o in list(s.collection.objects):bpy.data.objects.remove(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';cam=bpy.data.objects.new('c',c);s.collection.objects.link(cam);s.camera=cam
c.ortho_scale=max(WU,HU/PARTS);mid=(PART+.5)*HU/PARTS;fw=Vector((0,C,-SN));up=Vector((0,SN,C));cam.location=up*mid-fw*300;cam.rotation_euler=(math.pi/2-TH,0,0);c.clip_end=900
s.render.resolution_x=int(WU*PX);s.render.resolution_y=int(round(HU/PARTS*PX))
LO,HI=PART*HU/PARTS-2,(PART+1)*HU/PARTS+2
def sun(e,r,col,ang=.12):
    l=bpy.data.lights.new('l','SUN');l.energy=e;l.angle=ang;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.rotation_euler=r
sun(3.0,(math.radians(44),math.radians(16),math.radians(34)),(1,.94,.84));sun(.7,(math.radians(70),0,math.radians(-40)),(.8,.88,1))
def P_(m):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def tiles(a,b,grout,sc,rough=.25,fade=None):
    m=mat(a,rough);n=m.node_tree;t=n.nodes.new('ShaderNodeTexBrick');t.offset=0;t.inputs['Color1'].default_value=hexc(a);t.inputs['Color2'].default_value=hexc(b);t.inputs['Mortar'].default_value=hexc(grout);t.inputs['Scale'].default_value=1;t.inputs['Brick Width'].default_value=sc;t.inputs['Row Height'].default_value=sc;t.inputs['Mortar Size'].default_value=sc*.035
    g=n.nodes.new('ShaderNodeNewGeometry');sx=n.nodes.new('ShaderNodeSeparateXYZ');cb=n.nodes.new('ShaderNodeCombineXYZ');n.links.new(g.outputs['Position'],sx.inputs[0]);n.links.new(sx.outputs['X'],cb.inputs[0]);n.links.new(sx.outputs['Z' if fade else 'Y'],cb.inputs[1]);n.links.new(cb.outputs[0],t.inputs['Vector']);last=t.outputs[0]
    if fade:
        mr=n.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-30;mr.inputs['From Max'].default_value=0;n.links.new(sx.outputs['Z'],mr.inputs[0]);mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
        rp=n.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=hexc(fade);rp.color_ramp.elements[1].color=(1,1,1,1);n.links.new(mr.outputs[0],rp.inputs[0]);n.links.new(last,mx.inputs[6]);n.links.new(rp.outputs[0],mx.inputs[7]);last=mx.outputs[2]
        n.links.new(last,P_(m).inputs['Emission Color']);P_(m).inputs['Emission Strength'].default_value=.45
    n.links.new(last,P_(m).inputs['Base Color']);return m
white=mat('#fffaf0',.45);red=mat('#e02a1a',.28,coat=.5);blue=mat('#1f6dff',.35);yel=mat('#ffc814',.35);pink=mat('#ff6f9f',.35,coat=.3);teal=mat('#17a398',.4);ink=mat('#141c33',.5);steel=mat('#d5deea',.22,.85);green=[mat('#2f9e4f',.7),mat('#43b85f',.7),mat('#23803f',.7)];foam=mat('#ffffff',.5,emit=.15);glow=mat('#ffe2a0',.4,emit=2.4);grassm=mat('#4fae3f',.9);sandm=mat('#f6d49a',.95)
w=mat('#19a9df',.08);n=w.node_tree;P=P_(w);g=n.nodes.new('ShaderNodeNewGeometry');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.55,1);v=n.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.55
nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.5;ad=n.nodes.new('ShaderNodeVectorMath');sc=n.nodes.new('ShaderNodeVectorMath');sc.operation='SCALE';sc.inputs[3].default_value=1.6
n.links.new(g.outputs['Position'],mp.inputs[0]);n.links.new(mp.outputs[0],nz.inputs['Vector']);n.links.new(nz.outputs['Color'],sc.inputs[0]);n.links.new(mp.outputs[0],ad.inputs[0]);n.links.new(sc.outputs[0],ad.inputs[1]);n.links.new(ad.outputs[0],v.inputs['Vector'])
rp=n.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.02;e[0].color=hexc('#b8f1ff');e[1].position=.075;e[1].color=hexc('#1fb2e6');n.links.new(v.outputs[0],rp.inputs[0]);n.links.new(rp.outputs[0],P.inputs['Base Color'])
def palm(x,y,h,r=2.6,z0=0):
    n0=set(bpy.context.scene.collection.objects)
    p=[Vector((x+.5*math.sin(t*1.3),y,z0+h*t)) for t in np.linspace(0,1,12)]
    for i in range(11):cyl(mat('#d8a86a',.7) if i%2 else mat('#c99557',.7),tuple((p[i]+p[i+1])/2),.34-.012*i,h/11+.1,.04,r2=.3-.012*i,v=20)
    e=p[-1]
    for k in range(9):
        a=k/9*math.tau+.2;v=[];f=[]
        for j in range(9):
            t=j/8;q=e+Vector((math.cos(a)*r*t,math.sin(a)*r*t,.9*math.sin(t*2.6)-1.5*t*t));wd=.52*math.sin(min(1,t*1.15+.12)*math.pi*.93)+.03;s_=Vector((-math.sin(a),math.cos(a),0))*wd;v+=[tuple(q-s_-Vector((0,0,.16))),tuple(q),tuple(q+s_-Vector((0,0,.16)))]
        for j in range(8):f+=[(j*3,j*3+1,j*3+4,j*3+3),(j*3+1,j*3+2,j*3+5,j*3+4)]
        o=mesh(v,f,green[k%3],0,True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.05
    for k in range(3):ball(mat('#9a6b3c',.6),(e.x+.25*math.cos(k*2.1),e.y-.2,e.z-.2+.1*k),.24)
    return [o for o in bpy.context.scene.collection.objects if o not in n0]
def umb(x,y,a,b,h=5.4,r=2.5,z=0):
    cyl(white,(x,y,h/2),.1,h,0,v=16);bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=r,depth=1.25,location=(x,y,h));o=bpy.context.object;o.data.materials.append(a);o.data.materials.append(b)
    for p in o.data.polygons:p.material_index=p.index%2
def bed(x,y,r,tw):
    g=[cube(white,(0,0,.75),(1.7,3.4,.22),.08),cube(white,(0,1.95,1.35),(1.7,.22,1.7),.08,(-.6,0,0)),cube(tw,(0,-.1,.9),(1.3,3.2,.1),.04),cube(tw,(0,1.85,1.42),(1.3,.12,1.5),.04,(-.6,0,0))]+[cyl(white,(a,b,.35),.09,.7,0,v=12) for a in(-.7,.7) for b in(-1.4,1.4)];grp(g,(x,y,.2),(0,0,r))
def bball(l,r):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=20,radius=r,location=l,rotation=(.6,.3,.4));o=bpy.context.object
    for m in(red,white,blue,white,yel,white):o.data.materials.append(m)
    for p in o.data.polygons:p.material_index=int((math.atan2(p.center.y,p.center.x)+math.pi)/math.tau*6)%6;p.use_smooth=True
def ring(l,R_,r_,cs,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r_,location=l,rotation=rot,major_segments=72,minor_segments=20);o=bpy.context.object
    for m in cs:o.data.materials.append(m)
    for p in o.data.polygons:p.material_index=int((math.atan2(p.center.y,p.center.x)+math.pi)/math.tau*8)%len(cs);p.use_smooth=True
def flam(l,r,k):
    g=[tor(pink,(0,0,.35),1.5,.62)];pp=[Vector((0,-1.7,.6)),Vector((0,-2.1,1.7)),Vector((0,-1.9,2.8)),Vector((0,-2.0,3.6)),Vector((0,-2.6,3.75))]
    import mathutils
    for i in range(33):
        t=i/32*4;j=min(3,int(t));q=pp[j].lerp(pp[j+1],t-j);g.append(ball(pink,tuple(q),.42-.0*i))
    g+=[ball(pink,(0,-2.5,3.8),.6),cyl(white,(0,-3.1,3.6),.28,.6,.05,(1.9,0,0),r2=.2),cyl(ink,(0,-3.45,3.35),.2,.5,.04,(2.4,0,0),r2=.05)]+[ball(ink,(a*.5,-2.75,4.0),.12) for a in(-1,1)]+[ball(pink,(a*1.3,.3,.9),.8,(.45,1.2,.7)) for a in(-1,1)]
    grp(g,l,r,k)

def new(f,*a,**k):
    n0=set(s.collection.objects);f(*a,**k);return [o for o in s.collection.objects if o not in n0]
def blades(n,x0,x1,y0,y1,keep=lambda x,y:True):
    v=[];f=[]
    for i in range(n):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        if not keep(x,y):continue
        a=R.uniform(0,math.pi);h=R.uniform(.16,.34);d=.05;k=len(v);lx,ly=R.uniform(-.1,.1),R.uniform(-.1,.1)
        v+=[(x-d*math.cos(a),y-d*math.sin(a),0),(x+d*math.cos(a),y+d*math.sin(a),0),(x+lx,y+ly,h)];f.append((k,k+1,k+2))
    m=bpy.data.meshes.new('g');m.from_pydata(v,[],f);o=bpy.data.objects.new('g',m);s.collection.objects.link(o);m.materials.append(green[1])
W,D=7.8,6.0
def slab(top,side,px=2.3,y0=-3.,y1=1.3,th=1.5,notch=.9,rim=white,band=blue):
    """a block with a pool cut in it. The pool runs to the front edge, where the slide starts"""
    zt=0;hw=W/2;hd=D/2
    for a,b,e,g in((-hw,-px,-hd,hd),(px,hw,-hd,hd),(-px,px,y1,hd)):cube(top,((a+b)/2,(e+g)/2,-.3),(b-a,g-e,.6),.0)
    cube(side,(0,0,-.6-th/2+.02),(W,D,th),.12)
    if band:cube(band,(0,0,-.72),(W+.1,D+.1,.26),.05)
    cube(w,(0,(y0+y1)/2+.05,-.3),(2*px-.02,y1-y0-.1,.26),0)
    # rim round the pool and the front wall with a gap for the slide
    for a in(-1,1):cube(rim,(a*(px+.12),(y0+y1)/2,.02),(.46,y1-y0+.4,.24),.09)
    cube(rim,(0,y1+.12,.035),(2*px+.7,.46,.24),.09)
    if notch:
        for a in(-1,1):cube(rim,(a*(px+notch)/2,y0+.2,-.18),(px-notch+.3,.42,.65),.09)
    else:cube(rim,(0,y0+.2,-.18),(2*px,.42,.62),.09)
def arch(m):  # the frame a slide hangs from: two posts through the deck edge and a hoop
    for a in(-1.22,1.22):cyl(m,(a,-3.12,.15),.17,2.5,.03,v=28)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.22,minor_radius=.17,location=(0,-3.12,1.35),rotation=(math.pi/2,0,0),major_segments=64,minor_segments=16);o=bpy.context.object
    o.data.materials.append(m);bpy.ops.object.shade_smooth()
def string(x0,x1,y,z,n,sag=.45):
    p0=None
    for i in range(n*4+1):
        t=i/(n*4);p=Vector((x0+(x1-x0)*t,y,z-sag*4*t*(1-t)))
        if p0:
            q=cyl(ink,tuple((p+p0)/2),.028,(p-p0).length+.02,0,(0,math.atan2((p-p0).x,(p-p0).z),0),v=8)
        if i%4==2:ball(glow,tuple(p-Vector((0,0,.13))),.12)
        p0=p
def pool():
    dk=mat('#f6e3c8',.7)
    slab(dk,white,px=2.75,y0=-2.9,y1=1.75,th=1.7,notch=0)
    # lifeguard chair, loungers under an umbrella, palm, floats
    g=[]
    for a in(-.55,.55):
        for b in(-.5,.5):g.append(cyl(white,(a*1.15,b*1.15,1.1),.09,2.3,.02,(b*-.12,a*.12,0),v=16))
    for z in(.5,1.1,1.7):g.append(cube(white,(0,-.62,z),(1.2,.1,.12),.03))
    g+=[cube(white,(0,0,2.25),(1.5,1.3,.16),.05),cube(red,(0,.6,3.0),(1.4,.14,1.4),.06),cube(red,(0,0,2.4),(1.3,1.1,.12),.05)];grp(g,(-3.2,2.35,0),(0,0,-.1),.92)
    umb(2.6,2.35,pink,white,3.5,1.7);bed(1.2,2.4,1.45,yel);palm(3.35,2.5,4.6,1.7)
    flam((-1.5,.3,-.15),(0,0,.5),.52);ring((1.75,-1.7,-.08),.62,.22,(red,white));ring((1.9,.75,-.08),.55,.2,(yel,white));bball((-1.7,-2.0,.2),.42)
    for a in(-3.35,):
        for b in(-1.1,.1):cube(teal if b<0 else pink,(a,b*1.4,.05),(.75,1.5,.07),.03)
    for y in(-.9,-.4):pass
    for b in(-.28,.28):
        cyl(steel,(2.95,-.4+b,.35),.05,1.1,0,v=12);
    cube(teal,(3.35,-1.9,.42),(.85,.6,.7),.07);cube(white,(3.35,-1.9,.84),(.92,.66,.2),.06)
def shack():
    slab(grassm,mat('#b98a5a',.9),px=2.1,y0=-3.,y1=.7,band=grassm);blades(2600,-3.85,3.85,-2.95,2.95,lambda x,y:abs(x)>2.45 or y>1.05);arch(yel)
    # the snack shack: counter, striped awning, ice pop sign
    g=[cube(teal,(0,0,.62),(3.6,1.5,1.24),.05),cube(white,(0,-.1,1.3),(3.9,1.8,.16),.05),cube(mat('#0f5f62',.8),(0,.62,2.1),(3.6,.14,1.7),.03)]
    for a in(-1.72,1.72):g+=[cube(white,(a,-.65,2.0),(.16,.16,1.5),.03),cube(white,(a,.6,2.0),(.16,.16,1.7),.03)]
    for i in range(8):
        x=-1.84+i*.525;g+=[cube(red if i%2 else white,(x,-.25,2.98),(.525,2.5,.12),.03,(.3,0,0)),cube(red if i%2 else white,(x,-1.44,2.45),(.525,.1,.36),.04)]
    for i in range(3):g+=[cube((pink,yel,red)[i],(-1.1+i*.45,-.55,1.62),(.26,.14,.46),.07),]
    # ice pop on the roof
    g+=[cube(pink,(0,-.3,4.35),(.95,.34,1.5),.3),cube(yel,(0,-.32,3.95),(.96,.35,.35),.05),cube(mat('#e9c48c',.7),(0,-.3,3.35),(.24,.14,.8),.05)]
    for a in(-.9,.0,.9):g+=[cyl(steel,(a,-1.55,.45),.07,.9,0,v=12),cyl(red,(a,-1.55,.93),.3,.14,.04)]
    grp(g,(-1.0,2.2,0),(0,0,0),.86);palm(3.2,2.4,4.2,1.65);palm(2.5,2.75,3.0,1.3)
    ring((-1.2,-.6,-.08),.6,.21,(pink,white));bball((3.1,.2,.42),.42);cube(blue,(-3.15,-1.2,.3),(.9,1.7,.07),.03);cube(white,(-3.15,-1.2,.335),(.9,.3,.02),0)
def cabana():
    slab(sandm,mat('#e2b26c',.95),px=2.1,y0=-3.,y1=.7,band=None);arch(blue)
    g=[]
    for a in(-1.15,1.15):
        for b in(-.9,.9):g.append(cyl(white,(a,b,1.15),.08,2.3,0,v=16))
    for i in range(6):g.append(cube(pink if i%2 else white,(-1.02+i*.41,.92,1.1),(.41,.07,2.2),.02))
    v=[(-1.4,-1.15,2.2),(1.4,-1.15,2.2),(1.4,1.15,2.2),(-1.4,1.15,2.2),(0,0,3.3)]
    for i in range(4):
        a,b=Vector(v[i]),Vector(v[(i+1)%4])
        for k in range(4):
            q=[tuple(a.lerp(b,k/4)),tuple(a.lerp(b,(k+1)/4)),v[4]];o=mesh(q,[(0,1,2)],pink if k%2 else white,0);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.06;g.append(o)
            e=[a.lerp(b,k/4),a.lerp(b,(k+1)/4)];d=Vector((0,0,-.32));o=mesh([tuple(e[0]),tuple(e[1]),tuple(e[1]+d),tuple(e[0]+d)],[(0,1,2,3)],pink if k%2 else white,0);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.06;g.append(o)
    g.append(ball(yel,(0,0,3.35),.14));grp(g,(-2.2,1.85,0),(0,0,.0),1.05);bed(-2.2,1.6,0,teal)
    # surfboards stuck in the sand, sandcastle, palm
    for x,m,r in((.6,yel,.12),(1.35,red,-.08)):
        o=ball(m,(x,2.55,1.45),1,(.36,.09,1.6));o.rotation_euler=(-.12,r,0);o=ball(white,(x+.0,2.47,1.45),1,(.07,.09,1.5));o.rotation_euler=(-.12,r,0)
    palm(3.1,2.35,4.8,1.75)
    for x,y,h in((-3.2,-1.0,.62),(-2.75,-1.35,.46),(-3.4,-1.6,.42)):cyl(mat('#e8bd78',.95),(x,y,h/2),.27,h,.03,r2=.22);bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.3,depth=.36,location=(x,y,h+.16));bpy.context.object.data.materials.append(red)
    flam((1.15,-.6,-.15),(0,0,-.6),.4);bball((3.2,-1.4,.36),.36)
def top():
    pl=[mat('#f7e7cd',.7),mat('#efdab8',.7)]
    slab(pl[0],white,px=1.75,y0=-3.,y1=-.4,band=red);arch(red)
    for i in range(1,13):cube(pl[1],(-3.9+i*.6,1.3,.005),(.03,3.3,.01),0)
    # the giant cup, tipped forward on two chocks, pouring into the pool the slide starts from
    cr=mat('#e02a1a',.3,coat=.4);n=96;g=[]
    K_=1.22;H,r1,r2=4.3,1.12,1.72
    pr=[(0,0),(r1,0)]+[(r1+(r2-r1)*t,H*t) for t in(.02,.18,.19,.36,.37,.6,.61,1)]
    pr=[(0,0),(r1,.0),(r1+.02,.12),(1.24,.8),(1.29,.86),(1.36,1.55),(1.41,1.61),(1.5,2.5),(1.55,2.56),(r2,H),(r2+.1,H+.03),(r2+.12,H+.12),(r2+.04,H+.18),(r2-.06,H+.1),(r2-.1,H-.1)]
    g.append(lathe(pr,cr));g.append(lathe([(r2-.08,H+.06),(1.45,2.4),(1.2,.7),(1.05,.3),(0,.3)],white))
    TL=math.radians(66)
    e=grp(g,(0,3.05,1.95),(TL,0,0),K_);H*=K_;r1*=K_;r2*=K_
    lip=Vector((0,2.35-(H+.1)*math.sin(TL)-0,1.55+(H+.1)*math.cos(TL)));low=lip+Vector((0,-0*1,0))
    # lowest point of the mouth
    lp=Vector((0,3.05-H*math.sin(TL)-(-r2)*-math.cos(TL)*1.0,1.95+H*math.cos(TL)-r2*math.sin(TL)))
    v=[];f=[];M=14
    for i in range(M+1):
        t=i/M;k=11
        for j in range(k):
            a=(j/(k-1)-.5)*2;wd=1.05*(1-.18*t);inn=max(0,1-i/3);y=lp.y+1.2*(1-min(1,t*4))-.62*max(0,t-.2);zz=lp.z+.28+.1*(1-min(1,t*4))+.34*a*a*(1-min(1,t*2.2))-(max(0,t-.22)/.78)**1.7*(lp.z+.4);v.append((a*wd,y,zz))
    for i in range(M):
        for j in range(10):f.append((i*11+j,i*11+j+1,(i+1)*11+j+1,(i+1)*11+j))
    o=mesh(v,f,w,0,True);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.2
    for i in range(16):ball(foam,(R.uniform(-1.05,1.05),lp.y-.75+R.uniform(-.35,.35),R.uniform(-.15,.1)),R.uniform(.16,.34))
    for y,h in((3.15,1.0),(1.55,.62)):cube(white,(0,y,h/2),(3.3,.34,h),.08);cube(red,(0,y,.1),(3.7,.5,.22),.06)
    # string lights on poles at the back, loungers, a die, a palm
    for x in(-3.6,3.6):cyl(white,(x,2.7,2.3),.09,4.6,0,v=16)
    string(-3.6,3.6,2.7,4.5,8,.35)
    die(white,ink,(2.95,-.9,.72),(0,0,.5),1.4);umb(-2.95,1.3,yel,white,3.3,1.35);palm(3.1,2.0,4.0,1.5);ring((-2.9,-1.6,.22),.62,.22,(pink,white))
PL=[pool,shack,cabana,top];ZI=[v/C for v in VS]
for i,f in enumerate(PL):
    if VS[i]+6<LO or VS[i]-6>HI:continue
    n0=set(s.collection.objects);f();objs=[o for o in s.collection.objects if o not in n0]
    e=bpy.data.objects.new('isl',None);s.collection.objects.link(e)
    for o in objs:
        if not o.parent:o.parent=e
    e.location=(0,0,ZI[i]);e.rotation_euler=(0,0,math.radians(ROT[i]))
# the slides, one from each place down to the pool below
XS={}
def slide(i,col):
    r=math.radians(ROT[i]);out=Vector((math.sin(r),-math.cos(r),0));P0=out*2.75+Vector((0,0,ZI[i]-.1));P1=Vector((0,-.35 if i==1 else -.7,ZI[i-1]+.0))
    v=lambda p:p.z*C+p.y*SN
    # short lip straight out over the edge, then down with bends, then into the water
    pts=[P0,P0+out*.45+Vector((0,0,-.05)),P0+out*.95+Vector((0,0,-.45))];A=pts[-1];va,vb=v(A),v(P1);n=230
    for k in range(1,n+1):
        t=k/n;q=t*t*(3-2*t);vv=va+(vb-va)*t;win=min(1,t/.2,(1-t)/.2);win=win*win*(3-2*win)
        x=A.x*(1-min(1,q*1.0))**9+(-1 if ROT[i]<0 else 1)*1.02*win*math.sin(math.tau*2.5*t+.5);yy=A.y-.25*math.sin(math.pi*t)+(P1.y-A.y)*max(0,(t-.6)/.4)**2;pts.append(Vector((x,yy,(vv-yy*SN)/C)))
    a_=np.array([tuple(p) for p in pts]);ke=np.exp(-.5*(np.arange(-14,15)/5.)**2);ke/=ke.sum()
    pd=np.concatenate([2*a_[:1]-a_[14:0:-1],a_,2*a_[-1:]-a_[-2:-16:-1]]);pts=[Vector(q) for q in np.stack([np.convolve(pd[:,j],ke,'valid') for j in range(3)],1)]
    XS[i]=[(round(v(p),2),round(p.x,3)) for p in pts[::4]]
    if vb-1>HI or v(P0)+1<LO:return
    N=len(pts)-1;fr=[]
    for k,p in enumerate(pts):
        t=(pts[min(N,k+1)]-pts[max(0,k-1)]).normalized();u=min(1,k/26);n_=Vector((0,0,1)).lerp(Vector((0,-.66,.75)),u).normalized()
        sd=t.cross(n_).normalized();n_=sd.cross(t).normalized();fr.append((p,sd,n_))
    def tube(prof,m,a=0,b=None,th=.15):
        b=N if b is None else b;v_=[];f=[];K=len(prof)
        for p,sd,n_ in fr[a:b+1]:
            for g,h in prof:v_.append(tuple(p+sd*g+n_*h))
        for k in range(b-a):
            for j in range(K-1):f.append((k*K+j,k*K+j+1,(k+1)*K+j+1,(k+1)*K+j))
        o=mesh(v_,f,m,0,True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=th;q.offset=0
    Q=.94;arc=lambda q,e:[(q*math.sin(a),-q*.72*math.cos(a)+.72) for a in np.linspace(-e,e,19)]
    tube(arc(Q,1.5),col)
    for g in(-1,1):tube([(g*Q+.12*math.cos(a),.72+.12*math.sin(a)) for a in np.linspace(0,math.tau,11)],white)
    tube([(a,.17+abs(a)**2*.13) for a in np.linspace(-.66,.66,11)],w,th=.05)
    for k in range(20,N-20,26):tube(arc(Q+.1,1.52),white,k,k+3,.12)  # the joints between pieces
    for k in range(44):ball(foam,(P1.x+R.gauss(0,.62),P1.y+R.uniform(-.55,.35),P1.z+R.uniform(-.25,.25)),R.uniform(.16,.42))
for i,m in((1,yel),(2,blue),(3,red)):slide(i,m)
if PART==0:json.dump(XS,open('/tmp/m/r2/out/sx.json','w'))
if SMP:s.render.filepath=OUT;bpy.ops.render.render(write_still=True)
