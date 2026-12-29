# the House page in pieces: python rooms3d.py NAME pxPerUnit samples. One unit is 39 px on a phone, 1.78 feet. Every piece is 12.3 wide
from kit import *
import numpy as np
NAME,PX,SMP=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);TH=math.radians(30 if NAME=='room' else 12);C,SN=math.cos(TH),math.sin(TH);WU=12.3;R=random.Random(5)
HT={'yard':372,'living':215,'den':215,'bunks':262,'roof':190,'room':452,'porch':400,'windows':138,'eave':96}[NAME]/39
s=reset();s.cycles.samples=SMP;s.cycles.max_bounces=5
for o in list(s.collection.objects):bpy.data.objects.remove(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.ortho_scale=max(WU,HT);o.location=Vector((0,0,0))+Vector((0,SN,C))*(HT/2)-Vector((0,C,-SN))*100;o.rotation_euler=(math.pi/2-TH,0,0);c.clip_end=400
s.render.resolution_x=int(WU*PX);s.render.resolution_y=int(round(HT*PX))
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND')
night=NAME in('bunks','porch','windows','eave')
bg.inputs[0].default_value=(.34,.42,.8,1) if night else (.8,.86,1,1);bg.inputs[1].default_value=.5 if night else .55
def sun(e,r,col):
    l=bpy.data.lights.new('l','SUN');l.energy=e;l.angle=.2;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.rotation_euler=r
def lamp(p,e,col=(1,.72,.42),r=.3):
    l=bpy.data.lights.new('l','POINT');l.energy=e;l.color=col;l.shadow_soft_size=r;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=p
sun(.8 if night else 1.7 if NAME=='yard' else 2.6,(math.radians(52),math.radians(10),math.radians(24)),(.62,.7,1) if night else (1,.94,.84))
white=mat('#fffaf0',.5);cream=mat('#f3e6cf',.7);red=mat('#e02a1a',.5);blue=mat('#1f6dff',.5);navy=mat('#1e2f6b',.6);yel=mat('#ffc814',.5);pink=mat('#ff6f9f',.6);teal=mat('#17a398',.6);ink=mat('#141c33',.5);steel=mat('#c9d3e2',.3,.7);glow=mat('#ffd58a',.4,emit=2.2);dusk=mat('#5a78e0',.4,emit=.7);grn=[mat('#2f9e4f',.8),mat('#43b85f',.8),mat('#23803f',.8)];grass=mat('#58a83c',.9)
def B(m,x,y,z,w,d,h,b=.05):return cube(m,(x,y,z+h/2),(w,d,h),b)  # stands on z
def siding(m,x,y,z,w,h,st=.42,cut=()):
    n=int(h/st)
    for i in range(n):cube(m,(x,y,z+(i+.5)*st),(w,.2,st*.97),.05,(-.09,0,0))
def planks(a,b,y0,y1,z,w=14,st=.62):
    if w<12:w=10.0
    n=int(w/st)
    for i in range(n+1):B(a if i%2 else b,-w/2+i*st,(y0+y1)/2,z-.3,st*.97,y1-y0,.3,.03)
def window(x,y,z,w,h,glass,fr=white):
    B(glass,x,y-.02,z,w,.1,h,.0)
    for q in((x,z-.12,w+.36,.16),(x,z+h-.02,w+.36,.16)):B(fr,q[0],y-.12,q[1],q[2],.24,q[3],.03)
    for q in(x-w/2-.06,x+w/2+.06):B(fr,q,y-.12,z,.16,.22,h,.03)
    B(fr,x,y-.1,z,.07,.12,h,.0);B(fr,x,y-.1,z+h/2,w,.12,.07,.0)
def lights(x0,x1,y,z,n,sag=.3):
    last=None
    for i in range(n*4+1):
        t=i/(n*4);k=(t*n)%1;v=Vector((x0+(x1-x0)*t,y,z-sag*4*k*(1-k)))
        if last:
            d=v-last;q=cyl(ink,tuple((v+last)/2),.02,d.length,0,v=6);q.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        if i%2==1:ball(glow,(v.x,v.y,v.z-.12),.11)
        last=v
def couch(m,m2,x,y,w=5.2,z=0):
    B(m,x,y,z+.25,w,1.7,.62,.16);B(m,x,y+.75,z+.5,w,.5,1.5,.2)
    for a in(-1,1):B(m,x+a*(w/2+.12),y-.05,z+.2,.5,1.8,1.12,.2)
    for i in range(3):B(m2,x+(i-1)*(w/3-.03),y-.18,z+.78,w/3-.1,1.35,.26,.1)
    for a in(-1,1):cyl(ink,(x+a*w*.42,y-.6,z+.13),.09,.28,0,v=12)
def chair(m,m2,x,y,z=0,r=0):
    g=[B(m,0,0,.25,1.75,1.6,.6,.16),B(m,0,.7,.4,1.75,.45,1.7,.2),B(m2,0,-.15,.8,1.15,1.2,.24,.1)]+[B(m,a*.82,-.02,.2,.4,1.6,1.05,.16) for a in(-1,1)];grp(g,(x,y,z),(0,0,r))
def bag(m,x,y,r=.95):
    o=ball(m,(x,y,r*.55),r,(1.05,1,.72));o2=ball(m,(x,y+.35,r*.95),r*.72,(1,.75,.75))
def plant(x,y,z=0,h=1.5):
    cyl(white,(x,y,z+.3),.36,.6,.04,r2=.44,v=30)
    for k in range(9):
        a=k*2.4;v=[];f=[];l=h*(.7+.3*math.sin(k*1.7)**2)
        for j in range(6):
            t=j/5;q=Vector((x+math.cos(a)*.75*t*l*.6,y+math.sin(a)*.5*t*l*.6,z+.6+l*(t-.35*t*t)));sd=Vector((-math.sin(a),math.cos(a),0))*(.17*math.sin(min(1,t+.12)*math.pi)+.01);v+=[tuple(q-sd),tuple(q+sd)]
        for j in range(5):f.append((j*2,j*2+1,j*2+3,j*2+2))
        o=mesh(v,f,grn[k%3],0,True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03
def frame(x,y,z,w,h,m,kind):
    B(white,x,y,z,w,.08,h,.02);B(m,x,y-.05,z+.09,w-.18,.05,h-.18,0)
    if kind=='die':die(white,ink,(x,y-.12,z+h/2),(.25,.15,.5),h*.42)
    elif kind=='cup':cyl(red,(x,y-.14,z+h/2),.17*h,.5*h,.02,r2=.26*h,v=30);cyl(white,(x,y-.14,z+h*.76),.27*h,.05*h,.01,v=30)
def shell(H,wall,trim,a,b,ceil=True):
    B(wall,0,3.4,0,11.0,.2,H+1);planks(a,b,-.9,3.3,0,11)
    for q in(-1,1):B(white,q*5.35,1.2,-.3,.32,4.6,H+.6,.03)
    B(trim,0,3.25,0,10.8,.14,.3,.02);B(white,0,-.95,-.34,11,.16,.4,.03)
oak,oak2=mat('#ecd3a4',.6),mat('#e3c795',.6);gr1,gr2=mat('#8fa3d6',.6),mat('#8296cb',.6)
def lawn(n,y0,y1):
    for m in grn:
        v=[];f=[]
        for i in range(n//3):
            x,y=R.uniform(-6.6,6.6),R.uniform(y0,y1);q=.16+R.random()*.16;j=len(v);v+=[(x-.03,y,0),(x+.03,y,0),(x+R.uniform(-.08,.08),y,q)];f.append((j,j+1,j+2))
        d=bpy.data.meshes.new('g');d.from_pydata(v,[],f);o=bpy.data.objects.new('g',d);s.collection.objects.link(o);d.materials.append(m)
def table():
    top=mat('#f0dcb4',.45);z=1.42;B(top,0,.9,z-.1,4.6,2,.14,.04)
    for a in(-1.95,1.95):
        for b in(.25,1.55):B(white,a,b,0,.16,.16,z-.1,.02)
    for a in(-1.95,1.95):
        for b in(.2,1.6):
            cyl(red,(a,b,z+.24),.13,.4,.01,r2=.19,v=24);cyl(white,(a,b,z+.43),.2,.05,.01,v=24)
    die(white,ink,(.35,.6,z+.2),(.0,.0,.5),.26)
def column(x,y,z,h):cyl(white,(x,y,z+h/2),.24,h,.02,v=32);B(white,x,y,z,.68,.68,.24,.03);B(white,x,y,z+h-.24,.68,.68,.24,.03)
def rail(x0,x1,y,z):
    B(white,(x0+x1)/2,y,z+1.05,x1-x0,.14,.12,.02)
    for i in range(int((x1-x0)/.32)+1):B(white,x0+i*.32,y,z,.09,.09,1.08,0)
if NAME=='yard':
    B(grass,0,6,-.5,16,20,.5,.0)
    lawn(1800,-3.8,4.4)
    # path, steps, porch
    B(cream,0,1.0,-.44,2.4,9,.5,.02) if 0 else None
    table()
    PY=5.4;PZ=3.3
    B(white,0,PY+2.4,0,12.6,5,PZ-.3,.03);planks(gr1,gr2,PY-.2,PY+5,PZ,12.6)
    for i in range(6):B(gr1 if i%2 else gr2,0,PY-.45-i*.5,0,4.6,.56,PZ-.35-i*.52,.04)
    for a in(-1,1):
        for i in range(8):B(mat('#dfe6f5',.7),a*(2.75+i*.45),PY-.13,.15,.36,.08,PZ-.7,.02)
        for k in range(5):blobr=R.uniform(.5,.75);ball(R.choice(grn),(a*(2.9+k*.75),PY-.7,.45),blobr,(1,.8,.95))
    W=PY+4.6;siding(mat('#fdf6e6',.7),0,W,PZ,12.6,6.4)
    B(blue,0,W-.18,PZ,1.5,.2,3.3,.05);ball(yel,(.52,W-.36,PZ+1.55),.1);B(white,0,W-.12,PZ,1.85,.16,3.5,.03);B(blue,0,W-.25,PZ+.02,1.45,.2,3.2,.05);B(glow,0,W-.36,PZ+2.2,.9,.05,.6,0)
    for x in(-3.4,3.4):
        window(x,W-.15,PZ+1.05,1.7,1.9,glow)
        for a in(-1,1):B(blue,x+a*1.25,W-.2,PZ+.95,.5,.12,2.1,.03)
    for x in(-5.2,-2.35,2.35,5.2):column(x,PY+.15,PZ,4.55)
    B(white,0,PY+.15,PZ+4.5,12.6,.8,.5,.04);lights(-5.2,5.2,PY-.1,PZ+4.45,6,.28)
    for x in(-4.15,4.15):
        g=chair(white,yel,x,PY+2.2,PZ,0)
    plant(-1.45,W-.7,PZ);plant(1.5,W-.7,PZ);lamp((0,PY+1.6,PZ+3.9),40);
if NAME in('living','den'):
    if NAME=='living':
        shell(5.2,mat('#2f86c9',.8),white,oak,oak2);window(-3.9,3.25,1.9,1.5,2.1,dusk);frame(-1.6,3.25,2.7,1.2,1.4,yel,'die');frame(1.0,3.25,2.9,1.0,1.2,cream,'cup')
        couch(red,mat('#ee4a37',.7),-1.2,1.6,5.2);bag(yel,3.4,.9,1.0);B(white,4.2,2.7,0,1.6,.7,1,.05);B(ink,4.2,2.7,1.05,1.9,.12,1.2,.05);B(dusk,4.2,2.62,1.14,1.72,.05,1.0,0)
        cyl(mat('#fbd1dd',.9),(-.6,-.1,.0),2.7,.05,.02).scale=(1,.35,1);cyl(steel,(-4.5,2.6,1.5),.05,3,0,v=10);cyl(glow,(-4.5,2.6,3.05),.5,.6,.02,r2=.3,v=30);lamp((-4.4,2,3.1),40);lamp((0,0,4.6),110,(1,.86,.66))
    else:
        shell(5.2,mat('#f2674f',.8),white,oak,oak2);lights(-5,5,3.0,4.7,5,.35)
        for x,m in((-4.2,blue),(-2.9,pink)):B(m,x,2.6,0,1.1,1.1,3.3,.08);B(dusk,x,2.02,1.9,.86,.06,.8,.0);B(ink,x,1.95,1.35,.95,.35,.22,.04);ball(yel,(x-.2,1.85,1.62),.08);B(yel,x,2.02,2.85,.95,.08,.3,.0)
        frame(.3,3.25,2.7,1.5,1.3,yel,'die');bag(teal,-.4,.8,1);bag(blue,1.7,1.0,1);bag(yel,3.8,.8,1);plant(4.6,2.6);cyl(mat('#fff1d6',.9),(1.6,-.1,.0),2.9,.05,.02).scale=(1,.35,1);lamp((0,0,4.6),130,(1,.86,.66))
if NAME=='bunks':
    shell(6.4,mat('#3a4f9e',.8),mat('#5d73c4',.7),gr1,gr2);window(0,3.25,2.6,1.7,2.3,mat('#0f1c52',.4,emit=.4));ball(mat('#fff3c4',.5,emit=1.6),(.35,3.12,4.35),.24)
    for x in(-2.98,2.98):
        for i in range(3):
            z=.45+i*2.02;B(white,x,1.5,z,3.9,1.9,.2,.05);B([red,yel,teal][i] if x<0 else [blue,pink,mat('#8a5fd0',.6)][i],x,1.4,z+.2,3.6,1.7,.3,.12);B(white,x+(1.4),1.4,z+.42,.85,1.4,.3,.12)
        for a in(-1.98,1.98):
            for b in(.6,2.4):B(white,x+a,b,0,.18,.18,6.0,.03)
    B(white,0,2.3,0,1.3,1.2,1.1,.05);cyl(steel,(0,2.2,1.35),.04,.5,0,v=10);cyl(glow,(0,2.2,1.72),.3,.34,.02,r2=.17,v=30);lamp((0,1.5,2.0),26)
if NAME in('roof','eave'):
    if NAME=='roof':
        H=4.3;v=[(-6.0,0,.1),(6.0,0,.1),(0,0,H)];q=mesh([(-5.45,1.4,.0),(5.45,1.4,.0),(0,1.4,H-.25)],[(0,1,2)],mat('#fdf6e6',.7))
        for a in(-1,1):
            L=math.hypot(6,H);o=cube(red,(a*3.02,1.2,H/2+.12),(L+.2,3.4,.32),.06);o.rotation_euler=(0,a*math.atan2(H,6),0)
        B(white,0,.2,-.12,12.2,3.0,.42,.05);window(0,1.3,1.35,1.2,1.0,glow)if 0 else None
        B(mat('#d96a55',.7),3.6,2.6,1.4,1.0,1.0,3.2,.04);B(white,3.6,2.6,4.5,1.25,1.25,.22,.03)
    else:B(white,0,.2,0,12.3,3,.4,.05);B(red,0,1.4,.4,12.3,3,1.9,.1)
if NAME=='room':
    # one big cozy room seen from higher up, so the floor has room for sleepers
    BY=11;B(mat('#2f86c9',.8),0,BY,0,12.6,.2,9);planks(oak,oak2,-1.4,BY,0,13);B(white,0,BY-.15,0,12.6,.14,.35,.02)
    window(-3.7,BY-.15,2.3,2.0,2.5,dusk);window(3.7,BY-.15,2.3,2.0,2.5,dusk);frame(-1.2,BY-.15,2.9,1.4,1.6,yel,'die');frame(1.1,BY-.15,3.0,1.2,1.4,cream,'cup');lights(-6,6,BY-.4,5.6,6,.35)
    couch(red,mat('#ee4a37',.7),0,BY-1.7,5.4);cyl(mat('#fbd1dd',.9),(0,5.2,.03),4.6,.06,.02).scale=(1,.55,1)
    B(white,4.6,BY-1,0,1.1,.9,1.2,.05);cyl(steel,(4.6,BY-1,1.45),.05,.5,0,v=10);cyl(glow,(4.6,BY-1,1.9),.42,.5,.02,r2=.24,v=30);plant(-4.8,BY-1.1,0,1.9)
    bag(yel,-3.6,6.6,1.05);bag(teal,3.6,6.6,1.05)
    for x,y,m in((-3.0,3.6,blue),(3.0,3.6,pink),(-3.0,1.1,yel),(3.0,1.1,teal)):B(m,x,y,0,3.7,1.55,.24,.12);B(white,x+1.45,y,.2,.8,1.3,.26,.12)
    lamp((0,5,7),420,(1,.86,.66),1);lamp((4.4,BY-2,2.6),40)
if NAME=='windows':
    siding(mat('#7f93d6',.8),0,2,-.3,12.6,4.4)
    for i in range(4):window(-3.72+i*2.48,1.85,.62,1.75,2.25,mat('#16235e',.35,emit=.25))
if NAME=='porch':
    B(grass,0,3,-.5,16,14,.5,0)
    lawn(1500,-3.5,3.4)
    PY=3.6;PZ=2.6;B(white,0,PY+2.4,0,12.6,5,PZ-.3,.03);planks(gr1,gr2,PY-.2,PY+5,PZ,12.6)
    for i in range(5):B(cream,0,PY-.5-i*.6,0,5.4,.66,PZ-.35-i*.5,.04)
    for a in(-1,1):
        for k in range(5):ball(R.choice(grn),(a*(3.2+k*.75),PY-.6,.4),R.uniform(.5,.75),(1,.8,.95))
    W=PY+4.6;siding(mat('#8ea1e0',.8),0,W,PZ,12.6,7.4);B(white,0,W-.12,PZ,1.85,.16,3.6,.03);B(red,0,W-.25,PZ+.02,1.45,.2,3.3,.05);B(glow,0,W-.36,PZ+2.3,.9,.05,.6,0)
    for x in(-3.4,3.4):window(x,W-.15,PZ+1.1,1.9,2.0,glow)
    for x in(-5.2,-2.75,2.75,5.2):column(x,PY+.15,PZ,5.0)
    B(white,0,PY+.15,PZ+4.95,12.6,.8,.5,.04);lights(-5.2,5.2,PY-.1,PZ+4.9,6,.3)
    for x in(-4.0,4.0):chair(white,yel,x,PY+2,PZ)
    plant(-1.5,W-.7,PZ);plant(1.55,W-.7,PZ)
    for x in(-3.6,0,3.6):lamp((x,PY+1.4,PZ+4.3),150)
s.render.filepath=f'/tmp/m/r2/out/rm/{NAME}.png';bpy.ops.render.render(write_still=True)
