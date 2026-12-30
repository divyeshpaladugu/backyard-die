# The Stickers page: what owned stickers are stuck on, with the cooler. python scene.py OPTION samples out.png [scale]
# OPTION: fridge (cooler on the floor in front), top (cooler on the fridge), van (van back doors, cooler on the ground)
# 64 px = 1 unit. The picture is the page between the top bar and the tabs: 390 x 640 points.
from kit import *
OPT,SMP,OUT=sys.argv[1],int(sys.argv[2]),sys.argv[3];SC=float(sys.argv[4]) if len(sys.argv)>4 else 3
ROWS=int(sys.argv[6]) if len(sys.argv)>6 else 0            # fridge rows: 3 today, one more for every two stickers a door gains
X_=115*(ROWS-3) if ROWS else 0;HP=(700+X_) if ROWS else 640 # 60 points spare at the bottom for taller phones
U=64.;W=390/U;H=HP/U;T=math.radians(9);C,S=math.cos(T),math.sin(T)
s=reset();s.cycles.samples=SMP;s.cycles.max_bounces=6
for o in list(s.collection.objects):bpy.data.objects.remove(o)
s.render.film_transparent=False;s.render.resolution_x=round(390*SC);s.render.resolution_y=round(HP*SC)
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);s.collection.objects.link(cam);s.camera=cam;c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=W
# a point at depth y and height z lands at px = 640-64*(z*C+y*S) from the top
cam.location=(0,-30*C+H/2*S,H/2*C+30*S);cam.rotation_euler=(math.pi/2-T,0,0);c.clip_end=200
def Z(px,y):return ((HP-px)/U-y*S)/C
UP=(HP-640)/U
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.60,.66,1,1);bg.inputs[1].default_value=.55
def sun(e,col,r,a=.12):l=bpy.data.lights.new('l','SUN');l.energy=e;l.angle=a;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.rotation_euler=[math.radians(v) for v in r]
def area(loc,e,sx,sy,col,aim):l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.energy=e;l.size=sx;l.size_y=sy;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(aim)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
sun(1.9,(1,.92,.78),(50,-16,-20),.09);area((-7,-6,8+UP),190,1.6,7,(1,.93,.82),(0,0,5+UP));area((7,-4,6+UP),110,1.2,6,(.7,.76,1),(0,0,4+UP))
def plastic(h,r=.34,coat=.35):
    m=mat(h,r,coat=coat);n=m.node_tree;P=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');P.inputs['Coat Roughness'].default_value=.12
    g=n.nodes.new('ShaderNodeNewGeometry');z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=60;b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.04;b.inputs['Distance'].default_value=.01
    n.links.new(g.outputs['Position'],z.inputs[0]);n.links.new(z.outputs[0],b.inputs['Height']);n.links.new(b.outputs[0],P.inputs['Normal']);return m
PL='#4a3176';PD='#352052'
ST=mat('#d5dae2',.22,1);K=mat('#15131f',.5);SH=mat('#b9c0d2',.38,1)
FC=sys.argv[5] if len(sys.argv)>5 else '#485064';FD='#23262f'
def steel_(h):
    m=plastic(h,.34,.45);P=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');P.inputs['Metallic'].default_value=.35;return m
MAG=['#ff4b3a','#ffc814','#3fa7ff','#46cf5c','#ff8a1f','#ff5fa8','#ffc814']
def magnets(word,cx,py,y,h=.40,gap=.045,k=0):
    """plastic alphabet magnets, a bit crooked. cx and py in points"""
    import os
    f=bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fred.ttf'));L=[]
    for i,ch in enumerate(word):
        c=bpy.data.curves.new('t','FONT');c.body=ch;c.font=f;c.size=h/.7;c.extrude=.045;c.bevel_depth=.03;c.bevel_resolution=4;c.align_x='CENTER'
        o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);c.materials.append(mat(MAG[(i+k)%7],.25,coat=.8));L.append(o)
    bpy.context.view_layer.update();W_=[o.dimensions.x for o in L];tot=sum(W_)+gap*(len(L)-1);x=(cx-195)/U-tot/2
    for i,o in enumerate(L):
        a=[-7,5,-3,8,-5,4,-6][i];o.rotation_euler=(math.pi/2,math.radians(-a),0);o.location=(x+W_[i]/2,y-.13,Z(py,y)-h/2+[.02,-.03,.03,0,-.02,.03,-.01][i]);x+=W_[i]+gap
def cooler(w,d,y,z0,fh):
    """front face at depth y-d/2, standing at z0, fh tall under the lid. The handle's arms are bolted to round hinges on the sides."""
    TE=plastic('#0b9a90');DK=plastic('#077069');WH=plastic('#f1ece2',.32);L=.62
    cube(DK,(0,y,z0+.09),(w-.2,d-.2,.2),.07);cube(TE,(0,y,z0+.12+fh/2-.02),(w,d,fh-.12),.24)
    cube(K,(0,y,z0+fh+.01),(w-.12,d-.12,.08),.02)
    cube(WH,(0,y,z0+fh+.05+L/2),(w+.16,d+.18,L),.15);cube(WH,(0,y+.1,z0+fh+.05+L+.03),(w-.6,d-.6,.16),.07)
    # the handle: hinges bolted to the sides, arms lying up against the lid, the bar resting on the lid's back edge
    yy=y-d/2+.62;hz=z0+fh-.24;top=z0+fh+L+.17;by=yy+.55
    for x in(-1,1):
        cyl(WH,(x*(w/2+.03),yy,hz),.24,.14,.03,(0,math.pi/2,0))
        X=x*(w/2+.17);le=math.hypot(by-yy,top-hz)
        cube(DK,(X,(yy+by)/2,(hz+top)/2),(.15,.27,le+.24),.06,(-math.atan2(by-yy,top-hz),0,0))
        cyl(ST,(x*(w/2+.26),yy,hz),.11,.07,.02,(0,math.pi/2,0))
    cube(DK,(0,by,top),(w+.49,.27,.19),.08)
def fridge(top,bot,y,w=5.98,seam=0,handles=(),drawer=None):
    """two doors, front faces at depth y"""
    B=plastic(FD,.4);D=steel_(FC);bot0=bot
    if drawer is not None:
        cube(D,(0,y+.14,(drawer-.03+bot)/2),(w-.04,.44,drawer-.03-bot),.16)   # the freezer drawer under the doors
        z=drawer-.31
        for x in(-1.9,1.9):cube(SH,(x,y-.12,z),(.14,.3,.12),.04)
        tube_([(-2.2,y-.3,z),(0,y-.36,z),(2.2,y-.3,z)],.07,SH);bot=drawer+.03
    h=top-bot;cz=(top+bot)/2
    cube(B,(0,y+1.3,(top+bot0)/2),(w,2.3,top-bot0),.12);dw=w/2-.045
    for x in(-1,1):
        cube(D,(x*(w/4+.011),y+.14,cz-.03),(dw,.44,h-.1),.17)
    for x in(-1,1):cube(B,(x*(w/2-.35),y+.3,top+.05),(.42,.5,.14),.05)     # hinge caps on top
    for a,b in handles:
        for x in(-1,1):
            X=x*.135
            for z in(a-.1,b+.1):cube(SH,(X,y-.1,z),(.11,.34,.16),.04)
            tube_([(X,y-.2,a),(X,y-.36,a-.35),(X,y-.40,(a+b)/2),(X,y-.36,b+.35),(X,y-.2,b)],.056,SH)
def tube_(P,R,m):
    c=bpy.data.curves.new('n','CURVE');c.dimensions='3D';c.bevel_depth=R;c.bevel_resolution=8;c.resolution_u=20;c.use_fill_caps=True;sp=c.splines.new('BEZIER');sp.bezier_points.add(len(P)-1)
    for q,v in zip(sp.bezier_points,P):q.co=v;q.handle_left_type=q.handle_right_type='AUTO'
    o=bpy.data.objects.new('n',c);bpy.context.scene.collection.objects.link(o);c.materials.append(m);return o
if OPT in('fridge','top'):
    WL=mat('#8fa3cf',.8);FL=mat('#6d7698',.75)
    if OPT!='top':cube(WL,(0,3.6,5),(14,.2,24),.01)
    else:
        # painted cinder block, with a warm garage light from the upper left
        WC=sys.argv[7] if len(sys.argv)>7 else '#c2bbab';BL=[plastic(WC,.75,0),plastic(WC,.8,0)];wy=2.9
        cube(mat('#857f72',.9),(0,wy+.2,5+UP),(14,.2,24+UP),.01);bh,bw=.92,1.9;top_=Z(-40,wy)
        for r in range(int(HP/58)+2):
            for i in range(-3,4):cube(BL[(i+r)%2],(i*bw+(r%2)*bw/2+.35,wy,top_-bh/2-r*bh),(bw-.055,.2,bh-.055),.035)
        area((-3.4,wy-2.2,Z(-70,wy-2.2)),70,1.2,1.2,(1,.70,.36),(-1.6,wy,Z(60,wy)))
if OPT=='fridge':
    cube(FL,(0,-2,-.1),(14,12,.2),.01);z0=0;y=1.0;f=y-.03
    fridge(Z(10,f),.25,y,handles=[(Z(52,f),Z(408,f))])
    for x in(-1,1):cube(K,(x*2.5,y+.4,.12),(.4,.5,.3),.05)
    cooler(5.2,2.1,-1.35,Z(632,-2.4),(632-505)/U)
elif OPT=='top':
    y=0;t=Z(212,y);cooler(5.2,1.9,y+1.05,t-.02,122/U)
    fridge(t,-1.9,y,handles=[(Z(264,y),Z(584+X_,y))],drawer=Z(607+X_,y))
    magnets('TOSS',95,236,y,.38);magnets('DEFENSE',295,236,y,.355,.04,k=2)
    x=(138-195)/U;a,b=Z(490+X_,y),Z(592+X_,y);BK=mat('#12151d',.4)
    cube(SH,(x,y-.09,(a+b)/2),(1.1,.1,a-b),.06);cube(BK,(x,y-.12,(a+b)/2-.14),(.92,.1,a-b-.46),.05);cube(mat('#7fd0ff',.3,emit=1.1),(x,y-.13,a-.17),(.92,.08,.17),.03)
    cube(SH,(x,y-.22,b+.13),(.92,.34,.07),.02);cyl(K,(x,y-.22,a-.42),.12,.2,.03)
    G=mat('#bfe6ff',.1,coat=1);cyl(G,(x,y-.3,b+.40),.15,.44,.02,r2=.19)      # a glass of water under it
else:
    G=mat('#8f97b4',.85);cube(G,(0,-2,-.1),(16,14,.2),.01)
    cube(mat('#a9bbe6',.9),(0,9,6),(30,.2,20),.01)
    y=1.0;B=plastic(PL,.3,.6);D=plastic(PL,.3,.6);top=Z(5,y);bot=1.0;w=6.0;cz=(top+bot)/2
    cube(B,(0,y+2.3,cz),(w,4.2,top-bot),.5)
    FR=mat('#aeb6c9',.3,1);RB=mat('#17151f',.6);RL=mat('#e2180f',.16,coat=.9);AM=mat('#ff9a1f',.18,coat=.9);WL=mat('#eef1f8',.2,coat=.9)
    cube(RB,(0,y+.16,cz-.06),(5.40,.2,top-bot-.42),.3)                      # the dark gap round the doors
    for x in(-1,1):
        cube(D,(x*1.335,y+.08,cz-.06),(2.60,.3,top-bot-.52),.24)
        zt,zb=Z(27,y),Z(67,y);xc=x*1.335
        cube(FR,(xc,y-.06,(zt+zb)/2),(2.26,.1,zt-zb+.12),.05)               # chrome round the glass
        gl=mat('#1b2747',.08,coat=1);cube(gl,(xc,y-.09,(zt+zb)/2),(2.12,.1,zt-zb),.05)
        cube(RL,(x*2.86,y+.05,Z(405,y)),(.25,.32,1.05),.07);cube(AM,(x*2.86,y+.05,Z(353,y)),(.25,.32,.5),.07);cube(WL,(x*2.86,y+.05,Z(449,y)),(.25,.32,.3),.07)
    cube(RL,(0,y+.02,Z(14,y)),(1.1,.2,.13),.05)                              # the high brake light
    cube(RB,(-.2,y-.1,Z(400,y)),(.2,.1,.9),.05);cube(FR,(-.2,y-.2,Z(400,y)),(.11,.12,.7),.045)
    cube(FR,(0,y-.3,1.02),(6.08,.6,.5),.14)
    for x in(-1,1):cyl(RB,(x*2.35,y+1.2,.5),.5,.7,.1,(0,math.pi/2,0))
    cooler(5.2,2.1,-1.35,Z(632,-2.4),(632-505)/U)
s.render.filepath=OUT;bpy.ops.render.render(write_still=True)
