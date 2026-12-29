# the five places as small 3D models for the climb page. python places3d.py NAME [size] [samples]
from kit import *
import struct,numpy as np
name=sys.argv[-3] if len(sys.argv)>3 else sys.argv[1];W=int(sys.argv[2]) if len(sys.argv)>2 else 460;SMP=int(sys.argv[3]) if len(sys.argv)>3 else 24
s=reset();s.render.resolution_x=W;s.render.resolution_y=W;s.cycles.samples=SMP;R=random.Random(4)
night=name=='rooftop'
def noisy(a,b,sc=1.5,rough=.8,sx=(1,1,1),bump=0):
    m=mat(a,rough);n=m.node_tree;P=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=5
    g=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sx;r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.38;r.color_ramp.elements[1].position=.62;r.color_ramp.elements[0].color=hexc(a);r.color_ramp.elements[1].color=hexc(b)
    n.links.new(g.outputs['Object'],mp.inputs[0]);n.links.new(mp.outputs[0],t.inputs['Vector']);n.links.new(t.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],P.inputs['Base Color']);return m
def slab(top,side,w=20,d=16,h=1.8,lip=.45):
    cube(side,(0,0,-h/2-lip+.05),(w-.5,d-.5,h),.5);cube(top,(0,0,-lip/2),(w,d,lip),.22)
def tufts(n,cols,box,h=.38,avoid=()):
    for c in cols:
        v=[];f=[]
        for i in range(n):
            x=R.uniform(box[0],box[1]);y=R.uniform(box[2],box[3])
            if any(a<=x<=b and c_<=y<=d for a,b,c_,d in avoid):continue
            for k in range(3):
                a=R.uniform(0,6.28);w=.05;q=h*R.uniform(.5,1.1);px=x+R.uniform(-.1,.1);py=y+R.uniform(-.1,.1);j=len(v);v+=[(px-w*math.cos(a),py-w*math.sin(a),0),(px+w*math.cos(a),py+w*math.sin(a),0),(px+R.uniform(-.14,.14),py+R.uniform(-.14,.14),q)];f.append((j,j+1,j+2))
        d=bpy.data.meshes.new('g');d.from_pydata(v,[],f);o=bpy.data.objects.new('g',d);s.collection.objects.link(o);d.materials.append(c)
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
TAGS={}
def tag(n):
    for o in s.collection.objects:
        if o.name not in TAGS and o.type in('MESH','CURVE'):TAGS[o.name]=n
def hook(l):ball(mat('#20232e',.42,coat=.35),l,.16)
put=props()
def table(x=0,y=0,r=math.pi/2,k=1.25,z=0):
    tag('ground');c,q=math.cos(r),math.sin(r);put('table',(x,y,z),r,k);tag('table')
    for a in(-1.62,1.62):
        for b in(-3.6,3.6):put('cup',(x+(a*c-b*q)*k,y+(a*q+b*c)*k,z+2.5*k),0,k*1.35);tag('cup %d%d'%(a>0,b>0))
    die(mat('#fffaf0',.3),mat('#1d1512',.4),(x+.4,y-.2,z+2.5*k+.32),(.0,.0,.5),.62);tag('die')
def blob(cols,l,r,n=26,k=.46,sq=.8):
    for i in range(n):
        a=R.uniform(0,6.28);u=R.uniform(-1,1);q=math.sqrt(1-u*u);rr=r*R.uniform(.55,.8);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=r*k*R.uniform(.75,1.15),location=(l[0]+q*math.cos(a)*rr,l[1]+q*math.sin(a)*rr,l[2]+u*rr*sq));o=fin(R.choice(cols),0,True);t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=.35;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=.32
def tree(x,y,h,r,cols,bark):
    cyl(bark,(x,y,h/2),.55,h,.05,r2=.34);cyl(bark,(x+.7,y,h*.86),.2,2.2,.03,(0,.7,0));cyl(bark,(x-.7,y,h*.82),.2,2.2,.03,(0,-.7,0));blob(cols,(x,y,h+r*.55),r)
def lights(p,q,sag,n,e=1.3):
    W_=mat('#1b1b22',.6);B=mat('#ffc04d',.3,emit=e);last=None
    for i in range(n*3+1):
        t=i/(n*3);v=Vector(p).lerp(Vector(q),t);v.z-=sag*4*t*(1-t)
        if last:
            d=v-last;o=cyl(W_,tuple((v+last)/2),.035,d.length,0,v=8);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        if i%3==1:ball(B,(v.x,v.y,v.z-.22),.17)
        last=v
def plank(m,x,y,z,w,h,d=.18,r=0):return cube(m,(x,y,z),(w,d,h),.04,(0,0,r))
white=mat('#fffaf0',.5);red=mat('#e02a1a',.4,coat=.2);blue=mat('#244f9e',.4);yel=mat('#ffc814',.4);metal=mat('#c4ccd8',.3,.6);dark=mat('#23262f',.5);tyre=mat('#1c1d22',.7)
grass=noisy('#5f9e2f','#7cb83a',.35);blades=[mat('#6fae35',.7),mat('#8cc64a',.7),mat('#4e8a27',.7)];soil=noisy('#6d5243','#8a6a55',.8);sand=noisy('#f2cf8f','#f8dfae',.6);
TB=(-5.6,5.6,-3.2,3.2);under=mat('#b89a64',.9)
def dirt(x,y,a,b):o=cyl(under,(x,y,.0),1,.03,0);o.scale=(a,b,1)
if name=='backyard':
    slab(grass,soil);dirt(0,-1.2,6.6,3.6);tufts(1500,blades,(-9.7,9.7,-7.7,7.7),avoid=[(-5,5,-3.6,1.4)]);table(0,-1.2)
    tag('ground');wood=[noisy(a,b,1,.8,(4,4,.5)) for a,b in(('#c79a62','#b58550'),('#d3a870','#bf9058'),('#bd8f5a','#ab7c49'))]
    for i in range(20):x=-9.4+i*.99;plank(R.choice(wood),x,7.3,2.5+R.uniform(-.08,.08),.9,4.9)
    for z in(1.2,3.9):plank(wood[0],0,7.05,z,19.6,.4,.2)
    for i in range(8):o=plank(R.choice(wood),9.4,6.6-i*.99,2.5+R.uniform(-.08,.08),.9,4.9,r=math.pi/2)
    tag('fence');tree(-6.8,4.4,6.2,3.4,[noisy('#3f8a2a','#62ad38',1),noisy('#54a033','#79c044',1)],soil)
    tag('tree');lights((-4.6,4.4,7.6),(9.2,6.62,6.7),1.5,9);hook((9.2,6.62,6.7));tag('little lights');blob(blades,(7.2,5.3,.5),1.2,14);tag('bush')
    # lawn chair and a kiddie pool with a flamingo pink ring
    for x in(6.2,8):
        for a in(.5,-.5):cyl(metal,(x,1.6,1.05),.07,2.5,0,(a,0,0),v=12)
    for i in range(4):plank(blue if i%2 else white,7.1,1.05+i*.36,1.35,1.8,.09,.3)
    for i in range(4):plank(blue if i%2 else white,7.1,2.32+i*.1,1.65+i*.4,1.8,.32,.09)
    tag('chair');lathe([(0,.12),(1.9,.12),(1.95,.75),(2.15,.8),(2.2,.6),(2.1,0)],mat('#3fb3ea',.3),(-7.35,-5.0,0));cyl(mat('#a8e8ff',.05,coat=1),(-7.35,-5.0,.52),1.95,.05,0);tor(mat('#ff8ac4',.35,coat=.4),(-6.95,-4.9,.68),.72,.26);tag('pool')
elif name=='frat-house':
    slab(grass,soil);tufts(2100,blades,(-9.7,9.7,-7.7,7.7),avoid=[(-2.4,2.4,-.6,2),(-8.7,8.7,1.2,8),(-5,5,-5.8,-1.2)]);dirt(0,-3.5,6.4,3.2);tag('ground')
    stone=noisy('#cfd3dc','#b9bfcc',1);
    for i in range(3):plank(stone,0,.2-i*.0,.18+i*.36,4.4,.36,1.8-i*.55).location.y=.9+i*.27
    cube(stone,(0,4.6,.6),(17,6.2,1.2),.06)
    wall=noisy('#fffaf0','#f1ece2',1);cube(wall,(0,5.5,5.4),(16,4,8.6),.06)
    for z in np.arange(1.7,9.6,.42):plank(wall,0,3.52,z,15.9,.36,.1)
    roof=noisy('#c22417','#e02a1a',1.2);ext([(-9,0),(9,0),(0,4.1)],6.4,roof,.08,l=(0,4.4,9.6));ext([(-7.4,0),(7.4,0),(0,3.3)],.3,wall,.05,l=(0,1.12,9.8));plank(wall,0,2.4,9.5,17,.6,3.4)
    for x in(-7.4,-4.4,-2.1,2.1,4.4,7.4):cyl(wall,(x,1.75,5.3),.36,8,.03,r2=.3);cube(wall,(x,1.75,1.4),(1,1,.4),.05);cube(wall,(x,1.75,9.1),(1,1,.4),.05)
    cube(blue,(0,3.4,3.5),(2,.2,4.5),.05);ball(yel,(.7,3.22,3.4),.13);gl=mat('#9ed4ff',.08)
    for x in(-6,-3.2,3.2,6):
        for z in(3.8,7.6):
            cube(white,(x,3.42,z),(1.7,.16,2.5),.03);cube(gl,(x,3.34,z),(1.35,.12,2.15),.02);plank(white,x,3.28,z,1.4,.1,.08)
            for k in(-1,1):plank(blue,x+k*1.09,3.4,z,.36,2.5,.12)
    die(white,mat('#1d1512',.4),(0,.75,11.2),(0,0,0),1.7)
    for x,w in((-5.9,2.3),(-3.25,1.65),(3.25,1.65),(5.9,2.3)):
        plank(white,x,1.75,2.5,w,.14,.16);plank(white,x,1.75,1.55,w,.1,.12)
        for i in range(int(w/.3)):plank(white,x-w/2+(i+.5)*w/int(w/.3),1.75,2.0,.09,1.0,.09)
    tag('house');table(0,-3.5);
        # the couch on the lawn
    pl=mat('#ffc814',.7)
    grp([cube(pl,(0,0,.7),(3.6,1.6,.8),.25),cube(pl,(0,.65,1.5),(3.6,.6,1.6),.25),cube(pl,(-1.8,0,1.1),(.6,1.7,1.3),.25),cube(pl,(1.8,0,1.1),(.6,1.7,1.3),.25)],(7.6,-1.3,0),(0,0,-.5));tag('couch')
    blob(blades,(-8.6,-.35,.5),1.0,14);tag('bush L');blob(blades,(9.0,-4.6,.45),.8,12);tag('bush R')
elif name=='tailgate':
    TP=(-.05,5.2)
    slab(grass,soil);tufts(1500,blades,(-9.7,9.7,-7.7,7.7),avoid=[(-5,5,-4.8,-.2)]);dirt(0,-2.5,6.4,3.2);table(0,-2.5)
    def truck(x,y,r,c):
        p=mat(c,.25,coat=1);q=[cube(p,(0,0,1.7),(7.4,2.9,1.3),.22),cube(p,(.5,0,2.9),(2.5,2.7,1.5),.4),cube(mat('#a9d8f5',.05),(.5,0,3.0),(2.62,2.3,.95),.2),cube(mat('#a9d8f5',.05),(.5,0,3.0),(1.9,2.76,.95),.15),cube(dark,(-2.3,0,2.36),(2.5,2.4,.1),.03),cube(metal,(3.72,0,1.3),(.25,2.9,.45),.08),cube(metal,(-3.72,0,1.3),(.25,2.9,.45),.08),cube(p,(-3.65,0,2.45),(.16,2.8,.6),.05),cube(p,(-2.3,1.35,2.45),(2.6,.16,.6),.05),cube(p,(-2.3,-1.35,2.45),(2.6,.16,.6),.05)]
        for a in(-2.3,2.3):
            for b in(-1.35,1.35):q+=[cyl(tyre,(a,b,.85),.85,.55,.1,(math.pi/2,0,0)),cyl(metal,(a,b*1.12,.85),.42,.4,.05,(math.pi/2,0,0))]
        for b in(-1,1):q+=[ball(mat('#fff3c0',.2,emit=1),(3.72,b,1.95),.26)]
        return grp(q,(x,y,0),(0,0,r))
    truck(-5.95,4.5,-.14,'#d8281a');tag('red truck');truck(6.1,3.7,.32,'#1f7f86');tag('teal truck')
    def tent(x,y,c1,c2):
        for a in(-1.85,1.85):
            for b in(-1.85,1.85):cyl(white,(x+a,y+b,2.9),.09,5.8,0,v=12)
        h=2.2;P=[(-h,-h,0),(h,-h,0),(h,h,0),(-h,h,0),(0,0,2)];
        for i in range(4):
            o=mesh([P[i],P[(i+1)%4],P[4],(P[i][0],P[i][1],-.6),(P[(i+1)%4][0],P[(i+1)%4][1],-.6)],[(0,1,2)],c1 if i%2 else c2);o.location=(x,y,5.8);o.modifiers.new('s','SOLIDIFY').thickness=.06
        for i,(a,b,w,d) in enumerate(((0,-h,2*h+.08,.08),(h,0,.08,2*h+.08),(0,h,2*h+.08,.08),(-h,0,.08,2*h+.08))):cube(c1 if i%2 else c2,(x+a,y+b,5.56),(w,d,.6),.02)
    tent(TP[0],TP[1],white,red);tag('tent')
    # goal post and stadium lights
    gp=mat('#ffd21e',.35,coat=.5);cyl(gp,(7.2,7.3,2),.2,4,0);cyl(gp,(7.2,7.3,4.1),.17,5,0,(0,math.pi/2,0));[cyl(gp,(7.2+k,7.3,7.3),.15,6.4,0) for k in(-2.45,2.45)];tag('goal post')
    cyl(metal,(-8.7,7.3,5.8),.2,11.6,0);cube(metal,(-8.7,7.2,12.4),(3.4,.3,1.9),.05)
    for i in range(4):
        for j in range(2):ball(mat('#fffbe0',.2,emit=3),(-9.9+i*.8,6.98,11.98+j*.85),.32)
    tag('stadium light')
    tree(-8,-.6,3.6,1.9,[noisy('#ee7a1c','#f6a21f',1),noisy('#d9481c','#ee7a1c',1)],soil);tag('tree')
    fb=mat('#a5431f',.5);o=ball(fb,(5.6,-6.3,.45),.45,(1.6,1,1));plank(white,5.6,-6.77,.5,.5,.07,.05);tag('football')
    # corn hole free: a folded blue chair and a stack of cups
    for k in range(3):put('cup',(-8.6+k*1.55,-6.3+.25*(k%2),0),0,1.25*1.35);tag('ground cup %d'%k)
elif name=='beach':
    slab(sand,noisy('#e0b878','#c99a5c',.8));sea=mat('#25b3cf',.06,coat=1);o=cube(sea,(0,6.0,.02),(19.8,3.9,.3),.1);tr=mat('#7be0e8',.1,coat=1);cube(tr,(0,4.15,.0),(19.8,1.0,.24),.1)
    for i in range(34):ball(white,(-9.6+i*.58,3.55+.22*math.sin(i*1.1),.02),.34,(1.3,.8,.35))
    table(0,-2.6)
    wd=noisy('#f3e2c0','#e2cba0',1,.7,(1,1,5));T=(-7.2,3.3)
    for a in(-1.4,1.4):
        for b in(-1.2,1.2):cyl(wd,(T[0]+a*1.1,T[1]+b*1.1,2),.15,4.2,0,(b*.06,-a*.05,0),v=12)
    cube(wd,(*T,4),(4.1,3.6,.25),.05);cube(white,(T[0],T[1]+.3,5.6),(2.9,2.5,3),.06);cube(mat('#35c0b0',.4),(T[0],T[1]-.98,5.9),(1.7,.1,1.3),.03);ext([(-2.2,0),(2.2,0),(0,1.3)],3.7,red,.05,l=(T[0],T[1]+.1,7.1))
    for i in range(3):plank(red,T[0],T[1]-1.7,4.5+i*.0+.75*i/2,4,.12,.12)
    tag('lookout')
    for i in range(7):plank(wd,T[0]-1.0,T[1]-1.95-i*.32,3.62-i*.56,1.1,.12,.35)
    for k in(-.58,.58):o=cube(wd,(T[0]-1.0+k,T[1]-2.95,1.88),(.12,.26,4.45),.03,(-.52,0,0))
    tag('lookout')
    # palm
    pb=noisy('#b98a55','#d0a46b',1);px,py=7.4,1.2
    for i in range(12):cyl(pb,(px-.0+.012*i*i,py,.4+i*.72),.42-.012*i,.8,.05,(0,.03*i,0),r2=.36-.012*i,v=24)
    lf=[mat('#3da043',.5),mat('#59bd4a',.5)];tx,tz=px+1.6,8.9
    for i in range(10):
        a=i/10*6.283+.2;v=[];f=[]
        for k in range(9):
            t=k/8;r_=3.7*t;z=tz+1.1*math.sin(t*2.6)-2.3*t*t;w=.62*math.sin(min(1,t*1.15+.08)*math.pi)**.6 if t<.93 else .05
            c,q=math.cos(a),math.sin(a);v+=[(tx+c*r_-q*w,py+q*r_+c*w,z-.18),(tx+c*r_,py+q*r_,z),(tx+c*r_+q*w,py+q*r_-c*w,z-.18)]
            if k:j=k*3;f+=[(j-3,j-2,j+1,j),(j-2,j-1,j+2,j+1)]
        o=mesh(v,f,lf[i%2],0,True);o.modifiers.new('s','SOLIDIFY').thickness=.05
    for q in((0,-.3),(.3,.2),(-.3,.15)):ball(mat('#7a5230',.6),(tx+q[0],py+q[1],tz-.35),.3)
    tag('palm')
    # umbrella, towel, boards, ball
    ux,uy=7.9,-3.9;cyl(white,(ux,uy,2.4),.08,4.8,0,(0,.12,0),v=12)
    for i in range(8):
        v=[(0,0,1.15)];f=[]
        for k in range(1,6):
            for j in range(5):a=(i+j/4)*math.pi/4;r_=k/5*2.5;v.append((r_*math.cos(a),r_*math.sin(a),1.15-1.2*(k/5)**2))
        for j in range(4):f.append((0,1+j,2+j))
        for k in range(4):
            for j in range(4):b=1+k*5+j;f.append((b,b+5,b+6,b+1))
        o=mesh(v,f,(red,white)[i%2],0,True);o.location=(ux+.28,uy,3.95);o.rotation_euler=(0,.12,0)
    tag('umbrella')
    for i in range(6):plank((blue,white)[i%2],6.9,-6.6+i*.0,.05,.5,.06,2).location=(3.4+i*.5,-6.75,.05);tag('towel')
    for x,c in((-3.6,'#ff6fae'),(-2.0,'#ffc814')):
        o=ball(mat(c,.25,coat=1),(x,2.3,2.2),1,(.62,.13,2.6));o.rotation_euler=(-.08,.06,0);tag('board '+c)
    bb=ball(white,(-7,-5.4,.85),.85)
    for i in range(3):o=cyl((red,blue,yel)[i],(-7,-5.4,.85),.866,.42,.05,(.5,i*1.05,i*1.05))
    tag('beach ball')
else:
    brick=mat('#a83f2c',.8);n=brick.node_tree;P=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');b=n.nodes.new('ShaderNodeTexBrick');g=n.nodes.new('ShaderNodeTexCoord');b.inputs['Color1'].default_value=hexc('#b5452f');b.inputs['Color2'].default_value=hexc('#93372a');b.inputs['Mortar'].default_value=hexc('#d9b8a4');b.inputs['Scale'].default_value=.9;b.inputs['Mortar Size'].default_value=.018
    x=n.nodes.new('ShaderNodeSeparateXYZ');c=n.nodes.new('ShaderNodeCombineXYZ');ad=n.nodes.new('ShaderNodeMath');n.links.new(g.outputs['Object'],x.inputs[0]);n.links.new(x.outputs[0],ad.inputs[0]);n.links.new(x.outputs[1],ad.inputs[1]);n.links.new(ad.outputs[0],c.inputs[0]);n.links.new(x.outputs[2],c.inputs[1]);n.links.new(c.outputs[0],b.inputs['Vector']);n.links.new(b.outputs[0],P.inputs['Base Color'])
    cap=noisy('#d9dce6','#c2c7d6',1);cube(brick,(0,0,-5),(19,15,9.6),.08);cube(cap,(0,0,-.35),(20,16,.5),.12);cube(cap,(0,0,-9.5),(20,16,.7),.12);cube(noisy('#8d93a8','#7d839a',.8),(0,0,-.05),(18.8,14.8,.2),.03)
    for a in((0,7.6,19.9,.7),(0,-7.6,19.9,.7)):cube(brick,(a[0],a[1],.45),(a[2],a[3],1),.05);cube(cap,(a[0],a[1],1.02),(a[2]+.2,a[3]+.25,.22),.05)
    for x in(-9.6,9.6):cube(brick,(x,0,.44),(.68,14.4,.98),.05);cube(cap,(x,0,1.02),(.95,14.24,.22),.05)
    lit=mat('#ffd070',.4,emit=1.05);off=mat('#3a4a86',.15)
    for i in range(6):
        for z in(-3.2,-6.9):w=(-7.9+i*3.16,z);cube(cap,(w[0],-7.5,z),(1.8,.2,2.3),.03);cube(lit if (i*7+int(-z))%3 else off,(w[0],-7.6,z),(1.4,.16,1.9),.02);plank(cap,w[0],-7.7,z,1.45,.1,.1);cube(cap,(w[0],-7.7,z-1.25),(2.1,.5,.22),.03)
    for i in range(4):
        for z in(-3.2,-6.9):cube(cap,(9.5,-5.2+i*3.4,z),(.2,1.8,2.3),.03);cube(lit if (i+int(-z))%2 else off,(9.6,-5.2+i*3.4,z),(.16,1.4,1.9),.02)
    tag('building')
    table(0,-2.2)
    # stair hut, water tower, plants, sign
    cube(brick,(5.6,4.4,3.4),(5,4.4,6.8),.06);cube(cap,(5.6,4.4,6.9),(5.5,4.9,.35),.06);cube(mat('#2f62d9',.4),(5.2,2.15,2.5),(2.1,.14,4.4),.04);ball(yel,(5.9,2.05,2.4),.12);ball(mat('#ffcf70',.3,emit=2),(5.2,1.8,5.5),.26)
    tag('stair hut');wt=noisy('#b77b4a','#96613a',1,.8,(5,5,.4));X,Y=-5.6,4.2
    for a in(-1.7,1.7):
        for b in(-1.7,1.7):cyl(dark,(X+a,Y+b,2.4),.15,5,0,v=12)
    for z in(1.6,3.4):
        for b in(-1.7,1.7):cyl(dark,(X,Y+b,z),.09,4.1,0,(0,.45*(1 if z<2 else -1)+math.pi/2,0),v=10)
    cube(dark,(X,Y,4.9),(4.6,4.6,.25),.04);cyl(wt,(X,Y,7.1),2.15,4.3,.05);[tor(dark,(X,Y,z),2.17,.07) for z in(5.6,7,8.4)];cyl(red,(X,Y,10),2.5,1.6,.03,r2=.12);tag('water tower')
    for x,y in((-8.2,-5.2),(8.2,-5.2),(8.4,.2)):cyl(mat('#e07a4a',.6),(x,y,.7),.5,1.2,.05,r2=.66);blob(blades,(x,y,1.75),.7,12);tag('plant %d %d'%(x,y))
    for x,y in((-8.9,-6.9),(8.9,-6.9)):cyl(dark,(x,y,3.4),.1,6.8,0,v=12);tag('pole %d'%x)
    for k,(p_,q_,g_,n_) in enumerate((((-8.9,-6.9,6.6),(-5.6,1.98,8.2),1,7),((8.9,-6.9,6.6),(7.4,2.12,6.25),1.1,6),((-3.38,4.2,8.2),(3.02,4.2,6.25),.8,5))):lights(p_,q_,g_,n_);[hook(z_) for z_ in(p_,q_)];tag('string %d'%k)
TX={'backyard':float(__import__('os').environ.get('TX',1.2)),'frat-house':1.2}.get(name,0)
# where the climb's string is tied on: a real thing to tie it to, with the cord wound round it
def cord(pts,r=.15):
    m=mat('#20232e',.42,coat=.35);cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    o=bpy.data.objects.new('t',cu);s.collection.objects.link(o);cu.materials.append(m)
def wind(x,y,z,r,turns=3,sq=0,cr=.15):
    # turns round a post (sq: a square one), then a knot in front. Returns the knot
    P=[];n=turns*28
    for i in range(n+1):
        a=i/28*math.tau-math.pi/2;c,q=math.cos(a),math.sin(a);k=r/max(abs(c),abs(q)) if sq else r;k=min(k,r*1.3);P.append((x+k*c,y+k*q,z+i/28*cr*1.8))
    cord(P,cr);z+=turns*cr*1.8;tail=(x,y-r-.06,z);ball(mat('#20232e',.42,coat=.35),tail,cr*1.45,(1.15,.9,1));cord([tail,(x-cr*1.3,y-r-.1,z-cr*2.2),(x-cr*1.5,y-r-.1,z-cr*4.4)],cr*.7);return tail
if name=='backyard':
    w_=noisy('#d3a870','#bf9058',1,.8,(4,4,.5));cube(w_,(TX,6.95,3.6),(.75,.75,7.2),.06);cube(white,(TX,6.95,7.3),(1.05,1.05,.25),.05);cube(w_,(9.2,6.95,3.5),(.6,.6,7),.05);tag('fence');KN=wind(TX,6.95,5.7,.53,3,1)
elif name=='frat-house' and __import__('os').environ.get('BAN'):KN=(0,0,0)
elif name=='frat-house':
    b_=noisy('#b5452f','#93372a',2.5);cube(b_,(TX,4.6,14.2),(1.7,1.5,3),.05);cube(white,(TX,4.6,15.75),(2.1,1.9,.35),.06);tag('house');KN=wind(TX,4.6,14.3,.98,3,1)
elif name=='tailgate':
    cyl(white,(*TP,8.6),.15,2.4,0,v=20);ball(yel,(*TP,9.95),.36);tag('tent');KN=wind(*TP,8.45,.27,5,0,.11)
elif name=='beach':
    # the lifeguards' flag mast: clear sky above it, so the cord never has to cross the palm
    M=(1.6,2.2);cyl(white,(*M,4.6),.17,9.2,0,v=20);ball(yel,(*M,9.4),.36)
    v=[];f=[]
    for i in range(13):
        u=i/12;a=.32*math.sin(u*5.2)*u;[v.append((M[0]+.16+u*2.5,M[1]+a,5.2+k*.75-.12*u)) for k in(0,1,2)]
        if i:j=i*3;f+=[(j-3,j,j+1,j-2),(j-2,j+1,j+2,j-1)]
    fl=[(q) for q in f]
    o=mesh(v,fl[0::2],yel,0,True);o.modifiers.new('s','SOLIDIFY').thickness=.05;o=mesh(v,fl[1::2],red,0,True);o.modifiers.new('s','SOLIDIFY').thickness=.05
    tag('mast');KN=wind(*M,7.75,.29,5,0,.11)
else:KN=(0,0,0)
tag('cord')
if __import__('os').environ.get('CHECK'):
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();G={}
    for o in s.collection.objects:
        if o.name not in TAGS:continue
        e=o.evaluated_get(dg);m=e.to_mesh()
        if not m or not len(m.polygons):continue
        k=G.setdefault(TAGS[o.name],([],[]));b=len(k[0]);k[0].extend(o.matrix_world@v.co for v in m.vertices);k[1].extend(tuple(b+i for i in p.vertices) for p in m.polygons)
    B={k:(BVHTree.FromPolygons(v,f),v,f) for k,(v,f) in G.items()};K=list(B)
    for k in K:v=B[k][1];print('BOX',name,k,*('%.1f..%.1f'%(min(q[i] for q in v),max(q[i] for q in v)) for i in range(3)))
    for i,a in enumerate(K):
        for b in K[i+1:]:
            h=B[a][0].overlap(B[b][0])
            if h:c=[B[a][1][q] for x,_ in h for q in B[a][2][x]];print('HIT',name,a,'x',b,len(h),'around',tuple(round(sum(q[i] for q in c)/len(c),1) for i in range(3)))
    sys.exit()
L=[o for o in s.collection.objects if o.type=='LIGHT']
def sun(e,c,rot,ang=.05):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=ang;o=bpy.data.objects.new('s',l);s.collection.objects.link(o);o.rotation_euler=rot
for o in L:bpy.data.objects.remove(o)
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND')
if night:
    sun(1.1,(.6,.7,1),(.7,-.5,.2),.2);bg.inputs[0].default_value=(.28,.36,.85,1);bg.inputs[1].default_value=.75
    l=bpy.data.lights.new('p','POINT');l.energy=900;l.color=(1,.72,.38);l.shadow_soft_size=1.5;o=bpy.data.objects.new('p',l);s.collection.objects.link(o);o.location=(0,-3,8.5)
else:
    c=(1,.86,.66) if name=='beach' else (1,.94,.82);sun(3.3,c,(.72,-.42,.1));bg.inputs[0].default_value=(.72,.85,1,1) if name!='beach' else (.9,.8,.95,1);bg.inputs[1].default_value=.75
c=s.camera;look={'backyard':(0,0,2.2),'frat-house':(0,.4,4.4),'tailgate':(0,.2,3.7),'beach':(.2,0,3.1),'rooftop':(0,0,0)}[name];d=Vector((13,-46,31));c.location=Vector(look)+d*1.35;c.data.type='ORTHO';c.data.ortho_scale=31;c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
if __import__('os').environ.get('BAN'):
    s.render.resolution_x=W;s.render.resolution_y=W*302//1100;c.data.type='PERSP';c.data.lens=36;c.location=(-9,-25,3.4);c.rotation_euler=(Vector((-7.4,0,10.1))-c.location).to_track_quat('-Z','Y').to_euler();s.render.filepath='/tmp/m/r2/pl/ban.png'
    for o in [o for o in s.collection.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
    bg.inputs[0].default_value=(.22,.32,.9,1);bg.inputs[1].default_value=.42;sun(.9,(.55,.68,1),(.8,-.7,0),.1)
    for m in gl,:
        P=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');P.inputs['Emission Color'].default_value=hexc('#ffb52e');P.inputs['Emission Strength'].default_value=1.15;P.inputs['Base Color'].default_value=hexc('#5a3000');P.inputs['Roughness'].default_value=.9
    for x in(-5.9,-3.2,0,3.2,5.9):
        l=bpy.data.lights.new('p','POINT');l.energy=48;l.color=(1,.66,.3);l.shadow_soft_size=.4;o=bpy.data.objects.new('p',l);s.collection.objects.link(o);o.location=(x,2.5,7.6)
    l=bpy.data.lights.new('p','SPOT');l.energy=5200;l.color=(1,.8,.5);l.spot_size=1.25;l.spot_blend=.6;l.shadow_soft_size=1.2;o=bpy.data.objects.new('p',l);s.collection.objects.link(o);o.location=(-3,-10,2);o.rotation_euler=(Vector((0,1,11.3))-o.location).to_track_quat('-Z','Y').to_euler()
    PX=(-8.6,-4.4,0,4.4,8.6)
    for a_,b_ in zip(PX,PX[1:]):lights((a_,.5,9.35),(b_,.5,9.35),.62,4,2.6)
    dk=[mat('#1c2f7d',.9),mat('#22398f',.9)]
    for x,y,z,r in((-13,16,8,5),(-20,15,5,6),(-28,16,8,7),(-37,15,5,7),(-46,17,8,8)):blob(dk,(x,y,z),r,22)
    bpy.ops.render.render(write_still=True);sys.exit()
V=__import__('os').environ.get('VIEW')
if V:
    for q in V.split(';'):
        nm,dv,lk,sc=q.split(':');dv=Vector(tuple(map(float,dv.split(','))));lk=Vector(tuple(map(float,lk.split(','))));c.location=lk+dv.normalized()*60;c.data.ortho_scale=float(sc);c.rotation_euler=(-dv).to_track_quat('-Z','Y').to_euler();s.render.filepath=f'/tmp/m/r2/plv/{name}-{nm}.png';bpy.ops.render.render(write_still=True)
    sys.exit()
s.render.filepath=f'/tmp/m/r2/pl/{name}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
from bpy_extras.object_utils import world_to_camera_view as wc
bpy.context.view_layer.update();k=wc(s,c,Vector(KN));im=Image.open(s.render.filepath);B=im.getchannel('A').point(lambda v:255*(v>20)).getbbox();im.crop(B).save(s.render.filepath);print('KNOT',name,round(k.x*W-B[0],1),round((1-k.y)*W-B[1],1),'of',B[2]-B[0],B[3]-B[1])
