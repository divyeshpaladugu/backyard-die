# the House, floor by floor: python rooms4.py NAME[-dark] pxPerUnit samples. 39 px a unit on a phone, 12.3 units wide. Five people a floor: three on the couch, one each side in front
# yard: no table, only its shadow. yard-table: only the table. yard-all: both, to check
from kit import *
import numpy as np
FULL,PX,SMP=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);NAME,_,DK=FULL.partition('-');PART=DK if DK in('table','all','sign','signy','door','doory','flagr','flagt') else '';DK=DK=='dark';TH=math.radians(17);C,SN=math.cos(TH),math.sin(TH);WU=12.3;R=random.Random(5)
HT={'yard':424,'roof':176,'top':268}.get(NAME,236)/39;SH={'yard':1.75,'roof':.1}.get(NAME,.62)  # SH: how far the front edge of the floor sits above the bottom
s=reset();s.cycles.samples=SMP;s.cycles.max_bounces=5
for o in list(s.collection.objects):bpy.data.objects.remove(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.ortho_scale=max(WU,HT);o.location=Vector((0,SN,C))*(HT/2-SH)-Vector((0,C,-SN))*100;o.rotation_euler=(math.pi/2-TH,0,0);c.clip_end=400
s.render.resolution_x=int(WU*PX);s.render.resolution_y=int(round(HT*PX))
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND');out=NAME in('yard','roof','top')
bg.inputs[0].default_value=(.36,.42,.86,1) if DK or out else (.95,.84,.78,1);bg.inputs[1].default_value=.27 if DK else .62 if out else .5
def sun(e,r,col):
    l=bpy.data.lights.new('l','SUN');l.energy=e;l.angle=.25;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.rotation_euler=r
def lamp(p,e,col=(1,.74,.46),r=.3):
    l=bpy.data.lights.new('l','POINT');l.energy=e;l.color=col;l.shadow_soft_size=r;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=p
def panel(p,e,sz,col,aim=(0,2,0)):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=col;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(aim)-Vector(p)).to_track_quat('-Z','Y').to_euler()
if out:sun(1.25,(math.radians(50),math.radians(12),math.radians(30)),(.72,.74,1))
elif DK:panel((-5,-7,7),150,3,(.36,.46,1));panel((5,-6,3),36,3,(.5,.42,1))
else:panel((-3.5,-7,7),430,3.5,(1,.93,.84));panel((5,-6,3),90,3,(1,.8,.7))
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
import struct
def props():
    b=open('/mnt/project-files/arenas/table-cups-pots/3d/props.bytes','rb').read();o=4;out={}
    for k in range(3):
        l=b[o];n=b[o+1:o+1+l].decode();o+=1+l;v=struct.unpack('<I',b[o:o+4])[0];uv,col=b[o+4],b[o+5];o+=6
        P=np.frombuffer(b,'<f4',v*3,o).reshape(-1,3);o+=v*24;U=np.frombuffer(b,'<f4',v*2,o).reshape(-1,2);o+=v*8
        i=struct.unpack('<I',b[o:o+4])[0];o+=4;I=np.frombuffer(b,'<u2',i,o).reshape(-1,3);o+=i*2
        d=bpy.data.meshes.new(n);d.from_pydata([(p[0],-p[2],p[1]) for p in P.tolist()],[],I.tolist());u=d.uv_layers.new();idx=np.empty(len(d.loops),int);d.loops.foreach_get('vertex_index',idx);u.data.foreach_set('uv',U[idx].astype('f4').ravel());out[n]=d
    m=mat('#ffffff',.45);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/mnt/project-files/arenas/table-cups-pots/3d/props.png');m.node_tree.links.new(t.outputs[0],next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'])
    for d in out.values():d.materials.append(m);[setattr(p,'use_smooth',d.name[:3]=='cup') for p in d.polygons]
    def put(n,l,r=0,k=1):o=bpy.data.objects.new(n,out[n]);s.collection.objects.link(o);o.location=l;o.rotation_euler=(0,0,r);o.scale=(k,)*3;return o
    return put
def swag(P,sag,step=.58):  # one smooth string through the hooks in P, bulbs evenly spaced along it
    for (a,b),q in zip(zip(P,P[1:]),sag):
        n=max(3,round((b[0]-a[0])/step));f=lambda t:Vector(a).lerp(Vector(b),t)-Vector((0,0,q*4*t*(1-t)))
        d=bpy.data.curves.new('w','CURVE');d.dimensions='3D';d.bevel_depth=.022;d.bevel_resolution=3;k=d.splines.new('POLY');k.points.add(48)
        for i in range(49):k.points[i].co=(*f(i/48),1)
        o=bpy.data.objects.new('w',d);s.collection.objects.link(o);d.materials.append(ink)
        for i in range(n):
            v=f((i+.5)/n);cyl(ink,(v.x,v.y,v.z-.05),.045,.1,0,v=12);ball(glow,(v.x,v.y,v.z-.18),.115)
    for p_ in P:ball(ink,p_,.05)
def column(x,y,z,h):cyl(white,(x,y,z+h/2),.24,h,.02,v=32);B(white,x,y,z,.68,.68,.24,.03);B(white,x,y,z+h-.24,.68,.68,.24,.03)
def rail(x0,x1,y,z):
    B(white,(x0+x1)/2,y,z+1.05,x1-x0,.14,.12,.02)
    for i in range(int((x1-x0)/.32)+1):B(white,x0+i*.32,y,z,.09,.09,1.08,0)

wood,wood2=mat('#f0c98e',.5),mat('#e6bb7c',.5);W2=4.72
L=lambda p,e,c=(1,.74,.46),r=.3:lamp(p,e*(.22 if DK else 1),c,r)
def neon(c,k=3.):return mat(c,.4,emit=k*(1.3 if DK else 1))
def box(wall,wain,a,b,H=5.0,top=True):
    """one room of the cutaway: back wall, side walls in thickness, floor, the front edge of the floor"""
    B(wall,0,4.3,0,2*W2,.2,H);B(wain,0,4.17,0,2*W2,.12,1.5,.02);B(white,0,4.12,1.46,2*W2,.2,.12,.02);B(white,0,4.12,0,2*W2,.2,.3,.02);B(white,0,4.1,H-.42,2*W2,.24,.24,.03)
    n=16
    for i in range(n):B(a if i%2 else b,-W2+(i+.5)*2*W2/n,1.6,-.3,2*W2/n-.02,5.4,.3,.02)
    for q in(-1,1):
        B(wall,q*(W2+.0),1.9,0,.12,4.9,H,0);B(cream,q*(W2+.24),1.75,-.62,.44,5.3,H+.62,.03)
        for k in range(13):B(white if k%2 else cream,q*(W2+.25),-.93,-.6+k*.47,.5,.12,.46,.03)
    B(white,0,-1.02,-.62,2*W2+1.1,.3,.36,.05);B(yard_,0,-1.05,-.3,2*W2+1.1,.26,.2,.03)
yard_=blue
def rug(m,m2,x=0,y=1.1,w=6.2,d=2.9):
    B(m,x,y,0,w,d,.06,.02);B(m2,x,y,.03,w-.5,d-.4,.06,.02)
def sofa(m,m2,y=2.75,w=5.5):
    B(m,0,y,.22,w,1.8,.62,.16);B(m,0,y+.8,.4,w,.55,1.95,.24)
    for a in(-1,1):B(m,a*(w/2+.1),y-.08,.18,.56,1.95,1.25,.22)
    for i in range(3):B(m2,(i-1)*(w/3-.02),y-.25,.78,w/3-.08,1.45,.28,.12);cube(m2,((i-1)*(w/3-.02),y+.5,1.62),(w/3-.12,.4,1.15),.18,(-.12,0,0))
    for a in(-1,1):
        for b in(-.65,.6):cyl(wood2,(a*w*.45,y+b,.11),.08,.24,0,v=12)
def arm(m,m2,x,y,r):
    g=[B(m,0,0,.2,2.0,1.8,.62,.18),B(m,0,.75,.35,2.0,.55,1.95,.24),B(m2,0,-.18,.76,1.25,1.35,.28,.12),cube(m2,(0,.48,1.6),(1.25,.36,1.1),.16,(-.12,0,0))]+[B(m,a*.9,-.05,.18,.46,1.85,1.2,.18) for a in(-1,1)];grp(g,(x,y,0),(0,0,r))
def beanie(m,x,y,r=1.12):ball(m,(x,y,r*.5),r,(1.05,1,.62));ball(m,(x,y+.42,r*1.05),r*.8,(1.02,.62,.85))
def pend(x,y,z,m,H=5):cyl(ink,(x,y,(z+H)/2),.025,H-z,0,v=8);cyl(m,(x,y,z),.52,.42,.03,r2=.14,v=40);ball(neon('#ffe3a0',2.2),(x,y,z-.2),.19);L((x,y-.3,z-.6),28)
def ctable(m,x=0,y=.75):B(m,x,y,.55,2.0,.95,.12,.05);[B(m,x+a*.85,y+b*.33,0,.12,.12,.56,.02) for a in(-1,1) for b in(-1,1)]
if NAME=='living':
    box(mat('#2a86d1',.8),mat('#fdf3df',.7),wood,wood2);rug(pink,mat('#ff94b8',.9));sofa(red,mat('#f04a35',.7));beanie(yel,-3.65,.35);beanie(yel,3.65,.35)
    window(-3.35,4.18,2.0,1.6,2.0,dusk);frame(-1.15,4.18,2.85,1.35,1.4,yel,'die');frame(.75,4.18,3.0,1.1,1.25,cream,'cup');B(ink,3.1,4.05,2.25,2.3,.14,1.45,.05);B(neon('#7db4ff',1.1),3.1,3.96,2.35,2.1,.05,1.25,0);cyl(red,(2.75,3.8,2.95),.2,.75,.01,r2=.3,v=30);cyl(white,(2.75,3.8,3.32),.32,.08,.01,v=30);die(white,ink,(3.5,3.8,2.85),(.3,.2,.5),.5)
    cyl(steel,(-4.25,3.6,1.4),.05,2.8,0,v=10);cyl(neon('#ffdf9a',2),(-4.25,3.6,2.95),.5,.6,.02,r2=.3,v=30);L((-4.1,3.1,2.9),40);plant(4.25,3.5,0,1.7);L((0,.6,4.6),40)
if NAME=='kitchen':
    ck=mat('#fffaf0',.4);ck2=mat('#1fae9f',.4);box(mat('#ffd65a',.8),mat('#fffaf0',.6),ck,ck,5.0)
    for i in range(10):
        for j in range(6):
            if (i+j)%2:B(ck2,-W2+(i+.5)*2*W2/10,-.55+j*.9,.0,2*W2/10,.9,.012,0)
    B(teal,-1.2,3.75,0,4.6,.8,1.75,.04);B(white,-1.2,3.7,1.75,4.8,.95,.12,.03);B(teal,-1.6,3.95,3.3,3.6,.55,1.25,.05)
    for i in range(3):B(mat('#24bfae',.5),-2.8+i*1.2,3.66,3.4,1.08,.05,1.05,.03);ball(yel,(-2.4+i*1.2,3.6,3.65),.06)
    B(red,3.45,3.55,0,1.75,1.2,3.9,.18);B(white,3.45,2.93,2.6,1.6,.03,.05,0);B(steel,2.85,2.86,2.8,.09,.1,.75,.03);B(steel,2.85,2.86,1.4,.09,.1,.95,.03);B(yel,3.75,2.92,3.0,.36,.03,.36,.02);B(white,3.4,2.92,1.9,.4,.03,.5,.02)
    B(steel,-4.0,3.7,0,1.05,.95,1.9,.05);B(ink,-4.0,3.2,.5,.8,.04,.8,.03);cyl(red,(-4.0,3.6,2.12),.32,.36,.03,v=30)
    sofa(yel,mat('#ffd84f',.6),2.45);arm(red,mat('#ff5a45',.6),-3.6,.35,-.35);arm(red,mat('#ff5a45',.6),3.6,.35,.35)
    pend(-1.9,1.6,3.95,red);pend(1.9,1.6,3.95,red)
if NAME=='game':
    box(mat('#ff6a4d',.8),mat('#2b3a86',.7),mat('#3d4fae',.6),mat('#3548a3',.6));rug(mat('#1fae9f',.9),mat('#26c4b2',.9));sofa(mat('#2456e0',.5),mat('#3a6df2',.6));beanie(pink,-3.65,.35);beanie(teal,3.65,.35)
    for x,m,sc in((-4.0,pink,'#8ff0ff'),(-2.75,yel,'#b6ffa8')):
        B(m,x,3.6,0,1.12,1.15,3.6,.1);B(neon(sc,1.4),x,3.0,2.0,.86,.06,.8,0);B(ink,x,2.92,1.35,.98,.42,.2,.04);ball(red,(x-.22,2.8,1.68),.1);cyl(steel,(x-.22,2.8,1.58),.03,.2,0,v=8);B(neon('#fff3c0',1.6),x,3.0,3.05,1.0,.08,.36,.02)
    B(white,3.35,4.05,2.3,1.9,.12,1.35,.05);B(red,3.35,3.97,2.6,.75,.04,.6,0);B(white,3.35,3.95,2.68,.6,.04,.45,0);tor(mat('#ff8a1f',.4),(3.35,3.45,2.45),.42,.05)
    for k in range(10):
        a=k/10*math.tau;q=cyl(white,(3.35+.36*math.cos(a),3.45+.36*math.sin(a),2.1),.018,.66,0,v=6)
    ball(mat('#ff8a1f',.6),(4.1,3.0,.45),.42)
    n=neon('#ffe45c',4);  # a neon die on the wall
    for q in((0,.75,1.5,.09),(0,-.75,1.5,.09)):B(n,q[0],4.1,3.45+q[1]*.95-.05,q[2],.08,q[3],.03)
    for a in(-1,1):B(n,a*.74,4.1,2.74,.09,.08,1.45,.03)
    for a,b in((-.35,.35),(.35,.35),(0,0),(-.35,-.35),(.35,-.35)):ball(neon('#ff7db0',4),(a,4.06,3.45+b),.12)
    L((0,3.6,3.4),36,(1,.8,.35));L((-3.4,2.4,2.3),26,(.6,.95,1));L((1.5,.8,4.5),34)
if NAME=='movie':
    box(mat('#5a35a8',.8),mat('#40237f',.7),mat('#8c3346',.7),mat('#822c3f',.7));cur=mat('#d3203a',.6);cur2=mat('#b3152d',.6)
    for a in(-1,1):
        for i in range(7):cyl(cur if i%2 else cur2,(a*(4.55-i*.25),3.95,2.3),.17,4.5,0,v=16)
    rug(mat('#2b3a86',.9),mat('#3a4ca6',.9));sofa(mat('#e02a1a',.45),mat('#f2432f',.5));arm(mat('#e02a1a',.45),mat('#f2432f',.5),-3.6,.35,-.35);arm(mat('#e02a1a',.45),mat('#f2432f',.5),3.6,.35,.35)
    B(ink,0,4.0,2.75,4.3,.2,1.55,.06);B(neon('#fff2cc',1.3),0,3.88,2.95,3.7,.05,1.15,0)
    for i in range(3):die(white,ink,(-1.1+i*1.1,3.78,3.52),(.1+i*.2,.2,.3+i*.6),.55)
    for i in range(16):
        for z in(2.83,4.22):ball(neon('#ffd34d',3),(-2.03+i*.27,3.88,z),.06)
    for z in(3.1,3.4,3.7,4.0):
        for a in(-2.05,2.05):ball(neon('#ffd34d',3),(a,3.88,z),.06)
    # popcorn cart
    B(red,-3.05,3.2,.35,1.2,.8,1.1,.05);B(white,-3.05,3.2,1.45,1.3,.9,.1,.02);[B(yel,-3.05+a*.56,3.2+b*.36,1.5,.07,.07,1.1,.01) for a in(-1,1) for b in(-1,1)];B(red,-3.05,3.2,2.6,1.35,.95,.26,.08);[ball(mat('#fff3c8',.8),(-3.05+R.uniform(-.45,.45),3.2+R.uniform(-.3,.2),1.6+R.uniform(0,.5)),.13) for _ in range(46)];[tor(yel,(-3.05+a*.5,2.78,.33),.27,.05,(math.pi/2,0,0)) for a in(-1,1)]
    L((0,3.2,3.4),44,(1,.88,.6));L((-3,2.4,2.2),18);L((0,.6,4.6),34,(1,.8,.75))
if NAME=='top':
    # the rooftop: open sky, railing, string lights
    n=16
    for i in range(n):B(gr1 if i%2 else gr2,-W2+(i+.5)*2*W2/n,1.6,-.3,2*W2/n-.02,5.6,.3,.02)
    B(white,0,-1.02,-.62,2*W2+1.1,.3,.36,.05);B(yard_,0,-1.05,-.3,2*W2+1.1,.26,.2,.03)
    for q in(-1,1):B(cream,q*(W2+.24),1.75,-.62,.44,5.5,1.2,.04);B(white,q*(W2+.24),1.75,.55,.6,5.6,.14,.04)
    B(cream,0,4.4,0,2*W2+.9,.4,1.2,.04);B(white,0,4.4,1.15,2*W2+1.1,.55,.16,.04)
    for x in(-4.75,4.75):cyl(white,(x,4.4,3.1),.08,4.0,0,v=14)
    lights(-4.75,4.75,4.4,4.95,4,.42);lights(-4.75,4.75,1.0,5.35,3,.3) if 0 else None
    rug(mat('#ff94b8',.9),mat('#ffb4cd',.9));sofa(white,mat('#23b3a4',.7));
    for x,r in((-3.6,-.35),(3.6,.35)):arm(white,mat('#ffc814',.6),x,.35,r)
    L((0,.6,1.3),14)
    plant(-4.0,3.5,0,1.9);plant(4.0,3.5,0,1.9);cyl(steel,(2.9,3.7,.8),.05,1.6,0,v=10);cyl(white,(2.9,3.6,1.75),.16,1.3,.02,(1.0,0,.5),r2=.22,v=24)
    for x in(-3,0,3):lamp((x,3.4,4.2),46)
if NAME=='roof':
    H=3.35;v=[(-5.0,1.4,0),(5.0,1.4,0),(0,1.4,H)];mesh(v,[(0,1,2)],mat('#f8efe0',.7))
    for k in range(8):
        z=.05+k*.42;w_=(1-z/H)*10
        if w_>.6:cube(mat('#fffaf0',.7) if k%2 else cream,(0,1.32,z+.2),(w_,.1,.4),.02)
    for a in(-1,1):
        L_=math.hypot(5.6,H+.2);o=cube(red,(a*2.78,1.0,(H)/2+.2),(L_+.3,3.6,.3),.06);o.rotation_euler=(0,a*math.atan2(H+.2,5.6),0)
    B(white,0,.3,-.1,2*W2+1.3,2.9,.3,.05);B(mat('#d9604b',.7),3.1,2.6,1.2,.95,.95,2.6,.04);B(white,3.1,2.6,3.75,1.2,1.2,.2,.03);lights(-4.9,4.9,-1.15,.0,6,.26);lamp((0,-1.5,1.6),30)
if NAME=='yard':
    B(grass,0,4,-.5,18,24,.5,.0);lawn(3000,-6.4,3.4)
    ground=set(s.collection.objects)
    # the table from the match, side on: 8 feet long, the same feet as the people
    put=props();k=.64;ty=-2.2;put('table',(0,ty,0),math.pi/2,k)
    for a in(-3.6,3.6):
        for b in(-1.62,1.62):put('cup',(a*k,ty+b*k,2.5*k),0,k*1.35)
    die(white,ink,(.45,ty-.35,2.5*k+.16),(0,0,.5),.32)
    tab=set(s.collection.objects)-ground
    PY=4.0;PZ=2.0;B(white,0,PY+2.4,0,2*W2+1.1,5,PZ-.3,.03);planks(gr1,gr2,PY-.2,PY+5,PZ,10.4)
    for i in range(4):B(gr1 if i%2 else gr2,0,PY-.5-i*.6,0,4.7,.66,PZ-.3-i*.48,.04)
    for a in(-1,1):
        for i in range(6):B(mat('#dfe6f5',.7),a*(2.7+i*.45),PY-.13,.1,.36,.08,PZ-.5,.02)
        for k in range(5):ball(R.choice(grn),(a*(2.9+k*.72),PY-.8,.42),R.uniform(.5,.72),(1,.8,.95))
    W=PY+4.3;siding(mat('#fdf6e6',.7),0,W,PZ,2*W2+.9,6.2)
    B(white,0,W-.12,PZ,1.95,.16,3.75,.03);B(red,0,W-.25,PZ+.02,1.5,.2,3.4,.05);B(neon('#ffdf9a',1.8),0,W-.37,PZ+2.3,.95,.05,.65,0);ball(yel,(.52,W-.42,PZ+1.55),.1)
    for x in(-3.15,3.15):
        window(x,W-.15,PZ+1.35,1.6,2.0,neon('#ffcf80',1.7))
        for a in(-1,1):B(blue,x+a*1.2,W-.2,PZ+1.25,.5,.12,2.2,.03)
    for x in(-4.75,-2.1,2.1,4.75):column(x,PY+.1,PZ,4.9)
    B(white,0,PY+.1,PZ+4.85,2*W2+1.1,.8,.42,.04);swag([(x,PY-.34,PZ+4.82) for x in(-4.75,-2.1,2.1,4.75)],(.42,.62,.42))
    for x,r in((-3.6,-.2),(3.6,.2)):
        g=[B(white,0,0,.25,1.75,1.6,.55,.12),B(white,0,.7,.35,1.75,.4,1.8,.16),B(yel,0,-.15,.78,1.2,1.2,.24,.1)]+[B(white,a*.82,-.02,.2,.36,1.6,1.05,.12) for a in(-1,1)];grp(g,(x,PY+1.4,PZ),(0,0,r))
    plant(-1.45,W-.7,PZ);plant(1.45,W-.7,PZ)
    for x in(-3,0,3):lamp((x,PY+1.4,PZ+3.9),75)
    lamp((-4.8,1,2.4),30);lamp((4.8,1,2.4),30)

    base=set(s.collection.objects)
    def sign():
        z0=.42;w,h=3.5,1.16;y=-4.5;brd=mat('#ffc814' if PART[-1]=='y' else '#1c3fae',.45,coat=.2)
        for a in(-1.18,1.18):B(white,a,y+.12,0,.17,.12,z0+h-.1,.02)
        B(white,0,y,z0-.09,w+.18,.13,h+.18,.05);B(brd,0,y-.07,z0,w,.08,h,.03)
        for a in(-1,1):
            for b in(.12,h-.12):ball(steel,(a*(w/2-.12),y-.12,z0+b),.035)
    def door():
        W=PY+4.3;brd=mat('#ffc814' if PART[-1]=='y' else '#1c3fae',.45,coat=.2);z=PZ+.78;w,h=1.36,1.2;y=W-.42
        B(white,0,y,z-.05,w+.1,.07,h+.1,.03);B(brd,0,y-.05,z,w,.05,h,.02)
    def flag():
        T=PART[-1]=='t';w,h=(2.0,2.28) if T else (2.6,1.92);NX,NY=60,60;y0=PY-.42;z0=PZ+5.12;P={}
        def at(u,v):
            sg=.17*4*u*(1-u)*(1-.35*v);x=(u-.5)*w*(1-.035*math.sin(math.pi*v)*(1))
            f=.075*math.sin(u*9.5+.6+v*1.3)*(.35+.65*v)+.09*math.exp(-((u-.0-.32*v)/.09)**2)*(1-v)**.6+.09*math.exp(-((1-u-.32*v)/.09)**2)*(1-v)**.6+.05*math.sin(u*4-1.1)*v
            return Vector((x,y0-.12-f,z0-sg-v*h-.03*math.sin(u*7+1)*v))
        def keep(u,v):return not(T and 1/3<u<2/3 and v>5/6)
        V=[tuple(at(i/NX,j/NY)) for j in range(NY+1) for i in range(NX+1)];F_=[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NY) for i in range(NX) if keep((i+.5)/NX,(j+.5)/NY)]
        d=bpy.data.meshes.new('fl');d.from_pydata(V,[],F_);o=bpy.data.objects.new('fl',d);s.collection.objects.link(o);d.materials.append(mat('#ffffff',.85));[setattr(p,'use_smooth',True) for p in d.polygons];q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03
        for a in(0,1):
            c_=at(a,0);hk=Vector((c_.x+(-.13 if a==0 else .13),y0+.02,z0+.13));dv=hk-c_;r=cyl(ink,tuple((hk+c_)/2),.03,dv.length,0,v=8);r.rotation_euler=dv.to_track_quat('Z','Y').to_euler();ball(yel,tuple(hk),.07);ball(ink,tuple(c_+Vector((0,-.03,0))),.05)
        # where each point of the cloth lands, in page points on the 480 x 424 picture
        import json;G=16;cy=HT/2-SH;pt=[]
        for j in range(G+1):
            for i in range(G+1):
                p=at(i/G,j/G);sy=p.z*C+p.y*SN;pt.append([round(240+p.x*39,2),round((HT/2-(sy-cy))*39,2)])
        json.dump({'g':G,'p':pt},open(f'/tmp/m/r2/out/r4/{PART}.json','w'))
    if PART[:4]=='sign':sign()
    if PART[:4]=='door':door()
    if PART[:4]=='flag':flag()
    mine=set(s.collection.objects)-base
    if mine:
        for o in s.collection.objects:
            if o.type=='LIGHT' or o in mine:continue
            if PART[:4]=='sign' and o in ground and o.type=='MESH' and o.name!='x':o.is_holdout=True
            else:o.visible_camera=False
    elif PART!='all':
        for o in s.collection.objects:
            if o.type=='LIGHT':continue
            if PART=='table':
                if o in ground:o.is_holdout=True
                elif o not in tab:o.visible_camera=False
            elif o in tab:o.visible_camera=False
s.render.filepath=f'/tmp/m/r2/out/r4/{FULL}.png';bpy.ops.render.render(write_still=True)
