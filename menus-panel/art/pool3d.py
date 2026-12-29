# the season page as one tall scene: deep end, water, pool deck, slide tower. python pool3d.py OUT pxPerUnit samples part parts
from kit import *
import numpy as np
OUT,PX,SMP,PART,PARTS=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
TH=math.radians(32);C,SN=math.cos(TH),math.sin(TH);WU=12.3;HU=80;R=random.Random(7)
S0=26.  # screen height (units above the bottom) of the pool's front edge at z=0,y=0
def scr(y,z):return S0+z*C+y*SN
s=reset();s.cycles.samples=SMP;s.cycles.max_bounces=4
for o in list(s.collection.objects):bpy.data.objects.remove(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o
c.ortho_scale=max(WU,HU/PARTS);mid=(PART+.5)*HU/PARTS-S0;d=200
fw=Vector((0,C,-SN));up=Vector((0,SN,C));o.location=up*mid-fw*d;o.rotation_euler=(math.pi/2-TH,0,0);c.clip_end=600
s.render.resolution_x=int(WU*PX);s.render.resolution_y=int(HU/PARTS*PX)
def sun(e,r,col,ang=.12):
    l=bpy.data.lights.new('l','SUN');l.energy=e;l.angle=ang;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.rotation_euler=r
sun(3.1,(math.radians(48),math.radians(14),math.radians(28)),(1,.93,.82));sun(.7,(math.radians(70),0,math.radians(-40)),(.8,.88,1))
def P_(m):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def tiles(a,b,grout,sc,rough=.25,fade=None):
    m=mat(a,rough);n=m.node_tree;t=n.nodes.new('ShaderNodeTexBrick');t.offset=0;t.inputs['Color1'].default_value=hexc(a);t.inputs['Color2'].default_value=hexc(b);t.inputs['Mortar'].default_value=hexc(grout);t.inputs['Scale'].default_value=1;t.inputs['Brick Width'].default_value=sc;t.inputs['Row Height'].default_value=sc;t.inputs['Mortar Size'].default_value=sc*.035
    g=n.nodes.new('ShaderNodeNewGeometry');sx=n.nodes.new('ShaderNodeSeparateXYZ');cb=n.nodes.new('ShaderNodeCombineXYZ');n.links.new(g.outputs['Position'],sx.inputs[0]);n.links.new(sx.outputs['X'],cb.inputs[0]);n.links.new(sx.outputs['Z' if fade else 'Y'],cb.inputs[1]);n.links.new(cb.outputs[0],t.inputs['Vector']);last=t.outputs[0]
    if fade:
        mr=n.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-30;mr.inputs['From Max'].default_value=0;n.links.new(sx.outputs['Z'],mr.inputs[0]);mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
        rp=n.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=hexc(fade);rp.color_ramp.elements[1].color=(1,1,1,1);n.links.new(mr.outputs[0],rp.inputs[0]);n.links.new(last,mx.inputs[6]);n.links.new(rp.outputs[0],mx.inputs[7]);last=mx.outputs[2]
        n.links.new(last,P_(m).inputs['Emission Color']);P_(m).inputs['Emission Strength'].default_value=.45
    n.links.new(last,P_(m).inputs['Base Color']);return m
white=mat('#fffaf0',.45);red=mat('#e02a1a',.28,coat=.5);blue=mat('#1f6dff',.35);yel=mat('#ffc814',.35);pink=mat('#ff6f9f',.35,coat=.3);teal=mat('#17a398',.4);ink=mat('#141c33',.5);steel=mat('#d5deea',.22,.85);green=[mat('#2f9e4f',.7),mat('#43b85f',.7),mat('#23803f',.7)]
wall=tiles('#3cc4ea','#2fb7e2','#a7ecff',1.1,fade='#2a62b8');floor=tiles('#2a86cf','#247cc4','#4fa9e4',1.1)
D=22;DEEP=-29
# deep end, cut open at the front
cube(wall,(0,9,DEEP/2),(40,.4,-DEEP),0);cube(floor,(0,4.5,DEEP),(40,9,.4),0)
for x in(-5.95,5.95):cube(white,(x+(.35 if x>0 else -.35),0,-14.3),(.7,1,30),.1)
# water top with ripples and white glints
w=mat('#19a9df',.08);n=w.node_tree;P=P_(w);g=n.nodes.new('ShaderNodeNewGeometry');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.55,1);v=n.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.55
nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.5;ad=n.nodes.new('ShaderNodeVectorMath');sc=n.nodes.new('ShaderNodeVectorMath');sc.operation='SCALE';sc.inputs[3].default_value=1.6
n.links.new(g.outputs['Position'],mp.inputs[0]);n.links.new(mp.outputs[0],nz.inputs['Vector']);n.links.new(nz.outputs['Color'],sc.inputs[0]);n.links.new(mp.outputs[0],ad.inputs[0]);n.links.new(sc.outputs[0],ad.inputs[1]);n.links.new(ad.outputs[0],v.inputs['Vector'])
rp=n.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.02;e[0].color=hexc('#b8f1ff');e[1].position=.075;e[1].color=hexc('#1fb2e6');n.links.new(v.outputs[0],rp.inputs[0]);n.links.new(rp.outputs[0],P.inputs['Base Color'])
cube(w,(0,D/2,-.25),(40,D,.5),0)
for x in np.arange(-6.6,6.7,.55):ball(mat('#dff8ff',.2) if int(round((x+6.6)/.55))%2 else w,(x,.02,-.12),.33,(1,.35,.6))
# coping and deck
cop=mat('#fffaf0',.5);cube(cop,(0,D+.55,.12),(40,1.1,.6),.12);deck=tiles('#f3dcc0','#efd4b4','#fff1dd',2.2,.7);cube(deck,(0,D+16.6,-.1),(40,31,.6),0)
# lane rope: the way up through the deep end
def X(sv):return 1.15*math.sin(sv*.27)
rope=[]
zz=DEEP+.6
while zz<-.3:
    x=X(scr(3,zz));cyl(red if int((zz-DEEP)/1.02)%2 else white,(x,3,zz),.43,.44,.1,v=40);zz+=.51
# slide: from the tower top down over the deck into the water. (x, y, z) along the way
TY=44;TZ=scr(0,0);top=scr(TY,0)
def path(t):  # t 0 at the top, 1 in the water
    sv=72.6+(33.5-72.6)*t;k=min(1,max(0,(t-.42)/.58));k=k*k*(3-2*k);y=TY-3+(12-(TY-3))*k;z=(sv-S0-y*SN)/C;return Vector((X(sv),y,z))
print('slide',path(0),path(.42),path(.6),path(1))
N=260;pts=[path(i/N) for i in range(N+1)]
def tube(prof,m,close=False,off=0):
    v=[];f=[];K=len(prof)
    for i,p in enumerate(pts):
        t=(pts[min(N,i+1)]-pts[max(0,i-1)]);h=Vector((t.x,t.y,0));sx=Vector((1,0,0));u=Vector((0,-C*.0+ -SN*.0,1))
        # face the camera: the trough opens up and toward us
        n_=Vector((0,-.62,.78));sd=(t.normalized().cross(n_)).normalized();n_=sd.cross(t.normalized()).normalized()
        for a,b in prof:v.append(tuple(p+sd*a+n_*b))
    for i in range(N):
        for j in range(K-1):f.append((i*K+j,i*K+j+1,(i+1)*K+j+1,(i+1)*K+j))
    o=mesh(v,f,m,0,True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.16;q.offset=0;return o
W_=1.35;pr=[(W_*math.sin(a),-W_*.75*math.cos(a)+.75) for a in np.linspace(-1.5,1.5,17)];tube(pr,red)
for sgn in(-1,1):
    e_=[(sgn*W_+.13*math.cos(a),.75+.13*math.sin(a)) for a in np.linspace(0,math.tau,9)];tube(e_,white)
tube([(a,.2+abs(a)*.12) for a in np.linspace(-.85,.85,9)],w)
for i in range(18,N-30,30):
    p=pts[i]
    if p.z>1.6:
        for a in(-.75,.75):cyl(white,(p.x+a,p.y+.9,p.z/2-.2),.13,p.z,.02,v=20)
for i in range(14):ball(white,(X(33.5)+R.uniform(-1.7,1.7),11.4+R.uniform(-1,1),R.uniform(0,.5)),R.uniform(.25,.55))
# tower
pz=path(0).z;cube(white,(X(71.5),TY+.6,pz-.35),(6.4,4.4,.5),.12);cube(blue,(X(71.5),TY-1.65,pz-.35),(6.5,.12,.62),.03)
for a in(-2.9,2.9):
    for b in(-1.3,2.4):
        cyl(steel,(X(71.5)+a,TY+b,pz/2),.17,pz,.02,v=24);cyl(steel,(X(71.5)+a,TY+b,pz+2.2),.13,4.6,.02,v=24)
for k in range(5):
    z=1.5+k*(pz-3)/4.5;L=5.8;h_=(pz-3)/4.5
    for sg in(1,-1):
        q=cyl(steel,(X(71.5),TY+2.4,z+h_/2),.08,math.hypot(L,h_),0,(0,sg*math.atan2(L,h_),0),v=12)
for a in(-1,1):
    for zz in(1,1.9):
        cyl(steel,(X(71.5)+a*2.2,TY-1.5,pz+zz-.2),.07,1.5,0,(0,math.pi/2,0),v=12)
bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=4.7,depth=2.6,location=(X(71.5),TY+.5,pz+5.7));o=bpy.context.object
for m in(red,white):o.data.materials.append(m)
for p in o.data.polygons:p.material_index=(p.index//1)%2
ball(yel,(X(71.5),TY+.5,pz+7.1),.38)
# fence and palms at the back of the deck
for i in range(16):cube(white,(-7.6+i*1.02,D+31,1.3),(.8,.2,3),.1)
cube(white,(0,D+31.1,1.9),(14,.18,.3),.04)
def palm(x,y,h,r=2.6,z0=0):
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
palm(-4.6,D+27,11,3);palm(4.9,D+28,14,3.2);palm(-5.3,D+30,17,3)
def umb(x,y,a,b,h=5.4,r=2.5):
    cyl(white,(x,y,h/2),.1,h,0,v=16);bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=r,depth=1.25,location=(x,y,h));o=bpy.context.object;o.data.materials.append(a);o.data.materials.append(b)
    for p in o.data.polygons:p.material_index=p.index%2
def bed(x,y,r,tw):
    g=[cube(white,(0,0,.75),(1.7,3.4,.22),.08),cube(white,(0,1.95,1.35),(1.7,.22,1.7),.08,(-.6,0,0)),cube(tw,(0,-.1,.9),(1.3,3.2,.1),.04),cube(tw,(0,1.85,1.42),(1.3,.12,1.5),.04,(-.6,0,0))]+[cyl(white,(a,b,.35),.09,.7,0,v=12) for a in(-.7,.7) for b in(-1.4,1.4)];grp(g,(x,y,.2),(0,0,r))
bed(-4.2,D+4.5,.25,pink);bed(4.3,D+12.5,-.25,blue);umb(4.7,D+5.6,pink,white);umb(-4.8,D+14,yel,white,6)
# cooler, ball, die table prop and floats
grp([cube(teal,(0,0,.8),(2.1,1.4,1.5),.15),cube(white,(0,0,1.7),(2.2,1.5,.45),.15)],(4.2,D+2.2,.2),(0,0,-.2))
def bball(l,r):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=20,radius=r,location=l,rotation=(.6,.3,.4));o=bpy.context.object
    for m in(red,white,blue,white,yel,white):o.data.materials.append(m)
    for p in o.data.polygons:p.material_index=int((math.atan2(p.center.y,p.center.x)+math.pi)/math.tau*6)%6;p.use_smooth=True
bball((-3.3,D+9.4,1.1),1);bball((3.6,5,.6),.95)
def ring(l,R_,r_,cs,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r_,location=l,rotation=rot,major_segments=72,minor_segments=20);o=bpy.context.object
    for m in cs:o.data.materials.append(m)
    for p in o.data.polygons:p.material_index=int((math.atan2(p.center.y,p.center.x)+math.pi)/math.tau*8)%len(cs);p.use_smooth=True
ring((-3.9,16,.25),1.5,.5,(red,white));ring((4.1,17,.25),1.35,.45,(yel,white))
# flamingo float
def flam(l,r,k):
    g=[tor(pink,(0,0,.35),1.5,.62)];pp=[Vector((0,-1.7,.6)),Vector((0,-2.1,1.7)),Vector((0,-1.9,2.8)),Vector((0,-2.0,3.6)),Vector((0,-2.6,3.75))]
    import mathutils
    for i in range(33):
        t=i/32*4;j=min(3,int(t));q=pp[j].lerp(pp[j+1],t-j);g.append(ball(pink,tuple(q),.42-.0*i))
    g+=[ball(pink,(0,-2.5,3.8),.6),cyl(white,(0,-3.1,3.6),.28,.6,.05,(1.9,0,0),r2=.2),cyl(ink,(0,-3.45,3.35),.2,.5,.04,(2.4,0,0),r2=.05)]+[ball(ink,(a*.5,-2.75,4.0),.12) for a in(-1,1)]+[ball(pink,(a*1.3,.3,.9),.8,(.45,1.2,.7)) for a in(-1,1)]
    grp(g,l,r,k)
flam((-3.7,7,.1),(0,0,.9),.95)
# deep end: a giant sunk die, dive rings, a drain, bubbles
die(white,ink,(-3.6,4.4,DEEP+1.9),(.25,.2,.5),3.1);ring((3.7,4.5,DEEP+.5),.85,.17,(yel,),(.2,0,0));ring((2.6,3.6,DEEP+.45),.85,.17,(pink,),(.1,.1,0));ring((4.6,3.2,DEEP+1.1),.85,.17,(red,),(1.2,.2,.3))
bub=mat('#c9f4ff',.1);
for i in range(46):
    z=R.uniform(DEEP+4,-1);x=R.choice((-1,1))*R.uniform(1.4,5.4);ball(bub,(x,R.uniform(2,7),z),R.choice((.09,.13,.2,.28)))
for i in range(9):
    cube(mat('#eef8ff',.3),(5.35,1.2,-1.5-i*1.4),(1.0,.35,.18),.05)
for a in(4.8,5.75):cyl(steel,(a,1.2,-6),.09,14,0,v=16)
# goggles half way down
grp([tor(blue,(-.55,0,0),.5,.13,(math.pi/2,0,0)),tor(blue,(.55,0,0),.5,.13,(math.pi/2,0,0)),cyl(mat('#7fe3ff',.1),(-.55,0,0),.45,.06,0,(math.pi/2,0,0)),cyl(mat('#7fe3ff',.1),(.55,0,0),.45,.06,0,(math.pi/2,0,0))],(-4.2,3,-15.5),(0,.35,.2),1.1)
s.render.filepath=OUT;bpy.ops.render.render(write_still=True)
