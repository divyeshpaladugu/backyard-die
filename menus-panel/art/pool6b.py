FONT=bpy.data.fonts.load('/tmp/m/r2/bs900.ttf')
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
    for i in range(6):
        x=tx-1.45+i*.58;cube(red if i%2 else white,(x,ty-.75,zt+2.85),(.58,1.75,.1),.03,(.5,0,0));cube(red if i%2 else white,(x,ty+.75,zt+2.85),(.58,1.75,.1),.03,(-.5,0,0))
    for i in range(9):cube(white,(tx+1.7,ty-1.0+.0*i,.5+i*.55),(.8,.14,.08),.02)
    for b in(-.38,.38):cyl(blue,(tx+1.7+b,ty-1.0,2.7),.06,5.6,0,v=12)
    P=smooth([(tx-.4,ty-.1,zt+.35),(tx-1.6,ty-.3,zt+.2),(tx-3.0,ty-1.2,zt-.55),(tx-3.4,ty-3.2,zt-1.6),(tx-1.9,ty-4.6,zt-2.6),(tx-.4,ty-5.9,zt-3.5),(tx-.9,ty-7.7,zt-4.5),(tx-2.6,ty-8.4,zt-5.2),(tx-3.8,ty-8.6,zt-5.75)])
    Q=.98;arc=lambda q,e:[(q*math.sin(a),-q*.78*math.cos(a)+.78) for a in np.linspace(-e,e,21)]
    tubep(P,arc(Q,1.5),red,.13)
    for g in(-1,1):tubep(P,[(g*Q+.12*math.cos(a),.74+.12*math.sin(a)) for a in np.linspace(0,math.tau,11)],white)
    tubep(P,[(a,.2+abs(a)**2*.16) for a in np.linspace(-.74,.74,11)],mat('#5fd0f3',.12),.05)
    for j in range(9):   # white streaks running down with the water
        a0=R.randrange(0,len(P)-90);ln=R.randrange(60,150);b0=min(len(P)-1,a0+ln);g0=R.uniform(-.5,.5);S=[]
        for k in range(a0,b0+1):
            t=(P[min(len(P)-1,k+1)]-P[max(0,k-1)]).normalized();sd=t.cross(Vector((0,0,1))).normalized();n_=sd.cross(t);g=g0+.1*math.sin(k*.09+j);S.append(P[k]+sd*g+n_*(.25+g*g*.16))
        wd=.075;tubep(S,[(-wd,0),(0,.03),(wd,0)],foam,.02)
    for k in range(30,len(P)-20,36):tubep(P,arc(Q+.1,1.52),yel,.12,a=k,b=k+5)
    for k in(105,175,235):
        p=P[k];cyl(white,(p.x,p.y,(p.z-.7)/2),.14,p.z+.7,0,v=16);o=ripple(.2,.2,.09);o.location=(p.x,p.y,WZ/K+.01)
    e=P[-1];grp([o for o in s.collection.objects if o not in n0 and not o.parent],(TX,TY,0),(0,0,0),K)
    ex,ey=TX+(e.x-.75)*K,TY+(e.y-.1)*K;blu=mat('#7fdcf8',.12)
    for i in range(30):q=i/30*math.tau;ball(foam,(ex+.95*math.cos(q)*R.uniform(.7,1.1),ey+.95*math.sin(q)*R.uniform(.7,1.1),WZ+.04),R.uniform(.14,.3),(1,1,.6))
    cyl(foam,(ex,ey,WZ+.02),.85,.08,.03)
    crown(ex,ey,WZ,.65,1.7,13,blu,.2,.8)
    for r in(2.0,2.6):o=ripple(r,r,.08);o.location=(ex,ey,WZ)
def highdive(x,y,z=1.75):
    n0=set(s.collection.objects);XX,YY=x,y;x=y=0
    for a in(-.7,.7):
        for b in(-.6,1.0):cyl(white,(x+a,y+b,z/2),.13,z,0,v=16)
    for i in range(3):cube(yel,(x,y-.62,.35+i*.5),(1.3,.1,.12),.03)
    cube(blue,(x,y+.3,z),(1.9,2.2,.24),.07);cube(white,(x,y-3.0,z+.16),(1.3,6.4,.18),.06)
    for a in(-.85,.85):cyl(steel,(x+a,y+.2,z+.95),.07,1.9,0,(math.pi/2,0,0),v=12);[cyl(steel,(x+a,y+b,z+.5),.07,.95,0,v=12) for b in(-.7,1.1)]
    die(white,ink,(x,y-5.4,z+1.15),(.26,.0,.55),1.8)
    grp([o for o in s.collection.objects if o not in n0 and not o.parent],(XX,YY,0),(0,0,.3),1.0)
def lowboard(x,y):
    cube(white,(x,y,.4),(1.0,1.5,.8),.1);cube(teal,(x,y-1.2,.9),(.95,4.0,.14),.05)
def bridge(x,ya,yb):
    pl=[mat('#ff9a5c',.5),mat('#ffb27a',.5)];n=int((yb-ya+2.4)/.5)
    for i in range(n):
        y=ya-1.2+i*.5+.25;q=(y-ya)/(yb-ya)*2-1;z=.55+.75*max(0,1-q*q);cube(pl[i%2],(x,y,z),(2.1,.46,.16),.04)
    for a in(-1.03,1.03):
        PP=[Vector((x+a,ya-1+(yb-ya+2)*t/30,.55+.75*max(0,1-((t/30*(yb-ya+2)-1)/(yb-ya)*2-1)**2)+.72)) for t in range(31)]
        tubep(PP,[(.09*math.cos(q),.09*math.sin(q)) for q in np.linspace(0,math.tau,11)],white)
        for t in range(0,31,5):p=PP[t];cyl(white,(p.x,p.y,p.z-.42),.08,.9,0,v=12);ball(yel,(p.x,p.y,p.z+.05),.17)
def jet(x,ytop,y1,m):
    P=[];y0=ytop
    for i in range(25):t=i/24;P.append(Vector((x,y0+(y1-y0)*t,.25+7.2*t*(1-t)*(1)-.75*t)))
    tubep(P,[(.13*math.cos(q),.13*math.sin(q)) for q in np.linspace(0,math.tau,11)],m);cyl(yel,(x,y0+.1,.2),.3,.35,.08,v=24)
    for i in range(9):a=i/9*math.tau;ball(foam,(x+.3*math.cos(a),y1+.3*math.sin(a),WZ+.05),R.uniform(.12,.22),(1,1,.6))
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
    x=PA+.4;k=0
    while x<PB-4.6:
        if I(x) and min(abs(x-b) for b in BR)>1.0:cyl(red if k%6<3 else white,(x,yr,WZ+.06),.2,.42,.07,(0,math.pi/2,0),v=20)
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
        if I(x):text(t,(x,yb+.15,.24),.62,ink,(0,0,0),.01)
    for x,t in((9,'3 FT'),(22,'3 FT'),(34,'4 FT'),(48,'12 FT'),(76,'12 FT'),(92,'6 FT'),(111,'6 FT')):depth(x,t)
    # each part's name, painted on the deck
    pnt=mat('#1f6dff',.7)
    for x,t in((6.3,'SHALLOW END'),(17,'SHALLOW END'),(33,'SHALLOW END'),(47.5,'DEEP END'),(57,'DEEP END') if 0 else (54.8,'DEEP END'),(69.5,'DEEP END'),(78,'DEEP END'),(94.5,'SPLASH ZONE'),(112.5,'SPLASH ZONE')):
        if I(x,4):text(t,(x,T+.85,.012),2.0,pnt,(0,0,0),.004)
    T0=T;T=T+1.75
    # shallow end: steps, umbrellas, a lifeguard's chair
    if I(PA,6):
        for i in range(3):cube(mat(('#dff7fb','#b5ebf4','#8fdfee')[i],.4),(PA+.55+i*.75,(ya+yb)/2+3.6,WZ-.02+.24-.11*i),(.75,5.0,.2),.05)
        for y in(yb-1.4,yb-7.2):
            tubep(smooth([(PA-.7,y,.1),(PA-.7,y,1.5),(PA+.5,y,1.6),(PA+2.2,y,.6),(PA+2.4,y,-.7)],20,5),[(.09*math.cos(q),.09*math.sin(q)) for q in np.linspace(0,math.tau,11)],steel)
    for i,x in enumerate((6.5,17.5,30.5)):um(x,T+1.9,(red,yel,teal)[i]);lounge(x-1.7,T+1.6,tow[i]);lounge(x+1.8,T+1.6,tow[(i+3)%5])
    pm(12.2,T+1.8);bb(14.3,T+.7);pm(36.6,T+2.2,4.4)
    if I(24):
        g=[]
        for p in(-.55,.55):
            for q in(-.5,.5):g.append(cyl(white,(p*1.15,q*1.15,1.1),.1,2.3,.02,(q*-.12,p*.12,0),v=16))
        for z in(.5,1.1,1.7):g.append(cube(white,(0,-.62,z),(1.2,.1,.12),.03))
        g+=[cube(white,(0,0,2.25),(1.5,1.3,.16),.05),cube(red,(0,.6,3.0),(1.4,.14,1.4),.06),cube(red,(0,0,2.4),(1.3,1.1,.12),.05)];grp(g,(24,T0+.9,0),(0,0,-.1),1.15)
        o=torus((24.1,T0-.0,1.1),.62,.2,(red,white),4);o.rotation_euler=(math.pi/2-.2,0,-.1)
    # deep end: the high dive stands in a gap of its own, with one very big die about to jump
    if I(62.3,3):
        highdive(61.2,T0+.75)
        for r in(1.0,1.6):o=ripple(r,r,.08);o.location=(63.0,yb-5.6,WZ)
    pm(43.8,T+1.6);um(50,T+1.5,blue);lounge(48.3,T+1.2,yel);lounge(51.8,T+1.2,pink);pm(57.2,T+1.6,4.2);bb(66.4,T-.4,.7);pm(68,T+1.6,4.2);lounge(73,T+1.3,red);um(75,T+1.5,pink);pm(80.4,T+1.8,4.4)
    # splash zone: jets from the edge, a water umbrella, a blow-up flamingo
    jm=mat('#b9f0ff',.15,emit=.15)
    for x in(88.5,106.2):
        for d in(-.9,0,.9):
            if I(x):jet(x+d,yb+.1,yb-2.0-(.4 if d==0 else 0),jm)
    for x in(94,):
        if I(x,3):
            y=T+1.7;cyl(blue,(x,y,1.5),.24,3,0,v=24);d=lathe([(0,1.0),(.8,.92),(1.5,.6),(1.95,.06),(1.98,-.05),(1.8,0),(0,.1)],yel,(x,y,2.6));d.data.materials.append(teal)
            for p in d.data.polygons:p.material_index=int((math.atan2(p.center.y-y,p.center.x-x)/math.tau+.5)*12)%2
            for i in range(22):
                a=i/22*math.tau;q=2.0;tubep([Vector((x+(q+.22*u)*math.cos(a),y+(q+.22*u)*math.sin(a),2.6-2.6*u*u)) for u in np.linspace(0,1,8)],[(.05*math.cos(b),.05*math.sin(b)) for b in np.linspace(0,math.tau,7)],jm)
            for r in(2.2,2.7):o=ripple(r,r,.1);o.location=(x,y,.02)
    if I(111.5,3):flam((111.5,T+1.7,.2),(0,0,-.5),.85)
    pm(88,T+1.7,4.2);pm(100.6,T+1.7,4.4);um(105.5,T+1.5,red);lounge(103.8,T+1.2,teal);lounge(107.3,T+1.2,yel);pm(117.4,T+1.4,4.4)
    for b in BR:
        if I(b):bridge(b,ya,yb)
    # near side: towels, balls, low things
    near=[(5,'t',0),(11,'r',0),(17,'l',1),(23,'t',2),(29,'b',0),(34.5,'t',3),(46,'l',4),(52,'t',1),(58,'r',0),(65,'t',0),(71,'l',2),(78,'b',0),(88,'t',4),(94,'l',3),(100,'t',1),(106,'r',0),(112,'t',2),(118,'l',0)]
    for x,kd,i in near:
        if not I(x):continue
        y=ya-2.3
        if kd=='t':g=[cube(tow[i],(0,0,.05),(1.8,3.0,.08),.03)]+[cube(white,(0,q,.1),(1.8,.26,.03),0) for q in(-1.1,1.1)];grp(g,(x,y,0),(0,0,.12 if i%2 else -.1));bb(x+2.0,y+.8,.45)
        if kd=='l':bed(x,y-1.0,math.pi+.08,tow[i])
        if kd=='r':torus((x,y+.5,.3),.85,.3,(pink,white),6)
        if kd=='b':bb(x,y+.6,.7)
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
    wb=mat('#6fd8f7',.1);top=z0+H
    cyl(wb,(0,0,top-.1),r2-.08,.2,.05)
    crown(0,0,top-.15,r2-.35,1.7,13,wb,.23,.9);crown(0,0,top-.15,.45,2.3,7,wb,.22,.35)
    tq=text('?',(0,-2.1,top+.35),3.9,yel,(math.pi/2-math.radians(22),0,.0),.3);tq.data.bevel_depth=.07;tq.data.bevel_resolution=4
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
    PP=smooth([(-.2,(2.35/SN)-1.55,.1),(.9,(2.35/SN)-3.2,.05),(2.05,-1.2,.05),(2.2,-3.6,.05),(1.75,(-4.5/SN)+.7,.12)],20,6);tubep(PP,[(.075*math.cos(q),.075*math.sin(q)) for q in np.linspace(0,math.tau,11)],mat('#fff1c4',.8))
    ph.hide_render=sc_.hide_render=EMPTY;cut();catcher();go2(NAME)
