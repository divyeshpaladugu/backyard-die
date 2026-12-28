# The ten card stickers, modelled the way the Shop's flamingo is. One camera, one light, one die, one vinyl.
import sys,struct,json
sys.path.insert(0,'/tmp/m/r2')
from kit import *
import bmesh,numpy as np
from mathutils import Matrix,Quaternion
RED='#e02a1a';BLUE='#1f62e0';YEL='#ffd21e';WHITE='#fffaf0';INK='#1b1a26';STEEL='#c9ced6'
def vin(c,r=.24):return mat(c,r,coat=.6)
def steel():return mat(STEEL,.2,1)
def setup(w=1000,h=1160,samples=48):
    s=reset();s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=samples
    c=s.camera.data;c.type='ORTHO';c.ortho_scale=4.9;world(s);return s
def world(s):
    # a studio to reflect: bright panels left and right, darker between, so steel reads as steel
    nt=s.world.node_tree;bg=next(n for n in nt.nodes if n.type=='BACKGROUND');out=next(n for n in nt.nodes if n.type=='OUTPUT_WORLD')
    c=nt.nodes.new('ShaderNodeTexCoord');x=nt.nodes.new('ShaderNodeSeparateXYZ');rp=nt.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements
    P=[(0,.35),(.14,.3),(.2,1.5),(.34,1.5),(.42,.35),(.6,.22),(.74,.5),(.8,1.25),(.88,1.1),(.95,.3)]
    e[0].position=0;e[0].color=(.35,.38,.45,1);e[1].position=P[-1][0];e[1].color=(.3,.33,.4,1)
    for p,v in P[1:-1]:q=e.new(p);q.color=(v*.97,v*.98,v,1)
    m=nt.nodes.new('ShaderNodeMath');m.operation='MULTIPLY_ADD';m.inputs[1].default_value=.5;m.inputs[2].default_value=.5
    b2=nt.nodes.new('ShaderNodeBackground');lp=nt.nodes.new('ShaderNodeLightPath');mx=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(c.outputs['Generated'],x.inputs[0]);nt.links.new(x.outputs[0],m.inputs[0]);nt.links.new(m.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],b2.inputs[0])
    nt.links.new(lp.outputs['Is Glossy Ray'],mx.inputs[0]);nt.links.new(bg.outputs[0],mx.inputs[1]);nt.links.new(b2.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0])
# which way up: (top, front, side) from the same cube, always a possible die
TURN={'a':(0,0,0),'b':(math.pi/2,0,0),'c':(0,math.pi/2,0),'d':(math.pi,0,math.pi/2),'e':(-math.pi/2,0,math.pi/2),'f':(math.pi/2,math.pi/2,0)}
def D(l=(0,0,0),r=(.12,.0,.62),t='a',s=1.2,m=None,pm=None):
    g=die(m or vin('#fffdf8',.2),pm or mat(INK,.35),(0,0,0),(0,0,0),1,bev=.15)
    M=Matrix.Translation(l)@Euler_(r).to_4x4()@Euler_(TURN[t]).to_4x4()@Matrix.Scale(s,4);g.matrix_world=M;return g
def Euler_(r):
    from mathutils import Euler;return Euler(r).to_matrix()
def lathe2(p,m,l=(0,0,0),n=128):
    q=[p[0]]
    for i in range(1,len(p)-1):
        a,b,c=(Vector(x) for x in p[i-1:i+2]);e=.018
        q+=[tuple(b+(a-b).normalized()*min(e,(a-b).length*.4)),tuple(b),tuple(b+(c-b).normalized()*min(e,(c-b).length*.4))]
    q.append(p[-1]);return lathe(q,m,l,n)
def smooth(P,n=10,closed=True):
    out=[];k=len(P)
    for i in range(k if closed else k-1):
        p=[Vector(P[(i+j)%k][:2]) for j in(-1,0,1,2)] if closed else [Vector(P[max(0,min(k-1,i+j))][:2]) for j in(-1,0,1,2)]
        sharp=[len(P[(i+j)%k])>2 for j in(0,1)]
        m0=(p[2]-p[0])*.5;m1=(p[3]-p[1])*.5
        if sharp[0]:m0=(p[2]-p[1])*.5
        if sharp[1]:m1=(p[2]-p[1])*.5
        for a in range(n):
            t=a/n;h=(2*t**3-3*t*t+1,t**3-2*t*t+t,-2*t**3+3*t*t,t**3-t*t);out.append(tuple(h[0]*p[1]+h[1]*m0+h[2]*p[2]+h[3]*m1))
    return out
def puff(pts,h,m,l=(0,0,0),vox=.035,it=14,rot=(math.pi/2,0,0)):
    o=ext(pts,h,m,0);o.rotation_euler=rot;o.location=l
    a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=vox;a.use_smooth_shade=True
    b=o.modifiers.new('s','SMOOTH');b.iterations=it;b.factor=.6;return o
def tube(P,R,m,cyc=False,res=12):
    c=bpy.data.curves.new('n','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=res;c.resolution_u=16;c.use_fill_caps=True;sp=c.splines.new('BEZIER');sp.bezier_points.add(len(P)-1);sp.use_cyclic_u=cyc
    for q,v,r in zip(sp.bezier_points,P,R if hasattr(R,'__len__') else [R]*len(P)):q.co=v;q.handle_left_type=q.handle_right_type='AUTO';q.radius=r
    o=bpy.data.objects.new('n',c);bpy.context.scene.collection.objects.link(o);c.materials.append(m);return o
def join(objs,m,vox=.04,it=8):
    bpy.context.view_layer.update();bpy.ops.object.select_all(action='DESELECT')
    for o in objs:o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0];bpy.ops.object.convert(target='MESH');bpy.ops.object.join();o=bpy.context.object
    o.data.materials.clear();o.data.materials.append(m)
    a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=vox;a.use_smooth_shade=True;b=o.modifiers.new('s','SMOOTH');b.iterations=it;b.factor=.5;return o
def lift(z=0,x=0):
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        if o.type in('MESH','CURVE','EMPTY') and not o.parent:o.location.z+=z;o.location.x+=x
def tongues(T,core,m,it=9):
    """flames: fat at the root, thin at the tip, all melted into one piece"""
    L=[ball(m,c,1,q) for c,q in core]
    for x,z,y,h,lean,w in T:L.append(tube([(x*.86,y,z-.12),(x-lean*.5,y,z+h*.38),(x+lean*.25,y,z+h*.72),(x+lean,y,z+h)],[w*.9,w,w*.46,.012],m));L.append(ball(m,(x*.86,y,z-.12),w*1.0))
    return join(L,m,.03,it)
def fireball():
    # flying down to the left, flames streaming off behind. The die is in front, nothing covers it
    Rr=vin('#f5290f');O=vin('#ff8208');Y=vin('#ffd21e')
    L=[tongues([(-.95,.0,.5,1.35,-.3,.36),(-.52,.5,.6,1.75,-.16,.42),(.1,.6,.65,2.0,.1,.48),(.68,.45,.6,1.65,.26,.42),(1.02,-.05,.5,1.2,.3,.34)],[((0,.45,0),(1.22,.5,1.12))],Rr,12),
       tongues([(-.6,.35,.05,1.1,-.16,.3),(-.05,.55,.1,1.5,.1,.36),(.55,.35,.05,1.05,.18,.3)],[((0,.05,.05),(1.03,.42,.96))],O,12),
       tongues([(-.32,.5,-.3,.75,-.08,.22),(.2,.55,-.3,.95,.1,.24)],[((0,-.25,.1),(.86,.3,.8))],Y,12)]
    grp(L,(-.42,.6,-.85),(0,.46,0),1.06)
    D((-.5,-.6,-.95),(.12,-.06,.62),t='a')
def pots():
    S=steel();R=1.28;z0=-1.75;H=1.7
    lathe2([(0,z0),(R-.12,z0),(R-.03,z0+.04),(R,z0+.14),(R,z0+H),(R+.07,z0+H+.03),(R+.07,z0+H+.09),(R-.03,z0+H+.09),(R-.05,z0+H-.3),(0,z0+H-.3)],S)
    W=vin('#2aa0f5',.08);w=cyl(W,(0,0,z0+H-.1),R-.05,.08,0)
    for s in(-1,1):tube([(s*(R-.04),0,-.35),(s*(R+.36),0,-.3),(s*(R+.36),0,-.75),(s*(R-.04),0,-.7)],.085,S)
    # splash: a crown of water around the die, and drops
    L=[tor(W,(0,0,z0+H-.05),.86,.12)]
    for i in range(9):
        a=i/9*math.tau+.2;h=.5+.28*((i*5)%3)/2;r=.86;L.append(tube([(r*math.cos(a),r*math.sin(a),z0+H-.1),((r+.1)*math.cos(a),(r+.1)*math.sin(a),z0+H+h*.5),((r+.3)*math.cos(a),(r+.3)*math.sin(a),z0+H+h)],[.19,.12,.1],W));L.append(ball(W,((r+.32)*math.cos(a),(r+.32)*math.sin(a),z0+H+h+.03),.13))
    join(L,W,.035,6)
    for x,z,r in((-1.28,.98,.13),(1.32,.92,.15),(-.98,1.42,.09),(1.02,1.4,.1)):ball(W,(x,-.2,z),r,(1,1,1.25))
    D((0,0,.74),(.2,.18,.6),'c')
def drop():
    a=vin(RED);w=vin(WHITE);n=8;C=(0,0,.55);R=1.45;hgt=1.25
    for g in range(n):
        v=[];f=[];U=12;T=14
        for i in range(U+1):
            u=i/U;th=(g+u)/n*math.tau+.2
            for j in range(T+1):
                t=j/T;ph=t*math.pi/2;bul=1+.09*math.sin(u*math.pi)*math.sin(ph);dz=-.0+.16*math.sin(u*math.pi)*t**6
                r=R*math.sin(ph)*bul;v.append((C[0]+r*math.cos(th),C[1]+r*math.sin(th),C[2]+hgt*math.cos(ph)*bul+dz))
        for i in range(U):
            for j in range(T):p=i*(T+1)+j;f.append((p,p+1,p+T+2,p+T+1))
        o=mesh(v,f,a if g%2 else w,0,True);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.07
    ball(a,(0,0,C[2]+hgt+.03),.12)
    top=(0,0,-.62);k=vin(WHITE)
    for g in range(n):
        th=g/n*math.tau+.2;x,y=R*math.cos(th),R*math.sin(th);tube([(x,y,C[2]+.02),(x*.6,y*.6,C[2]-.55),(x*.09,y*.09,-.74)],.035,k,res=4)
    tor(vin(YEL),(0,0,-.74),.17,.07);ball(k,(0,0,-.74),.15)
    D((0,0,-1.47),(.12,0,.62),'c')
def ghost():
    m=vin('#cdf5ee',.3);n=160;k=46;v=[];f=[];s=.68
    for j in range(k):
        t=j/(k-1)
        for i in range(n):
            a=i/n*math.tau;c,q=math.cos(a),math.sin(a);p=5.;rr=1/((abs(c)**p+abs(q)**p)**(1/p))
            if t<.3:u=t/.3;r=s*(1-(1-u)**3.2)**(1/3.2) if u<1 else s;z=.95-.26*(1-(1-u**3.2)**(1/3.2)) if u<1 else .69;r=s*u**.8 if False else s*u;edge=.24;z=.95-edge*(1-math.sqrt(max(0,1-max(0,(u-(1-edge/s))/(edge/s))**2)))
            else:
                u=(t-.3)/.7;z=.71-u*2.15;fl=max(0,(u-.42)/.58);r=s*(1+.62*fl**1.6);r+=fl**1.3*.13*math.sin(a*7+.6);z+=-.0+fl**4*.16*math.sin(a*7+2.2)
            v.append((r*rr*c,r*rr*q,z))
    for j in range(k-1):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple(range(n)));o=mesh(v,f,m,0,True);b=o.modifiers.new('s','SOLIDIFY');b.thickness=.05
    pm=mat(INK,.35);L=[o]
    for x in(-.26,.26):L.append(ball(pm,(x,-s-.005,.28),1,(.105,.035,.15)))
    for u in(-.27,0,.27):L.append(ball(pm,(-s-.005,u,.24+u),1,(.035,.105,.105)))
    L.append(ball(pm,(0,0,.955),1,(.12,.12,.035)))
    grp(L,(.12,0,.36),(.05,.1,.5),1.3)
def zigzag():
    b=[(.15,2.2,1),(1.42,2.2,1),(.72,.98,1),(1.5,.98,1),(.1,-1.0,1),(.38,.22,1),(-.52,.22,1)]
    puff(smooth(b,8),.8,vin(YEL),(-.42,.55,-.2),it=30)
    D((-.42,-.35,-1.25),(.15,-.12,.62),'b')
def slowmo():
    g=vin('#54cf2a');bd=[tube([(-1.02,0,.0),(-1.05,0,-.62),(-.85,0,-1.22),(-.1,0,-1.4),(.8,0,-1.4),(1.75,0,-1.5)],[.36,.34,.4,.4,.34,.06],g),ball(g,(-1.06,0,.22),.46,(1.05,.95,1))]
    for y in(-.24,.24):bd.append(tube([(-1.08+y*.6,0,.5),(-1.12+y*1.2,0,.9),(-1.12+y*1.6,-.05,1.2)],.095,g))
    join(bd,g,.035,6);w=vin(WHITE,.15);k=mat(INK,.25)
    for y in(-.4,.4):ball(w,(-1.12+y,-.05,1.36),.27);ball(k,(-1.17+y,-.25,1.36),.13)
    D((.34,-.05,-.5),(.12,.12,.62),'d')
    lift(-.22,.1)
def hands():
    r=vin(RED,.34);d=mat('#a3140c',.5)
    P=[(-.55,-1.35),(.42,-1.35),(.5,-.7),(.72,-.35),(.76,.2),(.62,.42),(.1,.5),(.08,1.55),(-.1,1.82),(-.34,1.82),(-.52,1.55),(-.52,.35),(-.62,.05),(-.95,.42),(-1.2,.38),(-1.22,.1),(-.95,-.35),(-.62,-.72)]
    for s in(1,-1):
        L=[puff(smooth([(p[0]*s,p[1]) for p in P][::s],8),.5,r,it=10,vox=.03)]
        for z in(.17,-.08,-.33):L.append(tube([(.6*s,-.25,z),(.36*s,-.29,z+.02),(.1*s,-.27,z)],.028,d,res=4))
        L.append(tube([(.06*s,-.29,.42),(.0*s,-.31,-.1),(.06*s,-.29,-.5)],.028,d,res=4))
        L.append(tube([(-.42*s,-.27,-1.02),(0,-.28,-1.03),(.34*s,-.27,-1.02)],.045,vin(WHITE),res=6))
        # thumbs point in, toward the die
        grp(L,(s*.96,.1,.12),(0,.13*s,0),.82)
    D((0,-.6,-.78),(.12,.08,.62),'f')
    lift(-.24)
def guy(pose,scale,loc,rot):
    b=open('/tmp/m/r2/site/rig/mullet.bin','rb').read();h=struct.unpack('<I',b[:4])[0];K=json.loads(b[4:4+h]);N=K['v'];o=4+h
    def t(ty,c):
        nonlocal o;a=np.frombuffer(b,ty,c,o);o+=a.nbytes;return a
    pos=t('<f4',N*3).reshape(-1,3).astype(float);t('i1',N*4);t('u1',N*4);si=t('u1',N*4).reshape(-1,4);sw=t('u1',N*4).reshape(-1,4)/255.;uv=t('<u2',N*2).reshape(-1,2)/65535.;ix=t('<u2',K['i']).reshape(-1,3)
    PAR=lambda x:{'hips':'root','spine':'hips','chest':'spine','neck':'chest','head':'neck'}.get(x) or ('chest' if x[:-2]=='upperarm' else 'hips' if x[:-2]=='thigh' else {'forearm':'upperarm','hand':'forearm','shin':'thigh','foot':'shin'}[x[:-2]]+x[-2:])
    G={'root':Matrix.Identity(4)};W=np.zeros((len(K['bones']),4,4));W[0]=np.eye(4)
    for i,x in enumerate(K['bones']):
        if x=='root':continue
        a,e=(Vector(q) for q in K['rest'][x]);p=G[PAR(x)];d0=(e-a).normalized();R=p.to_3x3()
        if x in pose:
            tw=pose[x][3] if len(pose[x])>3 else 0;d=Vector(pose[x][:3]).normalized();cur=R@d0;R=cur.rotation_difference(d).to_matrix()@R;R=Quaternion(d,tw).to_matrix()@R
        A=p@a;G[x]=Matrix.Translation(A)@R.to_4x4()@Matrix.Translation(-a);W[i]=np.array(G[x])
    ph=np.c_[pos,np.ones(N)];sw=sw/sw.sum(1,keepdims=True);out=np.einsum('nk,nkij,nj->ni',sw,W[si],ph)[:,:3]
    m=mat('#ffffff',.42,coat=.35);nt=m.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load('/tmp/m/r2/site/tex/mullet-classic.jpg');nt.links.new(im.outputs[0],bs.inputs['Base Color'])
    d=bpy.data.meshes.new('g');d.from_pydata([(x,-z,y) for x,y,z in out],[],[tuple(int(q) for q in f) for f in ix]);u=d.uv_layers.new();
    li=np.array([l.vertex_index for l in d.loops]);uu=uv[li];u.data.foreach_set('uv',uu.ravel());d.materials.append(m)
    ob=bpy.data.objects.new('g',d);bpy.context.scene.collection.objects.link(ob);d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    from mathutils import Euler
    ob.matrix_world=Matrix.Translation(loc)@Euler(rot).to_matrix().to_4x4()@Matrix.Scale(scale,4);bb={x:ob.matrix_world@Vector((lambda q:(q[0],-q[2],q[1]))(G[x]@Vector(K['rest'][x][1]))) for x in G};return ob,bb
def dive():
    # flying to the upper right. Guy's own axes: x side, y up, z toward his front
    P={'hips':(.72,.69,0),'spine':(.74,.68,0),'chest':(.76,.65,.05),'neck':(.74,.66,.15),'head':(.5,.83,.25),
     'upperarm.L':(.74,.66,.15),'forearm.L':(.7,.7,.12),'hand.L':(.66,.74,.1),'upperarm.R':(-.55,-.5,.65),'forearm.R':(-.75,-.1,.65),'hand.R':(-.8,.1,.55),
     'thigh.L':(-.8,-.6,.1),'shin.L':(-.93,-.35,-.15),'foot.L':(-.6,-.8,.05),'thigh.R':(-.6,-.8,.35),'shin.R':(-.95,-.28,-.25),'foot.R':(-.8,-.6,.2)}
    ob,b=guy(P,1.62,(0,0,0),(0,0,0));bpy.context.view_layer.update()
    c=sum((ob.matrix_world@Vector(q) for q in ob.bound_box),Vector())/8;ob.location-=c+Vector((.3,0,.42));bpy.context.view_layer.update()
    h=b['hand.L']-c-Vector((.3,0,.42));print('hand',h);D(h+Vector((.3,.1,.42)),(.2,.15,.62),'c',1.0)
    lift(-.12,-.13)
def tramp():
    y=vin(YEL);bl=vin(BLUE,.35);S=steel();z=-1.05;R=1.36;n=8
    for g in range(n):
        P=[];Q=[]
        for i in range(9):
            u=i/8;a=(g+.004+u*.992)/n*math.tau;P.append((R*math.cos(a),R*math.sin(a),z));Q.append(.235*(.86+.14*math.sin(u*math.pi)**.5))
        tube(P,Q,y)
    tor(mat('#d99a00',.4),(0,0,z),R,.17)
    lathe2([(0,z-.12),(.5,z-.09),(1.0,z-.01),(1.25,z+.02)],bl)
    for g in range(6):
        a=(g+.5)/6*math.tau;x,q=R*math.cos(a),R*math.sin(a);cyl(S,(x,q,z-.5),.07,.8,0);cyl(mat(INK,.5),(x,q,z-.9),.11,.16,.04)
    for i,(x,h) in enumerate(((1.62,.75),(1.42,.28),(1.12,-.2),(.7,-.62))):ball(vin(WHITE),(x,-.1,h),.09+.02*i)
    D((0,0,.95),(.12,.14,.62),'d')
    lift(.14)
def lids():
    r=vin(RED);S=steel();X=-.32;z=-2.0;H=2.0
    pr=[(0,0),(.68,0),(.71,.04),(.76,.5),(.80,.5),(.84,.95),(.80,.99),(.89,1.45),(.93,1.47),(1.0,H-.06)]
    lathe2([(a,z+b) for a,b in pr],r,(X,0,0));tor(vin(WHITE),(X,0,z+H-.06),1.0,.07)
    lathe2([(1.16,z+H-.02),(1.2,z+H+.03),(1.14,z+H+.09),(1.03,z+H+.12),(.98,z+H+.24),(.8,z+H+.4),(.5,z+H+.52),(0,z+H+.57)],S,(X,0,0))
    k=mat(INK,.2,coat=.6);cyl(k,(X,0,z+H+.62),.13,.16,.02);ball(k,(X,0,z+H+.78),.27,(1,1,.62))
    D((.98,-.3,1.02),(.3,.35,.5),'c')
    lift(-.13,-.1)
A=dict(fireball=fireball,pots=pots,drop=drop,ghost=ghost,zigzag=zigzag,slowmo=slowmo,hands=hands,dive=dive,tramp=tramp,lids=lids)
if __name__=='__main__':
    q=int(sys.argv[1])
    for k in sys.argv[2:]:
        s=setup(1000*q//100,1160*q//100,16 if q<60 else 56);s.render.threads_mode='FIXED';s.render.threads=2 if q<60 else 4
        A[k]();s.render.filepath=f'/tmp/m/r2/s3d/{k}.png';bpy.ops.render.render(write_still=True)
