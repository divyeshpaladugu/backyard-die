FONT=None
def bed(x,y,r,tw):
    g=[cube(white,(0,0,.75),(2.1,3.4,.22),.08),cube(white,(0,1.95,1.35),(2.1,.22,1.7),.08,(-.6,0,0)),cube(tw,(0,-.1,.9),(1.7,3.2,.1),.04),cube(tw,(0,1.85,1.42),(1.7,.12,1.5),.04,(-.6,0,0))]+[cyl(white,(a,b,.35),.09,.7,0,v=12) for a in(-.9,.9) for b in(-1.4,1.4)];grp(g,(x,y,.2),(0,0,r))
def text(t,l,size,m,r=(0,0,0),d=.03):
    cv=bpy.data.curves.new('t','FONT');cv.body=t;cv.font=FONT;cv.size=size;cv.align_x='CENTER';cv.align_y='CENTER';cv.extrude=d;o=bpy.data.objects.new('t',cv);s.collection.objects.link(o);o.location=l;o.rotation_euler=r;o.data.materials.append(m);return o
def tubep(P,prof,m,th=0,n0=None,close=False,a=0,b=None):   # a shape pulled along a path
    N=len(P)-1;b=N if b is None else b;v=[];f=[];K=len(prof)
    for k in range(a,b+1):
        t=(P[min(N,k+1)]-P[max(0,k-1)]).normalized();n_=Vector((0,0,1));sd=t.cross(n_).normalized();n_=sd.cross(t).normalized()
        for g,h in prof:v.append(tuple(P[k]+sd*g+n_*h))
    for k in range(b-a):
        for j in range(K-1):f.append((k*K+j,k*K+j+1,(k+1)*K+j+1,(k+1)*K+j))
    o=mesh(v,f,m,0,True)
    if th:q=o.modifiers.new('s','SOLIDIFY');q.thickness=th;q.offset=0
    return o
def smooth(pts,n=40,k=9):
    a=np.array(pts,float);t=np.linspace(0,len(a)-1,n*(len(a)-1)+1);q=np.stack([np.interp(t,range(len(a)),a[:,i]) for i in range(3)],1);w_=n*k//18;ke=np.exp(-.5*(np.arange(-2*w_,2*w_+1)/w_)**2);ke/=ke.sum();r=2*w_
    pd=np.concatenate([2*q[:1]-q[r:0:-1],q,2*q[-1:]-q[-2:-r-2:-1]]);return [Vector(x) for x in np.stack([np.convolve(pd[:,j],ke,'valid') for j in range(3)],1)]
flow=mat('#a9ecff',.1,emit=.12)
def runwater(base='#2fb0ea',a=1.9,l=.8,k=.6):   # needs a uv map: across, along, in units
    m=mat(base,.12);n=m.node_tree;L=n.links.new;P=P_(m);uv=node(n,'UVMap');mp=node(n,'Mapping');mp.inputs['Scale'].default_value=(a,l,1);L(uv.outputs[0],mp.inputs[0])
    nz=node(n,'TexNoise');nz.inputs['Scale'].default_value=1.1;L(mp.outputs[0],nz.inputs['Vector']);sc=node(n,'VectorMath');sc.operation='SCALE';sc.inputs[3].default_value=.8;L(nz.outputs['Color'],sc.inputs[0]);ad=node(n,'VectorMath');L(mp.outputs[0],ad.inputs[0]);L(sc.outputs[0],ad.inputs[1])
    vo=node(n,'TexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=1.0;L(ad.outputs[0],vo.inputs['Vector']);vr=node(n,'MapRange');vr.inputs['From Min'].default_value=0;vr.inputs['From Max'].default_value=.07;vr.inputs['To Min'].default_value=k;vr.inputs['To Max'].default_value=0;L(vo.outputs[0],vr.inputs[0])
    mx=node(n,'Mix');mx.data_type='RGBA';L(vr.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=hexc(base);mx.inputs[7].default_value=hexc('#d8f8ff');L(mx.outputs[2],P.inputs['Base Color']);return m
def runmesh(P,prof,m,th=0):   # like tubep, with a uv map that follows the water
    o=tubep(P,prof,m,th);K=len(prof);S=[0.]
    for a,b in zip(P,P[1:]):S.append(S[-1]+(b-a).length)
    W=[0.]
    for a,b in zip(prof,prof[1:]):W.append(W[-1]+math.dist(a,b))
    u=o.data.uv_layers.new()
    for q in o.data.loops:i=q.vertex_index;u.data[q.index].uv=(W[i%K],S[i//K])
    return o
def wmat():
    m=mat('#8fe0fb',.1);n=m.node_tree;P=P_(m);tc=node(n,'NewGeometry');nz=node(n,'TexNoise');nz.inputs['Scale'].default_value=2.2;mp=node(n,'Mapping');mp.inputs['Scale'].default_value=(1.4,1.4,.35);n.links.new(tc.outputs['Position'],mp.inputs[0]);n.links.new(mp.outputs[0],nz.inputs['Vector']);r=node(n,'ValToRGB');r.color_ramp.elements[0].position=.46;r.color_ramp.elements[0].color=hexc('#4cc4ee');r.color_ramp.elements[1].position=.56;r.color_ramp.elements[1].color=hexc('#e6faff');n.links.new(nz.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],P.inputs['Base Color']);n.links.new(r.outputs[0],P.inputs['Emission Color']);P.inputs['Emission Strength'].default_value=.12;return m
def splash(x,y,rx,ry,n=60,big=.42):
    for i in range(n):
        a=R.uniform(0,math.tau);q=R.uniform(.55,1.05);r=R.uniform(.3,1)*big;ball(foam,(x+rx*q*math.cos(a),y+ry*q*math.sin(a),WZ+.04),r,(1,1,R.uniform(.45,.8)))
def stream(P,q0,q1,m):   # one arm of water, thick at the start, thin at the end
    v=[];f=[];N=len(P)-1
    for k,p in enumerate(P):
        u=k/N;q=q0+(q1-q0)*u;d=(P[min(N,k+1)]-P[max(0,k-1)]).normalized();sd=d.cross(Vector((0,0,1)));sd=sd.normalized() if sd.length>.01 else Vector((1,0,0));up_=sd.cross(d)
        for b in range(12):b=b/12*math.tau;v.append(tuple(p+(sd*math.cos(b)+up_*math.sin(b))*q))
    for k in range(N):
        for b in range(12):f.append((k*12+b,k*12+(b+1)%12,(k+1)*12+(b+1)%12,(k+1)*12+b))
    o=mesh(v,f,m,0,True);ball(m,tuple(P[-1]),q1*1.02);return o
def crown(x,y,z,r,h,n,m,q=.2,out=.8):   # water thrown up in a ring
    for i in range(n):
        a=i/n*math.tau+.15;H=h*R.uniform(.7,1.15);L=out*R.uniform(.8,1.2);P=[Vector((x+(r+L*u*u)*math.cos(a),y+(r+L*u*u)*math.sin(a),z+H*(1.9*u-.95*u*u))) for u in np.linspace(0,1,12)]
        stream(P,q,q*.28,m if i%4 else foam);e=P[-1];d=Vector((math.cos(a),math.sin(a),0));ball(foam if i%2 else m,tuple(e+d*.12+Vector((0,0,.3*h/2))),q*.55);ball(foam,tuple(e+d*.32+Vector((0,0,.05))),q*.38)
def slidetower(tx,ty,zt=5.4,K=.85):
    n0=set(s.collection.objects);TX,TY=tx,ty;tx=ty=0
    for a in(-1.05,1.05):
        for b in(-.95,.95):cyl(white,(tx+a,ty+b,(zt+2.6)/2),.12,zt+2.6,0,v=16)
    for z in(1.8,3.6):
        for b in(-.95,.95):cube(white,(tx,ty+b,z),(2.1,.09,.12),.03)
    cube(yel,(tx,ty,zt),(2.7,2.5,.24),.08)
    ZC=zt+2.35   # canopy: a peaked roof with a scalloped edge
    v=[(-1.7,-1.6,0),(1.7,-1.6,0),(1.7,1.6,0),(-1.7,1.6,0),(0,0,1.35)];o=mesh([(tx+a,ty+b,ZC+c_) for a,b,c_ in v],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],red);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.1
    ball(yel,(tx,ty,ZC+1.4),.2)
    for i in range(6):
        a=-1.7+3.4*(i+.5)/6;m_=white if i%2 else red
        for b in(-1.62,1.62):cyl(m_,(tx+a,ty+b,ZC),.3,.09,.02,(math.pi/2,0,0),v=28)
        for b in(-1.72,1.72):cyl(m_,(tx+b,ty+a*.94,ZC),.28,.09,.02,(0,math.pi/2,0),v=28)
    for i in range(9):cube(white,(tx+1.7,ty-1.0+.0*i,.5+i*.55),(.8,.14,.08),.02)
    for b in(-.38,.38):cyl(blue,(tx+1.7+b,ty-1.0,2.7),.06,5.6,0,v=12)
    P=smooth([(tx-.4,ty-.1,zt+.35),(tx-1.6,ty-.3,zt+.2),(tx-3.0,ty-1.2,zt-.55),(tx-3.4,ty-3.2,zt-1.6),(tx-1.9,ty-4.6,zt-2.6),(tx-.4,ty-5.9,zt-3.5),(tx-.7,ty-7.6,zt-4.5),(tx-1.9,ty-8.7,zt-5.35),(tx-2.9,ty-9.1,zt-6.02)])
    Q=.98;arc=lambda q,e:[(q*math.sin(a),-q*.78*math.cos(a)+.78) for a in np.linspace(-e,e,21)]
    tubep(P,arc(Q,1.5),red,.13)
    for g in(-1,1):tubep(P,[(g*Q+.12*math.cos(a),.74+.12*math.sin(a)) for a in np.linspace(0,math.tau,11)],white)
    runmesh(P,[(a,.2+abs(a)**2*.16) for a in np.linspace(-.8,.8,13)],runwater(),.05)
    for k in range(30,len(P)-20,36):tubep(P,arc(Q+.1,1.52),yel,.12,a=k,b=k+5)
    for k in(105,175,235):
        p=P[k];cyl(white,(p.x,p.y,(p.z-.7)/2),.14,p.z+.7,0,v=16);o=ripple(.2,.2,.09);o.location=(p.x,p.y,WZ/K+.01)
    e=P[-1];grp([o for o in s.collection.objects if o not in n0 and not o.parent],(TX,TY,0),(0,0,0),K)
    ex,ey=TX+(e.x-.35)*K,TY+(e.y-.1)*K
    fx,fy=TX+(e.x-.5)*K,TY+(e.y-.12)*K
    for i in range(110):q=R.uniform(0,math.tau);r=math.sqrt(R.random());ball(foam,(fx+.8*r*math.cos(q),fy+.8*r*math.sin(q),WZ),R.uniform(.08,.17)*(1.2-.5*r),(1,1,.45))
    o=ripple(1.12,1.12,.06);o.location=(fx,fy,WZ)
def highdive(x,y,z=1.75):
    n0=set(s.collection.objects);XX,YY=x,y;x=y=0
    for a in(-.7,.7):
        for b in(-.6,1.0):cyl(white,(x+a,y+b,z/2),.13,z,0,v=16)
    for i in range(3):cube(yel,(x,y+1.05,.35+i*.5),(1.3,.1,.12),.03)
    cube(white,(x,y+.3,z),(1.9,2.2,.24),.07);cube(blue,(x,y-3.0,z+.16),(1.45,6.4,.18),.06)
    for a in(-.85,.85):cyl(steel,(x+a,y+.2,z+.95),.07,1.9,0,(math.pi/2,0,0),v=12);[cyl(steel,(x+a,y+b,z+.5),.07,.95,0,v=12) for b in(-.7,1.1)]
    die(white,ink,(x,y-5.15,z+.92),(.0,.0,.4),1.3)
    grp([o for o in s.collection.objects if o not in n0 and not o.parent],(XX,YY,0),(0,0,.3),1.0)
def lowboard(x,y):
    cube(white,(x,y,.4),(1.0,1.5,.8),.1);cube(teal,(x,y-1.2,.9),(.95,4.0,.14),.05)
def bridge(x,ya,yb):
    pl=[mat('#ff9a5c',.5),mat('#ffb27a',.5)];n=int((yb-ya+2.4)/.5)
    for i in range(n):
        y=ya-1.2+i*.5+.25;q=(y-ya)/(yb-ya)*2-1;z=.55+.75*max(0,1-q*q);cube(pl[i%2],(x+R.uniform(-.03,.03),y,z+R.uniform(-.025,.025)),(2.0,.40,.2),.05)
    for a in(-.8,.8):tubep([Vector((x+a,ya-1+(yb-ya+2)*t/30,.36+.75*max(0,1-((t/30*(yb-ya+2)-1)/(yb-ya)*2-1)**2))) for t in range(31)],[(-.1,-.14),(.1,-.14),(.1,.14),(-.1,.14),(-.1,-.14)],mat('#c96a35',.6))
    for a in(-1.03,1.03):
        PP=[Vector((x+a,ya-1+(yb-ya+2)*t/30,.55+.75*max(0,1-((t/30*(yb-ya+2)-1)/(yb-ya)*2-1)**2)+.72)) for t in range(31)]
        tubep(PP,[(.09*math.cos(q),.09*math.sin(q)) for q in np.linspace(0,math.tau,11)],white)
        for t in range(0,31,5):p=PP[t];cyl(white,(p.x,p.y,p.z-.42),.08,.9,0,v=12);ball(yel,(p.x,p.y,p.z+.05),.17)
def arcuv(P,q0,q1,m,n=10):
    o=runmesh(P,[(q0*math.cos(b),q0*math.sin(b)) for b in np.linspace(0,math.tau,n+1)],m);N=len(P)-1
    for i,v in enumerate(o.data.vertices):k=i//(n+1);v.co=P[k]+(v.co-P[k])*(1+(q1/q0-1)*k/N)
    return o
def jet(x,dx,y0,y1,m,h=1.7):
    P=[Vector((x+dx*u,y0+(y1-y0)*u,.35+4*h*u*(1-u)-(.35-WZ)*u*u)) for u in np.linspace(0,1,26)]
    arcuv(P,.06,.11,m);cyl(yel,(x,y0+.05,.28),.2,.3,.06,(0,.35*(1 if dx>0 else -1 if dx<0 else 0),0),v=24,r2=.12);e=P[-1]
    for i in range(7):a=i/7*math.tau;ball(foam,(e.x+.18*math.cos(a),e.y+.18*math.sin(a),WZ+.0),R.uniform(.09,.16),(1,1,.55))
    o=ripple(.42,.42,.05);o.location=(e.x,e.y,WZ+.005)
def planter(x,y,h=4.0,tree=True):   # palms stand in white square planters
    cube(white,(x,y,.6),(2.3,2.0,1.2),.12);cube(blue,(x,y,.62),(2.36,2.06,.34),.04);cube(white,(x,y,1.2),(2.5,2.2,.2),.08);cube(mat('#5b4030',.9),(x,y,1.28),(2.05,1.75,.1),.02)
    if tree:palm(x-.25,y+.1,h,2.6,1.2)
    for i in range(16):a=i/16*math.tau;ball(green[i%3],(x+.82*math.cos(a),y+.62*math.sin(a),1.42),R.uniform(.24,.36),(1,1,.8))
def ball3(x,y,r,k):   # beach balls in three sets of colors
    bball((x,y,r),r);o=bpy.context.object;S=((red,white,blue,white,yel,white),(pink,white,teal,white,pink,yel),(yel,white,mat('#ff9330',.35),white,blue,white))[k%3]
    for i,m in enumerate(S):o.data.materials[i]=m
    o.rotation_euler=(.6+k,.3-k*.5,.4+k)
def flops(x,y,m,r=0):
    g=[]
    for a in(-.32,.32):
        g.append(ext([(.24*math.cos(q)*(1 if math.sin(q)>0 else .85),.55*math.sin(q)) for q in np.linspace(0,math.tau,25)[:-1]],.12,m,.03,(0,0,0),(a,.08*a,.08)))
        for b in(-1,1):g.append(tubep([Vector((a,.08*a+.28,.15)),Vector((a+.1*b,.08*a+.12,.27)),Vector((a+.21*b,.08*a-.08,.14))],[(.045*math.cos(q),.045*math.sin(q)) for q in np.linspace(0,math.tau,8)],white))
    grp(g,(x,y,0),(0,0,r),1.15)
def stack(x,y,ms):
    for i,m in enumerate(ms):cube(m,(x,y,.16+i*.3),(1.5-.04*i,1.05,.27),.12)
def board_(x,y,m,m2,r=0):
    P=[(.62*math.cos(q),.55+.62*math.sin(q)) for q in np.linspace(0,math.pi,15)]+[(-.62,-.9),(-.5,-1.02),(.5,-1.02),(.62,-.9)];g=[ext(P,.16,m,.05,(0,0,0),(0,0,.1)),cube(m2,(0,-.45,.19),(1.2,.22,.03),0)];grp(g,(x,y,0),(0,0,r))
def noodle(x,y,m,r=0):
    P=[Vector((-1.7+3.4*u,.45*math.sin(u*math.pi),.17)) for u in np.linspace(0,1,20)];o=tubep(P,[(.17*math.cos(q),.17*math.sin(q)) for q in np.linspace(0,math.tau,15)],m);b=[ball(m,tuple(P[k]),.17) for k in(0,-1)];grp([o]+b,(x,y,0),(0,0,r))
def ladder(x,yb):
    for a in(-.42,.42):tubep(smooth([(x+a,yb+1.0,.1),(x+a,yb+1.0,1.15),(x+a,yb+.35,1.35),(x+a,yb-.25,1.0),(x+a,yb-.3,-.8)],16,5),[(.075*math.cos(q),.075*math.sin(q)) for q in np.linspace(0,math.tau,11)],steel)
    for z in(-.25,.1,):cube(steel,(x,yb-.3,z),(.84,.2,.08),.03)
if NAME=='pool':
    w0=ALL/PARTS;view(TILT,w0,24,(PART+.5)*w0,0);X0,X1=PART*w0-6,(PART+1)*w0+6;I=lambda x,m=0:X0-m<x<X1+m
    ya,yb=VB/SN,VT/SN;yr=-.7/SN;T=yb+.65;wt=water()
    dk=tiles('#f7dfbd','#f3d8b2','#e4c398',1.7,.6)
    flat(wt,((PA+PB)/2,(ya+yb)/2,WZ-.1),(PB-PA,yb-ya,.2))
    for y,h in((yb+20,40),(ya-20,40)):flat(dk,(ALL/2,y,-.5),(ALL+60,h,1))
    for x in(PA-20,PB+20):flat(dk,(x,(ya+yb)/2,-.5),(40,yb-ya,1))
    band=tiles('#1f6dff','#3b82ff','#e8f4ff',.42,fade=None)
    # white edge all round, blue tiles under it
    cube(white,((PA+PB)/2,yb+.15,.06),(PB-PA+1.4,.8,.3),.13);cube(white,((PA+PB)/2,ya-.15,.06),(PB-PA+1.4,.8,.3),.13);cube(blue,((PA+PB)/2,yb-.02,-.3),(PB-PA,.12,.3),0)
    for x,q in((PA,-1),(PB,1)):cube(white,(x+q*.15,(ya+yb)/2,.05),(.8,yb-ya+.2,.3),.13)
    # the lane rope between free and the pass
    x=PA+.35;k=0;cyl(steel,(PA+.1,yr,-.05),.16,.12,.02,(0,math.pi/2,0))
    cyl(steel,(PB-.1,yr,-.12),.16,.12,.02,(0,math.pi/2,0));cyl(steel,(PB-.35,yr,WZ+.2),.05,.6,0,(0,1.0,0),v=10)
    while x<PB-.5:
        if I(x) and min(abs(x-b) for b in BR)>1.0:cyl(red if k%6<3 else white,(x,yr,WZ+.06 if x>PA+2.7 else .02 if x<PA+2.3 else -.2),.2,.42,.07,(0,math.pi/2,0),v=20)
        x+=.46;k+=1
    tow=[pink,yel,teal,red,blue]
    def lounge(x,y,m,r=0):
        if I(x):bed(x,y,r,m)
    def um(x,y,a,h=3.4,r=2.3):
        if I(x,3):umb(x,y,a,white,h-.4,r)
    def pm(x,y,h=4.0):
        if I(x,4):palm(x,y,h,2.6)
    def bb(x,y,r=.55):
        if I(x):bball((x,y,r),r)
    def depth(x,t):
        if I(x):text(t,(x,yb+.16,.2135),.98,ink,(0,0,0),0).visible_shadow=False
    for x,t in((11.5,'3 FT'),(22,'3 FT'),(35,'5 FT'),(52.6,'9 FT'),(66,'12 FT'),(79,'12 FT'),(97.3,'6 FT'),(110,'6 FT')):depth(x,t)
    # each part's name, painted on the deck
    pnt=mat('#1f6dff',.7)
    for x,t in((7,'SHALLOW END'),(27.5,'SHALLOW END'),(47.5,'DEEP END'),(74.8,'DEEP END'),(91.2,'SPLASH ZONE'),(110,'SPLASH ZONE')):
        if I(x,4):text(t,(x,T+.85,.012),2.0,pnt,(0,0,0),.004)
    T0=T;T=T+1.75
    # shallow end: steps the whole width, a rail at each end, umbrellas, a towel cart
    if I(PA,6):
        for i in range(3):cube(mat(('#dff7fb','#b5ebf4','#8fdfee')[i],.4),(PA+.55+i*.75,(ya+yb)/2,WZ-.02+.24-.11*i),(.75,yb-ya-.1,.2),.05)
        for y in(yb-.75,ya+.75):
            tubep(smooth([(PA-.7,y,.1),(PA-.7,y,1.3),(PA+.4,y,1.4),(PA+1.9,y,.5),(PA+2.2,y,-.7)],20,5),[(.09*math.cos(q),.09*math.sin(q)) for q in np.linspace(0,math.tau,11)],steel)
    def set_(x,a,m1,m2):
        um(x,T+1.7,a);lounge(x-1.75,T+1.4,m1);lounge(x+1.75,T+1.4,m2)
    def pl(x,h=3.6):
        if I(x,4):planter(x,T+1.2,h)
    set_(6.6,red,pink,red);pl(13);set_(19,yel,blue,yel);set_(31,teal,teal,pink);pl(36.8)
    for x in(25,120.4):   # towel carts
        if not I(x,2):continue
        g=[cube(white,(0,0,.5),(2.6,1.2,.14),.04),cube(white,(0,0,1.45),(2.6,1.2,.14),.04)]+[cyl(steel,(a,b,.8),.06,1.6,0,v=10) for a in(-1.2,1.2) for b in(-.5,.5)]
        for z in(.72,1.67):
            for i in range(4):g.append(cyl(tow[(i+int(z))%5],(-.9+i*.6,0,z+.1),.27,1.05,.06,(math.pi/2,0,0),v=24))
        for i in range(3):g.append(cyl(tow[(i+3)%5],(-.6+i*.6,0,2.2),.27,1.05,.06,(math.pi/2,0,0),v=24))
        grp(g,(x,T+.9,0),(0,0,-.06),1.1)
    if I(15.3):ball3(15.3,T0+1.9,.6,1)
    # deep end: the high dive stands in a gap of its own, with a die about to jump. The lifeguard watches from here
    if I(62.3,4):highdive(61.2,T0+.75)
    pl(44.7);set_(50.2,blue,yel,pink);pl(56.2)
    if I(66,2):
        g=[]
        for p in(-.55,.55):
            for q in(-.5,.5):g.append(cyl(white,(p*1.15,q*1.15,1.1),.1,2.3,.02,(q*-.12,p*.12,0),v=16))
        for z in(.5,1.1,1.7):g.append(cube(white,(0,-.62,z),(1.2,.1,.12),.03))
        g+=[cube(white,(0,0,2.25),(1.5,1.3,.16),.05),cube(red,(0,.6,3.0),(1.4,.14,1.4),.06),cube(red,(0,0,2.4),(1.3,1.1,.12),.05)];grp(g,(66,T0+1.1,0),(0,0,-.1),1.15)
        o=torus((67.25,T0+1.0,.62),.6,.2,(red,white),4);o.rotation_euler=(1.15,0,.35)
    if I(71.35):ladder(71.35,yb)
    set_(75.6,pink,red,teal);pl(81.2)
    # splash zone: jets in the gaps between tiers, a water umbrella on its own wet pad, a blow-up flamingo
    jm=runwater('#5cc8f4',3.0,.5,.8);P_(jm).inputs['Alpha'].default_value=.72
    for x in(88.35,105.7):
        for d,dx in((-.3,-1.15),(0,0),(.3,1.15)):
            if I(x):jet(x+d,dx,yb+.12,yb-1.25-(.35 if d==0 else 0),jm,1.0 if d else 1.15)
    x=98
    if I(x,4):
        y=T+1.9;cyl(white,(x,y,.02),3.05,.12,.04,v=96);cyl(mat('#3db8ee',.15),(x,y,.05),2.8,.1,.02,v=96)
        for r in(1.3,2.35):o=ripple(r,r,.07);o.location=(x,y,.1)
        cyl(blue,(x,y,1.4),.24,2.8,0,v=24);d=lathe([(0,1.0),(.8,.92),(1.5,.6),(1.95,.06),(1.98,-.05),(1.8,0),(0,.1)],yel,(x,y,2.4));d.data.materials.append(teal)
        for p in d.data.polygons:p.material_index=int((math.atan2(p.center.y-y,p.center.x-x)/math.tau+.5)*12)%2
        for i in range(12):
            a=(i+.5)/12*math.tau;arcuv([Vector((x+(1.96+.3*u)*math.cos(a),y+(1.96+.3*u)*math.sin(a),2.4-2.3*u*u)) for u in np.linspace(0,1,10)],.07,.1,jm)
            for k in range(2):ball(foam,(x+(2.26+.1*k)*math.cos(a+.05*k),y+(2.26+.1*k)*math.sin(a+.05*k),.11),.12,(1,1,.5))
    pl(86.9);pl(93.0);set_(104.6,red,teal,yel)
    if I(111,3):flam((111,T+1.7,.2),(0,0,-.5),.85)
    pl(116.3)
    for b in BR:
        if I(b):bridge(b,ya,yb)
    # near side: towels, balls, low things
    near=[(5.5,'t',0),(8.2,'f',2),(12,'b',0),(16.5,'l',1),(21,'n',1),(25,'t',2),(27.6,'s',0),(31.5,'k',0),(36,'l',3),(46,'l',4),(49.2,'f',1),(53,'t',1),(57,'b',1),(61.5,'r',0),(66,'n',0),(70,'t',0),(72.6,'s',1),(77,'l',2),(79.6,'f',4),(87.5,'t',4),(90.3,'k',1),(95,'b',2),(99,'l',3),(101.6,'f',0),(106,'n',2),(110.5,'t',2),(114,'r',1),(118.5,'l',0)]
    for x,kd,i in near:
        if not I(x,1):continue
        y=ya-.75
        if kd=='t':g=[cube(tow[i],(0,0,.05),(1.9,4.0,.08),.03)]+[cube(white,(0,q,.1),(1.9,.26,.03),0) for q in(-1.6,1.6)];grp(g,(x,y-2.1,0),(0,0,.1 if i%2 else -.08))
        if kd=='l':o=bed(x,y-2.6,math.pi+.08,tow[i])
        if kd=='r':torus((x,y-.95,.3),.95,.32,((pink,white),(teal,white))[i],6)
        if kd=='b':ball3(x,y-1.15,.72,i)
        if kd=='f':flops(x,y-.75,tow[i],.25)
        if kd=='s':stack(x,y-.75,(tow[i],white,tow[(i+2)%5]))
        if kd=='k':board_(x,y-1.0,(teal,yel)[i],white,.35)
        if kd=='n':noodle(x,y-.7,(pink,yel,teal)[i],(.12,-.1,.08)[i])
    if I(PB,9):slidetower(125.0,2.3)
    go(f'pool-{PART}')

def pad(m1,m2,w=2.9,d=2.1,n=5):   # a low blow-up mat
    for i in range(n):cyl(m1 if i%2==0 else m2,(-w/2+w/n*(i+.5),-.12,.02),w/n*.56,d-.3,.12,(math.pi/2,0,0),v=32)
    cyl(m1,(0,d/2-.12,.12),.3,w,.18,(0,math.pi/2,0),v=32);ripple(w/2+.02,d/2+.02,.08,5)
def disc(top,rim,r=1.45,slices=0,m2=None):   # a round float with a fat rim
    torus((0,0,.06),r-.22,.27,(rim,),1);cyl(top,(0,0,.06),r-.3,.2,.03)
    if slices:
        for i in range(slices):a=i/slices*math.tau+.2;ext([(.18*math.cos(a),.18*math.sin(a))]+[((r-.52)*math.cos(a+q),(r-.52)*math.sin(a+q)) for q in np.linspace(-.42*math.tau/slices,.42*math.tau/slices,9)],.06,m2,.02,(0,0,0),(0,0,.19))
    ripple(r+.03,r+.03)
def isle(r=1.75):
    cyl(gold,(0,0,.12),r,.5,.12);cyl(white,(0,0,.4),r-.28,.12,.05);cyl(gold,(0,0,.52),r-.62,.26,.07);ripple(r+.02,r+.02,.1)
    for i in range(16):a=i/16*math.tau;ball(glow,((r-.14)*math.cos(a),(r-.14)*math.sin(a),.4),.085)
orange=mat('#ff9330',.4);lor=mat('#ffc36b',.45);mint=mat('#7fe0c4',.4);melon=mat('#ff5a5f',.4);dgreen=mat('#1f8a45',.35)
FL=dict(
 fa=lambda:pad(blue,white),fb=lambda:disc(mat('#fffaf0',.4),teal),fc=lambda:(torus((0,0,.08),1.12,.34,(blue,white),4),cyl(cyan,(0,0,.02),1.0,.06,0),ripple(1.48,1.48)),
 pa=lambda:pad(pink,white),pb=lambda:disc(lor,orange,slices=8,m2=orange),pc=lambda:(torus((0,0,.08),1.12,.34,(pink,yel),4),cyl(cyan,(0,0,.02),1.0,.06,0),ripple(1.48,1.48)))
def turtle():
    g=mat('#3fae5a',.4);d=mat('#2b8a45',.4);torus((0,0,.08),1.12,.32,(g,d),6);cyl(mat('#a7e08f',.45),(0,0,.1),1.0,.2,.05);ball(g,(0,1.62,.2),.4,(1,1,.8))
    for a in(.75,2.4,3.9,5.5):ball(g,(1.5*math.cos(a),1.42*math.sin(a),.02),.42,(1,.75,.5))
    ripple(1.5,1.46)
def donut():
    torus((0,0,.06),1.02,.43,(mat('#e9b26a',.5),),1);o=torus((0,0,.16),1.02,.4,(mat('#ff7fb0',.3,coat=.4),),1);cyl(cyan,(0,0,.02),.7,.06,0)
    for i in range(34):a=R.uniform(0,math.tau);q=1.02+R.uniform(-.24,.24);z=.16+math.sqrt(max(0,.16-(q-1.02)**2));cyl((white,yel,teal,blue)[i%4],(q*math.cos(a),q*math.sin(a),z+.01),.04,.2,.02,(math.pi/2,0,R.uniform(0,3)),v=10)
    ripple(1.48,1.48)
def star(n,r0,r1,m,m2):
    P=[];
    for i in range(n*12):
        a=i/(n*12)*math.tau+math.pi/2;q=(math.cos(a*n-math.pi/2*n)+1)/2;q=q**.8;P.append(((r0+(r1-r0)*q)*math.cos(a),(r0+(r1-r0)*q)*math.sin(a)))
    ext(P,.5,m,.2,(0,0,0),(0,0,.08));ext([(x*.72,y*.72) for x,y in P],.1,m2,.04,(0,0,0),(0,0,.34));k=len(P);v=[(x*s_,y*s_,.012) for s_ in(1.0,1.06) for x,y in P];o=mesh(v,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],cyan);o.visible_shadow=False
FL.update(fd=turtle,pd=donut,fe=lambda:star(5,1.05,1.62,blue,mat('#cfe6ff',.45)),pe=lambda:star(10,1.25,1.6,mat('#ff9330',.4),yel),
 ff=lambda:pad(teal,white),pf=lambda:pad(orange,yel))
if NAME in FL:view(TILT,4.6,3.2,-.3,0);FL[NAME]();cut();catcher();go2(NAME)
if NAME=='melon':
    view(TILT,4.4,3.4);torus((0,0,.08),1.5,.32,(dgreen,mat('#49b866',.4)),9);cyl(white,(0,0,.1),1.42,.24,.05);cyl(melon,(0,0,.14),1.28,.24,.06)
    for k in range(9):a=k/9*math.tau+.2;ball(ink,(1.0*math.cos(a),1.0*math.sin(a),.27),.085,(1,1.5,.5))
    ripple(1.84,1.84);cut();catcher();go2('melon')
if NAME=='shell':
    view(TILT,7.6,5.0,-.9,1.05);cr=mat('#fff3d2',.4,coat=.3)
    torus((0,0,.08),1.5,.34,(yel,),1);cyl(cr,(0,0,.1),1.42,.22,.05);ripple(1.86,1.86)
    n=9;H=3.1   # the back: a blow-up shell, fat ribs fanning up behind the prize
    for i in range(n):
        a=(i-(n-1)/2)/(n-1)*2.15;L=H*(1-.12*abs(math.sin(a)));q=Vector((math.sin(a),0,math.cos(a)));P=[Vector((0,1.0,.15))+q*(L*k/10) for k in range(11)]
        for k in range(1,11):P[k].y+=.25*math.sin(k/10*2.2)
        o=ball(yel if i%2==0 else cr,(0,0,0),1,(1,1,1));o.scale=(.18+L*.11,.26,L*.52);o.location=Vector((0,1.15,.15))+q*(L*.52);o.rotation_euler=(-.12,a,0)
    ball(yel,(0,1.0,.3),.5,(1.3,.8,.7));cut();catcher();go2('shell')
if NAME=='isle':view(TILT,4.6,3.8);isle();cut();catcher();go2('isle')
if NAME=='secret':   # a red cup with a burst of water coming out of it and a big ? on top, on the gold island
    view(TILT,8.8,7.2,-1.2,2.0);isle(1.9)
    cr=mat('#e02a1a',.3,coat=.4);r1,r2,H=1.0,1.36,1.9;z0=.66
    lathe([(0,z0),(r1,z0),(r1+.02,z0+.08),(1.09,z0+.5),(1.13,z0+.55),(1.2,z0+1.0),(1.24,z0+1.05),(1.31,z0+1.6),(r2,z0+H),(r2+.07,z0+H+.02),(r2+.08,z0+H+.1),(r2,z0+H+.13),(r2-.07,z0+H+.05)],cr);lathe([(r2-.06,z0+H),(1.1,z0+1.4),(0,z0+1.4)],white)
    wb=mat('#3db8ee',.1);top=z0+H
    cyl(wb,(0,0,top-.1),r2-.08,.2,.05)
    crown(0,0,top-.15,r2-.35,1.25,13,wb,.23,.7);crown(0,0,top-.15,.75,1.25,9,wb,.2,.55)
    # the pool-toy shark from the splash, bent along a leap: tail in the cup, mouth open, looking our way
    import json
    g=json.load(open('/tmp/un/geo.json'))['shark'];SP=np.array(g['p']).reshape(-1,3);SC=np.array(g['c']).reshape(-1,3);SJ=np.array(g['u']).reshape(-1,2)[:,0];SI=np.array(g['i']).reshape(-1,3)
    BIG=float(__import__('os').environ.get('BIG','1.12'));GAPE=.62;YAW=float(__import__('os').environ.get('YAW','-.62'));x,y,w=SP.T.copy()
    ca,sa=math.cos(-GAPE),math.sin(-GAPE);a,b=x-.5,y+.1;jx,jy=.5+a*ca-b*sa,-.1+a*sa+b*ca
    f=np.clip((x-.4)/.5,0,1);f=f*f*(3-2*f);cl,sl=math.cos(GAPE*.32),math.sin(GAPE*.32);ux,uy=np.where(x>.5,.5+a*(1+(cl-1)*f)-b*sl*f,x),np.where(x>.5,-.1+a*sl*f+b*(1+(cl-1)*f),y)
    x,y=np.where(SJ>.5,jx,ux),np.where(SJ>.5,jy,uy)
    bend=np.clip((.2-x)/2.2,0,1);w=w+.3*bend*bend
    L_=np.linspace(0,1,200);px=-1.75*np.clip((L_-.32)/.68,0,1)**1.9;pz=(top-1.75)+5.7*(L_-.16*L_**3.2);dd=np.concatenate([[0],np.cumsum(np.hypot(np.diff(px),np.diff(pz)))])
    d=dd[-1]*float(__import__('os').environ.get('NOSE','.93'))-(1.86-x)*BIG;tx=np.gradient(px,dd);tz=np.gradient(pz,dd);tl=np.hypot(tx,tz);tx/=tl;tz/=tl
    ip=lambda q:np.interp(d,dd,q);X,Z_,TX,TZ=ip(px),ip(pz),ip(tx),ip(tz);room=np.clip((Z_-(top-.5))/1.3,0,1);K_=np.where(d<0,0,.62+.38*room);h=y*BIG*K_
    # its back is on the outside of the curve
    BX,BZ=X+TZ*h,Z_-TX*h;W_=-w*BIG*K_;cy,sy=math.cos(YAW),math.sin(YAW)
    me=bpy.data.meshes.new('shark');me.from_pydata([(float(BX[k]*cy-W_[k]*sy),float(BX[k]*sy+W_[k]*cy),float(BZ[k])) for k in range(len(x))],[],[tuple(int(q) for q in t) for t in SI]);me.update()
    ca_=me.color_attributes.new('c','FLOAT_COLOR','POINT')
    for k in range(len(x)):ca_.data[k].color=(*[float(q) for q in SC[k]],1)
    m=mat('#ffffff',.22,coat=.5);n=m.node_tree;at=node(n,'Attribute');at.attribute_name='c';n.links.new(at.outputs['Color'],P_(m).inputs['Base Color']);me.materials.append(m)
    o=bpy.data.objects.new('shark',me);s.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    bm=__import__('bmesh').new();bm.from_mesh(me);__import__('bmesh').ops.remove_doubles(bm,verts=bm.verts,dist=1e-4);bm.to_mesh(me);bm.free()
    cut();catcher();go2('secret')
EMPTY=NAME=='rings'
if NAME in('duo','rings'):
    # one guy each side of the lane rope, tied together
    view(TILT,8.4,12.8,-.9,-.2);K=1.25;SZ=2.0*K
    HB={}
    def sit(x,v,m,nm,pose,yaw,hp):
        y=v/SN;torus((x,y,.12),.96*K,.37*K,m,8 if len(m)>1 else 1);o_,X=guy(nm,'classic',pose,(x,y,0),yaw,SZ,hp);HB[nm]=(o_,X);o_.hide_render=EMPTY;r=ripple(1.35*K,1.35*K,.1);r.location=(x,y,0);r=ripple(1.66*K,1.66*K,.05);r.location=(x,y,0)
    sit(-.16,2.35,(red,white),'mullet',FLOAT_CHILL,.14,(0,.31,.1));sit(.16,-4.5,(yel,),'bearded',FLOAT_PHONE,-.12,(0,.29,.1))
    o_,X=HB['bearded'];bpy.context.view_layer.update();h=o_.matrix_world@Vector(X['hand.R']);print('hand',h)
    ph=cube(ink,(0,0,0),(.33,.06,.6),.03);sc_=cube(mat('#7fe3ff',.3,emit=.5),(0,.03,0),(.22,.02,.42),.01);g=grp([ph,sc_],(h.x+.14,h.y-.03,h.z+.26),(-.5,.1,.2))
    ph.hide_render=sc_.hide_render=EMPTY;cut();catcher();go2(NAME)

if NAME=='die-beach':   # the beach ball die: a ball's panels meet in the middle of the top
    view(35,2.3,2.3,0,0)
    m=mat('#ffffff',.3,coat=.4);n=m.node_tree;g=node(n,'TexCoord');sx=node(n,'SeparateXYZ');n.links.new(g.outputs['Object'],sx.inputs[0]);at=node(n,'Math');at.operation='ARCTAN2';n.links.new(sx.outputs['Y'],at.inputs[0]);n.links.new(sx.outputs['X'],at.inputs[1]);mr=node(n,'MapRange');mr.inputs['From Min'].default_value=-math.pi;mr.inputs['From Max'].default_value=math.pi;n.links.new(at.outputs[0],mr.inputs[0]);r=node(n,'ValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements
    while len(e)<6:e.new(.5)
    for i,h in enumerate(('#e02a1a','#fffaf0','#1f6dff','#fffaf0','#ffc814','#fffaf0')):e[i].position=i/6;e[i].color=hexc(h)
    n.links.new(mr.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],P_(m).inputs['Base Color']);die(m,ink,(0,0,0),(0,0,.55),1.0);go('die-beach')
