# The party's front door and the shoe rack. 1 unit = 100 px of the page; the rack's front is the plane y=0.
# python rack.py MODE SCALE SAMPLES   MODE: empty | full | next (yellow shelf edges)
import sys;sys.path.insert(0,'/tmp/b')
from kit import *
import struct,json,numpy as np
MODE,SC,SMP=sys.argv[-3],float(sys.argv[-2]),int(sys.argv[-1])
s=reset();s.render.film_transparent=False;PW,PH=540,940
s.render.resolution_x=int(PW*SC);s.render.resolution_y=int(PH*SC);s.cycles.samples=SMP;s.cycles.max_bounces=6
for o in list(bpy.data.objects):
    if o.type=='LIGHT':bpy.data.objects.remove(o)
RT,RB=350,670 # the rack's top and bottom on the plate
X=lambda px:(px-PW/2)/100
Z=lambda px:(RB-px)/100
# a camera that looks straight ahead, so everything on the front plane keeps its true shape
c=s.camera;D=17;c.location=(0,-D,Z(285));c.rotation_euler=(math.pi/2,0,0);c.data.sensor_fit='VERTICAL';c.data.sensor_height=24;c.data.lens=24*D/(PH/100);c.data.shift_y=-(PH/2-285)/PH;c.data.shift_x=0
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=hexc('#5b6fd6');bg.inputs[1].default_value=.55
def area(loc,to,e,sz,col):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=hexc(col)[:3];o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def point(loc,e,r,col):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.shadow_soft_size=r;l.color=hexc(col)[:3];o=bpy.data.objects.new('p',l);s.collection.objects.link(o);o.location=loc
area((-3.5,-7,7.5),(0,0,1.2),600,2.6,'#ffe3bd') # porch light, over your left shoulder
area((5,-6,3),(0,0,1.5),170,4,'#c3caff');area((-1,-6,1.2),(0,.5,.9),110,3,'#fff0da')
cream=mat('#fff3dc',.45);navy=mat('#1b2f66',.7);blue=mat('#2a59b5',.45);yel=mat('#ffc814',.4,emit=.35);wall=mat('#8f9bd8',.75);trim=mat('#e9ecff',.5);board=mat('#46548f',.65);gap=mat('#2a3363',.9);hall=mat('#e9a457',.8);floor=mat('#c98b55',.5);red=mat('#e02a1a',.4,coat=.2);dark=mat('#141c33',.6)
# porch floor: painted boards running away from you
for i in range(-9,10):cube(board,(i*.62,-2.2,-.05),(.6,7.6,.1),.02)
cube(gap,(0,-2.2,-.12),(13,7.6,.1),.0)
# the wall, with a door standing open
WY=1.55;DW,DT=1.42,5.35
def siding(x0,x1,z0,z1):
    z=z0
    while z<z1:
        o=cube(wall,((x0+x1)/2,WY+.1,z+.17),(x1-x0,.12,.36),.02,(-.09,0,0));z+=.34
siding(-5,-DW,0,8.2);siding(DW,5,0,8.2);siding(-DW-.1,DW+.1,DT+.05,8.2)
for x in(-DW,DW):cube(trim,(x,WY-.04,DT/2),(.26,.26,DT),.03)
cube(trim,(0,WY-.04,DT+.12),(2*DW+.42,.3,.3),.03);cube(trim,(0,WY-.08,DT+.31),(2*DW+.6,.4,.09),.02)
cube(hall,(0,6.2,3),(9,.1,7),0);cube(floor,(0,4.0,-.02),(4.7,4.5,.06),0)
for x in(-2.3,2.3):cube(hall,(x,4.1,3),(.1,4.3,7),0)
cube(hall,(0,4.1,DT+.7),(4.7,4.3,.1),0)
# an open doorway at the end of the hall, with the party's light in it
cube(mat('#f0b05c',.6,emit=.25),(.0,6.1,2.3),(1.5,.06,4.6),0)
for x in(-.8,.8):cube(trim,(x,6.05,2.27),(.14,.14,4.6),.02)
cube(trim,(0,6.02,4.64),(1.8,.18,.18),.02)
point((0,3.6,4.9),105,.35,'#ffd28a');point((0,1.9,4.6),26,.3,'#ffcf86')
# the door itself, swung in to the right
d=cube(blue,(DW-.16,2.75,DT/2-.05),(.12,2.3,DT-.2),.02)
# porch lamps
for x in(-2.05,2.05):
    cube(dark,(x,WY-.12,4.55),(.16,.12,.42),.02);cube(mat('#ffe2a0',.3,emit=5),(x,WY-.33,4.55),(.22,.22,.36),.03);cube(dark,(x,WY-.33,4.78),(.32,.32,.07),.02);cube(dark,(x,WY-.33,4.34),(.28,.28,.05),.02);point((x,WY-.6,4.55),16,.15,'#ffc56b')
# ---------- the rack ----------
L,R=16+75,374+75;DP=.78 # 75: the page is 390 wide inside a 540 plate
HT=[50,50,50,46,46,46];FR=6;BD=4;PZ=[236,180,180,110,110]
def box(m,x0,x1,y0,y1,d0=0,d1=DP,b=.012):return cube(m,((X(x0)+X(x1))/2,(d0+d1)/2,(Z(y0)+Z(y1))/2),((x1-x0)/100,d1-d0,abs(y1-y0)/100),b)
for x in(L,R-FR):box(cream,x,x+FR,RT+2,RB)
box(cream,L-4,R+4,RT-1,RT+FR,-.05,DP+.02,.018);box(cream,L+.5,R-.5,RB-FR,RB-.4,.004)
box(navy,L,R,RT,RB,DP-.03,DP,0)
bays=[];y=RT+FR;edges=[]
lip=yel if MODE=='next' else cream
for i,h in enumerate(HT):
    k=min(i,4);pz=PZ[k];x1=R-FR;xd=x1-pz
    y1=y+h
    if i<5:
        end=x1 if i!=4 else xd # the hat's bay has no board through its middle
        box(cream,L+FR,end,y1,y1+BD,.03,DP);box(lip,L+FR,end,y1-.5,y1+BD+.5,-.012,.03,.006)
        edges.append([L+FR,y1-1,end,y1+BD+1])
    else:
        box(lip,L+FR,x1,y1-.5,y1+BD+1,-.012,.0,.006);edges.append([L+FR,y1-1,x1,y1+BD+2])
    box(cream,xd-FR,xd,y-1,y1+1,.02,DP)
    n=[1,2,2,5,5,5][i];w=(xd-FR-(L+FR))/n
    for j in range(n):bays.append([L+FR+w*j,y,L+FR+w*(j+1),y1])
    y=y1+BD
ys=[RT+FR];
for h in HT:ys.append(ys[-1]+h+BD)
prize=[[R-FR-PZ[i],ys[i],R-FR,ys[i]+HT[i]] for i in range(4)]+[[R-FR-110,ys[4],R-FR,ys[5]+HT[5]]]
json.dump(dict(w=PW,h=PH,rack=[L-4,RT-1,R+4,RB],shoes=bays,prizes=prize,edges=edges),open('/tmp/b/out/map.json','w'))
# ---------- shoes ----------
def loft(secs,m,cap=True,sub=2):
    n=len(secs[0]);v=[p for q in secs for p in q];f=[]
    for a in range(len(secs)-1):
        for b in range(n):f.append((a*n+b,a*n+(b+1)%n,(a+1)*n+(b+1)%n,(a+1)*n+b))
    if cap:f+=[tuple(range(n)),tuple(range(len(v)-n,len(v)))]
    o=mesh(v,f,m,0,True);q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub;return o
def wid(t,w):return w*(.72*math.sin(math.pi*min(1,(t+.12)/.5)*.5)+.0 if t<.38 else .72+.28*math.sin((t-.38)/.32*math.pi/2) if t<.7 else math.sqrt(max(.02,1-((t-.7)/.33)**2)))
def sole(m,h=.09,w=.2,z=0,grow=1.06):
    T=[0,.03,.1,.2,.35,.5,.65,.8,.9,.96,1];up=[(t,wid(t,w)*grow) for t in T];P=[(t-.5,q) for t,q in up]+[(t-.5,-q) for t,q in reversed(up)]
    P=[(x*1.05,y) for x,y in P];n=len(P);v=[(x,y,z) for x,y in P]+[(x,y,z+h) for x,y in P];f=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)];return mesh(v,f,m,.02,True)
def upper(m,H,w=.19,z=.08,t0=0,t1=1):
    S=[];N=12
    for i in range(13):
        t=t0+(t1-t0)*i/12;h=H(t);q=wid(min(.985,max(.02,t)),w);S.append([((t-.5),q*math.cos(a)*(1 if math.sin(a)<.5 else .8),z+h*max(0,math.sin(a))**.8 if math.sin(a)>0 else z) for a in[j/N*math.tau for j in range(N)]])
    return loft(S,m)
def tube(m,x,w,l,z0,z1,lean=0,flare=1,lin=None):
    A=24;o=[];ring=lambda z,k,dx:[(x+dx+l*k*math.cos(a/A*math.tau),w*k*math.sin(a/A*math.tau),z) for a in range(A)]
    o.append(loft([ring(z0,1,0),ring((z0+z1)/2,.97,lean/2),ring(z1,flare,lean),ring(z1-.02,flare*.8,lean),ring(z0+.05,.7,0)],m,True,1))
    o.append(loft([ring(z1-.06,flare*.82,lean),ring(z1-.055,flare*.5,lean)],lin or dark,True,0));return o
def laces(m,H,n=4,t0=.42,t1=.68,w=.085,z=.08):
    o=[]
    for i in range(n):
        t=t0+(t1-t0)*i/(n-1);b=cyl(m,(t-.5,0,z+H(t)*.985),.018,2*w,.0,(math.pi/2,0,0),v=10);o.append(b)
    return o
low=lambda t:.27 if t<.25 else .27-.11*((t-.25)/.45)**1.1 if t<.7 else .16*math.sqrt(max(0,1-((t-.7)/.31)**2))+.012
def hightop(a,b='#fffaf0'):
    m=mat(a,.6);w=mat(b,.5);o=[sole(w,.1),upper(m,low)]+tube(m,-.27,.13,.17,.2,.62,-.0,1.02)
    o.append(ball(w,(.38,0,.13),1,(.13,.165,.11)));o+=laces(w,low);o+= [cyl(w,(-.12+.012*i,0,.32+.075*i),.016,.17,0,(math.pi/2,0,0),v=10) for i in range(4)]
    for y in(-.133,.133):o.append(cyl(w,(-.27,y,.45),.075,.012,.0,(math.pi/2,0,0)))
    return o
def sneaker(a,b,c='#fffaf0'):
    m=mat(a,.55);k=mat(b,.5);w=mat(c,.5);o=[sole(w,.13,.2,0,1.1),upper(m,low,z=.11)]+tube(m,-.26,.115,.16,.25,.41,-.01,1.03,k)+laces(w,low,4,z=.11)
    for y in(-1,1):
        q=cube(k,(.02,y*.158,.2),(.34,.03,.055),.012);q.rotation_euler=(0,-.35,0);o.append(q)
    return o
def slide(a,b='#fffaf0'):
    m=mat(a,.5);w=mat(b,.5);o=[sole(m,.13,.2,0,1.1)];S=[]
    for i in range(6):
        t=.5+.3*i/5;q=wid(t,.215);S.append([(t-.5,q*math.cos(g),.1+(.21-.03*i/5)*math.sin(g)) for g in[j/14*math.pi for j in range(15)]])
    v=[p for r in S for p in r];f=[(i*15+j,i*15+j+1,(i+1)*15+j+1,(i+1)*15+j) for i in range(5) for j in range(14)];x=mesh(v,f,w,0,True);q=x.modifiers.new('s','SOLIDIFY');q.thickness=.035;o.append(x);return o
def flop(a,b):
    m=mat(a,.6);k=mat(b,.4);o=[sole(m,.09,.2,0,1.12)]
    for y in(-1,1):
        P=[(.26,0,.1),(.18,y*.05,.19),(.04,y*.13,.21),(-.1,y*.185,.09)]
        for p,q in zip(P,P[1:]):
            d=Vector(q)-Vector(p);e=cyl(k,tuple((Vector(p)+Vector(q))/2),.03,d.length+.03,.0,v=12);e.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.append(e)
    return o
def boot(a,b,tall=.86,heel=True):
    m=mat(a,.45,coat=.2);k=mat(b,.5);h2=lambda t:.3 if t<.3 else .3-.12*((t-.3)/.4) if t<.7 else .18*math.sqrt(max(0,1-((t-.7)/.31)**2))+.012
    o=[sole(k,.07,.19,.05,1.04),cube(k,(-.38,0,.04),(.22,.27,.12),.02),upper(m,h2,z=.11)]+tube(m,-.25,.14,.18,.24,tall,-.02,1.15);return o
def clog(a):
    m=mat(a,.55);h2=lambda t:.17 if t<.33 else .17+.13*math.sin(min(1,(t-.33)/.2)*math.pi/2) if t<.72 else .3*math.sqrt(max(0,1-((t-.72)/.29)**2))+.012
    o=[sole(m,.13,.21,0,1.12),upper(m,h2,.21,.1),ball(dark,(-.24,0,.27),1,(.2,.13,.03))]
    for x,y in((.1,.06),(.1,-.06),(.2,0),(.2,.11),(.2,-.11)):o.append(ball(dark,(x,y,.1+h2(x+.5)*(1-abs(y)*1.2)),1,(.022,.022,.02)))
    for y in(-1,1):o.append(ball(mat('#fffaf0',.5),(-.06,y*.2,.25),1,(.04,.02,.04)))
    return o
def loafer(a,b):
    m=mat(a,.3,coat=.4);k=mat(b,.5);h2=lambda t:low(t)*.95;o=[sole(k,.07,.19),upper(m,h2,z=.06),ball(dark,(-.24,0,.29),1,(.2,.105,.035))]
    S=cube(k,(.12,0,.06+h2(.6)),(.07,.25,.03),.01);S.rotation_euler=(0,.2,0);o.append(S);return o
KINDS=[lambda:hightop('#e02a1a'),lambda:sneaker('#fffaf0','#2a59b5'),lambda:boot('#e8a33a','#3a2440'),lambda:clog('#35b56a'),lambda:sneaker('#ffc814','#141c33'),
 lambda:slide('#1b2f66'),lambda:hightop('#fffaf0','#fffaf0'),lambda:flop('#ff7a59','#fffaf0'),lambda:boot('#ffc814','#c98a00',.8),lambda:loafer('#7a1f2b','#fffaf0'),
 lambda:sneaker('#ff5fa2','#fffaf0'),lambda:hightop('#3a8fe0'),lambda:clog('#ffa640'),lambda:slide('#e02a1a','#fffaf0'),lambda:boot('#e9e4da','#2a59b5'),
 lambda:sneaker('#7b57d1','#ffc814'),lambda:flop('#35b56a','#ffc814'),lambda:loafer('#2b3b78','#fffaf0'),lambda:hightop('#ffc814'),lambda:sneaker('#e02a1a','#fffaf0')]
rnd=random.Random(3)
if MODE=='hat':s.cycles.samples=64
def bbox(ob):
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();P=[]
    for o in ob:
        if o.type!='MESH':continue
        e=o.evaluated_get(dg);M=e.matrix_world;P+=[M@Vector(q) for q in e.bound_box]
    return [min(p[i] for p in P) for i in range(3)],[max(p[i] for p in P) for i in range(3)]
def pair(kind,b,big):
    x0,y0,x1,y1=b;objs=[];roots=[]
    flip=rnd.random()<.35
    for q in range(2):
        o=kind();a=-.62-(.16 if q else 0)+rnd.uniform(-.08,.08);a=math.pi-a if flip else a
        e=grp(o,(((-.13 if flip else .13) if q else 0)+0,.34*q,0),(0,0,a),1);objs+=o;roots.append(e)
    r=grp(roots);lo,hi=bbox(objs);k=min(((x1-x0)-3)/100/(hi[0]-lo[0]),((y1-y0)-4)/100/(hi[2]-lo[2]),(DP-.1)/(hi[1]-lo[1]))
    zk=min(1.3,((y1-y0)-4)/100/((hi[2]-lo[2])*k));r.scale=(k,k,k*zk);r.location=(X((x0+x1)/2)-(lo[0]+hi[0])/2*k,.05-lo[1]*k,Z(y1)-lo[2]*k*zk)
if MODE=='mask':
    old=set(bpy.data.objects)
    for i,b in enumerate(bays):pair(KINDS[i],b,i<5)
    for o in old:
        if o.type=='MESH':o.hide_render=True
    s.render.film_transparent=True;s.cycles.samples=8;s.cycles.use_denoising=False;s.cycles.max_bounces=0
if MODE in('full','hat'):
    for i,b in enumerate(bays if MODE=='full' else []):pair(KINDS[i],b,i<5)
    def mid(b):return X((b[0]+b[2])/2),Z(b[3])
    # coins
    src=open('/tmp/b/coins_old.py').read().split('def pics')[0].replace("sys.path.insert(0,'/tmp/m/r2')","0").replace('from PIL import Image,ImageFilter','').replace('import numpy as np,cv2','');exec(src)
    x,z=mid(prize[0]);
    for dx,dy,n in((-.62,.34,4),(-.16,.42,6),(.3,.3,5),(.74,.4,3)):
        for i in range(n):coin((x+dx+.012*((i*7)%3-1),dy,z+i*.058),(0,0,i*1.7+dx),.22)
    coin((x-.42,.12,z+.205),(math.radians(74),0,math.radians(-8)),.21);coin((x+.5,.13,z+.2),(math.radians(76),0,math.radians(12)),.21)
    # Diamond Dice
    ice=mat('#38bdf2',.12,coat=1);b=next(n for n in ice.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs;b['Emission Color'].default_value=hexc('#38bdf2');b['Emission Strength'].default_value=.22;pw=mat('#ffffff',.3)
    def dd(x,y,z,k,r):die(ice,pw,(x,y,z+k/2),(0,0,r),k,.14)
    x,z=mid(prize[1]);dd(x-.44,.36,z,.31,.5);dd(x-.03,.3,z,.33,-.35);dd(x+.42,.38,z,.31,.75)
    x,z=mid(prize[3]);dd(x-.25,.36,z,.3,.45);dd(x+.17,.3,z,.32,-.4)
    # the banner, standing against the back
    x,z=mid(prize[2]);bm=mat('#ffffff',.6);t=bm.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(sys.argv[-4]);P=next(n for n in bm.node_tree.nodes if n.type=='BSDF_PRINCIPLED');bm.node_tree.links.new(t.outputs[0],P.inputs['Base Color']);bm.node_tree.links.new(t.outputs[0],P.inputs['Emission Color']);P.inputs['Emission Strength'].default_value=.35
    w,h=1.6,.44;cube(cream,(x,.33,z+h/2+.005),(w+.05,.04,h+.03),.01);d=bpy.data.meshes.new('b');d.from_pydata([(x-w/2,.3,z+.02),(x+w/2,.3,z+.02),(x+w/2,.3,z+h),(x-w/2,.3,z+h)],[],[(0,1,2,3)]);u=d.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate([(0,0),(1,0),(1,1),(0,1)])];o=bpy.data.objects.new('b',d);s.collection.objects.link(o);d.materials.append(bm)
    # the soda hat
    I='/mnt/project-files/unity-characters/items/';b=open(I+'sodahat-mullet.bin','rb').read();h=struct.unpack('<I',b[:4])[0];K=json.loads(b[4:4+h]);N=K['v'];o=4+h;P=np.frombuffer(b,'<f4',N*3,o).reshape(-1,3);o+=N*28;U=np.frombuffer(b,'<u2',N*2,o).reshape(-1,2)/65535;F_=np.frombuffer(b,'<u2',K['i'],o+N*4).reshape(-1,3)
    d=bpy.data.meshes.new('h');d.from_pydata([(p[0],-p[2],p[1]) for p in P.tolist()],[],F_.tolist());u=d.uv_layers.new();ix=np.empty(len(d.loops),int);d.loops.foreach_get('vertex_index',ix);Q=U[ix].copy();u.data.foreach_set('uv',Q.astype('f4').ravel());[setattr(p,'use_smooth',True) for p in d.polygons]
    hm=mat('#ffffff',.35);t=hm.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(I+'sodahat.jpg');hm.node_tree.links.new(t.outputs[0],next(n for n in hm.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Base Color']);d.materials.append(hm);ho=bpy.data.objects.new('h',d);s.collection.objects.link(ho)
    ho.rotation_euler=(0,0,.25);lo,hi=bbox([ho]);b_=prize[4];k=min(.92/(hi[0]-lo[0]),.70/(hi[2]-lo[2]));x,z=mid(b_);ho.scale=(k,)*3;ho.location=(x-(lo[0]+hi[0])/2*k,.36-(lo[1]+hi[1])/2*k,z+.10-lo[2]*k)
    cyl(cream,(x-.02,.4,z+.02),.2,.04,.012);cyl(cream,(x-.02,.4,z+.25),.035,.46,.0);ball(cream,(x-.02,.4,z+.47),.09)
s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03
if MODE=='hat':q=s.render;q.use_border=True;q.use_crop_to_border=False;q.border_min_x=(prize[4][0]-1)/PW;q.border_max_x=(prize[4][2]+1)/PW;q.border_min_y=1-(prize[4][3]+1)/PH;q.border_max_y=1-(prize[4][1]-1)/PH
if MODE=='full':q=s.render;q.use_border=True;q.use_crop_to_border=False;q.border_min_x=(L-6)/PW;q.border_max_x=(R+6)/PW;q.border_min_y=1-(RB+4)/PH;q.border_max_y=1-(RT-6)/PH
import time;print('BUILT',time.process_time(),flush=True)
s.render.filepath=f'/tmp/b/out/{MODE}.png';bpy.ops.render.render(write_still=True)
