# three season pages. python season5.py NAME px samples [part parts]   NAME: pool, board, frame, shelf, or a float: f-free f-pass f-flam f-melon f-boat
import sys,math
NAME,PX,SMP=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);PART,PARTS=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,1)
src=open('/tmp/m/r2/season3d.py').read();src=src[:src.index('W,D=7.8')]
KEEP=(PX,SMP,PART,PARTS);sys.argv=['x','/tmp/x.png','20','8','0','10'];exec(src.replace("'#b8f1ff'","'#8fe2fa'"));PX,SMP,PART,PARTS=KEEP
s.cycles.samples=SMP
def view(tilt,w,h,cx=0,cv=0):
    global C,SN
    t=math.radians(tilt);C,SN=math.cos(t),math.sin(t);c.ortho_scale=max(w,h);fw=Vector((0,C,-SN));up=Vector((0,SN,C));cam.location=Vector((cx,0,0))+up*cv-fw*300;cam.rotation_euler=(math.pi/2-t,0,0)
    s.render.resolution_x=int(round(w*PX));s.render.resolution_y=int(round(h*PX))
def go(n):
    s.render.filepath=f'/tmp/m/r2/out/s5/{n}.png';bpy.ops.render.render(write_still=True)
import os;os.makedirs('/tmp/m/r2/out/s5',exist_ok=True)
def lilo(a,b,w=2.7,d=2.3,n=6):   # a blow-up mattress: fat tubes side by side and a pillow at the back
    for i in range(n):
        x=-w/2+w/n*(i+.5);o=cyl(a if i%2 else b,(x,-.15,.3),w/n*.56,d-.35,.14,(math.pi/2,0,0),v=32)
    o=cyl(a,(0,d/2-.1,.42),.36,w,.2,(0,math.pi/2,0),v=32)
if NAME.startswith('f-'):
    if NAME=='f-free':view(50,3.4,2.7,0,.25);lilo(blue,white)
    if NAME=='f-pass':view(50,3.4,2.7,0,.25);lilo(pink,white)
    if NAME=='f-flam':
        view(50,4.4,4.2,-.35,1.0);g=[]
        import types
        flam((.1,0,0),(0,0,-1.15),.78)
    if NAME=='f-melon':
        view(50,4.2,3.2,0,.2);cyl(mat('#1f8a45',.35),(0,0,.25),1.75,.5,.22);cyl(white,(0,0,.33),1.6,.46,.16);cyl(mat('#ff5a5f',.4),(0,0,.4),1.46,.42,.12)
        for k in range(9):
            a=k/9*math.tau+.2;ball(ink,(1.13*math.cos(a),1.13*math.sin(a),.62),.09,(1,1.5,.5))
    if NAME=='f-boat':
        view(50,5.2,3.4,0,.3);n=72;v=[];f=[];g=[]
        for i in range(n):
            a=i/n*math.tau;x,y=2.05*math.copysign(abs(math.cos(a))**.7,math.cos(a)),1.05*math.copysign(abs(math.sin(a))**.7,math.sin(a));nx,ny=math.cos(a)*1.05,math.sin(a)*1.6;l=math.hypot(nx,ny);nx/=l;ny/=l
            for j in range(16):b=j/16*math.tau;v.append((x+nx*.36*math.cos(b),y+ny*.36*math.cos(b),.36+.36*math.sin(b)))
        for i in range(n):
            for j in range(16):f.append((i*16+j,((i+1)%n)*16+j,((i+1)%n)*16+(j+1)%16,i*16+(j+1)%16))
        mesh(v,f,yel,0,True);cube(red,(0,0,.2),(3.9,1.9,.3),.1)
    go(NAME)
elif NAME=='pool':
    # one long pool, moving right. 108 units long, 3.2 a tier, tier 1 in the middle of 7
    LEN=108;ALL=115.2;w0=ALL/PARTS;view(50,w0,24,(PART+.5)*w0,0);X0,X1=PART*w0-5,(PART+1)*w0+5;PY=6.9/SN;R=random.Random(3)
    dk=tiles('#f7e6cc','#f2dcba','#e6cba3',1.6,.6);dark=mat('#1390c9',.3)
    a,b=2.2,LEN-2.2;mx=(X0+X1)/2;ww=X1-X0
    cube(w,(LEN/2,0,-.62),(b-a,2*PY,.2),0)
    for q in(1,-1):cube(dk,(LEN/2,q*(PY+9),-.3),(LEN+60,18,.6),0);cube(white,(LEN/2,q*(PY+.05),.05),(b-a+.6,.7,.3),.12);cube(tiles('#1f6dff','#3b82ff','#e8f4ff',.45),(LEN/2,q*(PY-.3),-.32),(b-a-.2,.08,.6),0)
    cube(dk,(a-8,0,-.3),(16,2*PY+1,.58),0);cube(dk,(b+8,0,-.3),(16,2*PY+1,.58),0)
    for x in(a,b):cube(white,(x,0,.05),(.7,2*PY+.7,.3),.12)
    for x in(a,b):
        for q in(1,-1):cube(white,(x,q*(PY+.05),-.12),(.72,.72,.66),.12)
    # the rope between the free side and the pass side
    x=a+.5
    while x<b-5.6:
        if X0<x<X1:cyl(red if int((x-a)*2)%6<3 else white,(x,0,-.36),.2,.44,.06,(0,math.pi/2,0),v=20)
        x+=.5
    I=lambda x:X0-3<x<X1+3
    tow=[pink,yel,teal,red,blue]
    def towel(x,y,m,r=0,m2=white):
        g=[cube(m,(0,0,.05),(1.7,3.1,.08),.03)]+[cube(m2,(0,k,.1),(1.7,.28,.03),0) for k in(-1.1,1.1)];grp(g,(x,y,0),(0,0,r))
    def lounge(x,y,r,tw):bed(x,y,r,tw)
    def duck(x,y,r):
        g=[ball(yel,(0,0,.3),.62,(1.25,1,.75)),ball(yel,(.55,0,1.0),.4),ball(ink,(.83,.2,1.1),.07),ball(ink,(.83,-.2,1.1),.07),cyl(mat('#ff8a1f',.4),(1.0,0,.93),.17,.3,.03,(0,math.pi/2,0),r2=.08)];grp(g,(x,y,-.45),(0,0,r))
    T=PY+.6
    # back side: palms, umbrellas, loungers, the snack shack, a lifeguard chair
    for i in range(0,28):
        x=2+i*4.0
        if not I(x):continue
        k=i%7
        if k in(0,4):umb(x,T+3.4,(red,pink,yel,blue)[i%4],white,4.2,2.4);lounge(x-1.5,T+2.0,0,tow[i%5]);lounge(x+1.6,T+2.0,0,tow[(i+2)%5])
        elif k in(2,):palm(x,T+2.6,6.0,2.8)
        elif k==5:palm(x+.6,T+4.2,7,2.8);bball((x-1.3,T+1.1,.55),.55)
        elif k==1:towel(x+.6,T+2.1,tow[i%5],.12)
        elif k==3:
            g=[]
            for p in(-.55,.55):
                for q in(-.5,.5):g.append(cyl(white,(p*1.15,q*1.15,1.1),.09,2.3,.02,(q*-.12,p*.12,0),v=16))
            for z in(.5,1.1,1.7):g.append(cube(white,(0,-.62,z),(1.2,.1,.12),.03))
            g+=[cube(white,(0,0,2.25),(1.5,1.3,.16),.05),cube(red,(0,.6,3.0),(1.4,.14,1.4),.06),cube(red,(0,0,2.4),(1.3,1.1,.12),.05)];grp(g,(x,T+1.6,0),(0,0,-.1),1.15)
        elif k==6:cube(teal,(x,T+1.5,.6),(1.7,1.1,1.1),.12);cube(white,(x,T+1.5,1.22),(1.85,1.2,.28),.1);ring((x+1.9,T+1.4,.3),.75,.27,(red,white))
    # near side: low things only, so nothing covers the water
    for i in range(0,28):
        x=3.4+i*4.0
        if not I(x):continue
        k=i%5
        if k==0:towel(x,-T-2.4,tow[(i//5+3)%5],-.1);bball((x+1.9,-T-1.5,.5),.5)
        elif k==1:lounge(x,-T-3.0,math.pi+.1,tow[(i//5+1)%5])
        elif k==2:ring((x,-T-1.7,.3),.8,.28,(pink,white))
        elif k==3:towel(x-.4,-T-2.3,tow[(i//5)%5],.14,yel if i//5%5!=1 else white);
        elif k==4:umb(x,-T-6.2,(teal,yel,red)[i%3],white,2.4,2.3)
    # small things in the water, away from the rewards
    for x,m in((26.5,0),(62,0)):
        if I(x):duck(x,.9,.3)
    # steps in at the start
    if PART==0:
        for q in(-.8,.8):
            cyl(steel,(a+.1,3.2+q,.7),.09,1.5,0,v=16);cyl(steel,(a+1.0,3.2+q,.3),.09,1.9,0,v=16);cyl(steel,(a+.55,3.2+q,1.42),.09,.95,.03,(0,math.pi/2,0),v=16)
        for z in(-.5,0):cyl(steel,(a+1.0,3.2,z),.07,1.6,0,(math.pi/2,0,0),v=12)
    # the far end: a giant red cup on its side pours into the pool
    if (PART+1)*w0>LEN-22:
        cr=mat('#e02a1a',.3,coat=.4);H,r1,r2=6.4,2.1,3.1
        pr=[(0,0),(r1,0),(r1+.05,.2),(2.3,1.2),(2.38,1.3),(2.5,2.4),(2.58,2.5),(2.75,3.8),(2.83,3.9),(r2,H),(r2+.16,H+.05),(r2+.2,H+.2),(r2+.06,H+.3),(r2-.1,H+.16),(r2-.16,H-.1)]
        g=[lathe(pr,cr),lathe([(r2-.12,H+.1),(2.6,3.6),(2.2,1),(1.9,.4),(0,.4)],white)];grp(g,(LEN+2.6,0,3.3),(0,-math.radians(84),0),1.0)
        v=[];f=[];x0=LEN-2.6
        for i in range(17):
            t=i/16;xx=x0-(0 if t<.2 else 3.0*(t-.2)/.8)+(.2-min(t,.2))*8;zz=.95-(0 if t<.2 else 1.5*((t-.2)/.8)**2)
            for j in range(13):q=(j/12-.5)*2;v.append((xx,q*1.9*(1-.1*t),zz+.7*q*q*(1-min(1,t*2))))
        for i in range(16):
            for j in range(12):f.append((i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j))
        o=mesh(v,f,mat('#8fe3fb',.12),0,True);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.25
        for i in range(60):ball(foam,(x0-3.0+R.uniform(-.9,.6),R.uniform(-2.5,2.5),R.uniform(-.55,-.2)),R.uniform(.25,.52))
    go(f'pool-{PART}')
elif NAME=='board':
    # 5 across and 6 up, in a path that winds up the board. 40 px a unit; the board is 9.3 wide
    view(52,14,25);cl=mat('#1553c9',.6)
    cube(cl,(0,0,-1),(40,60,1),0)
    CW,CH=1.74,2.6/SN;bw,bh=9.3,6*CH+.7;yb=.95/SN
    cube(white,(0,yb,-.28),(bw,bh,.5),.16);cube(mat('#17a5dc',.35),(0,yb,-.02),(bw-.36,bh-.36,.1),.04)
    col=['#ffd23c','#ff9d3c','#ff6f9f','#c86bd6','#5f7cf0','#23b7a4']
    pos=lambda n:((( n%5) if (n//5)%2==0 else 4-n%5)-2,n//5)
    for n in range(30):
        i,r=pos(n);x=i*CW;y=yb+(r-2.5)*CH;m=mat(col[r],.4);cube(m,(x,y,.2),(CW-.13,CH-.24,.7),.12)
        if n<29:
            i2,r2=pos(n+1);x2,y2=i2*CW,yb+(r2-2.5)*CH;cube(white,((x+x2)/2,(y+y2)/2,.06),(.5,.5,.5) if r==r2 else (.5,.7,.5),.04)
    die(white,ink,(3.35,-11.1,.65),(0,0,.5),1.3);die(mat('#e02a1a',.3),white,(1.75,-11.4,.5),(0,0,-.35),1.0)
    go('board')
elif NAME=='frame':
    # the front of a vending machine, 9.75 x 21.1, with a hole where the shelves are
    view(0,9.75,21.1);bl=mat('#1f6dff',.32,coat=.4);pk=mat('#ff6f9f',.35,coat=.3)
    s.world.node_tree.nodes[0]
    hw=4.875;x1=4.33;zt,zb=7.75,-6.1
    for a in(-1,1):cube(bl,(a*(hw+x1)/2,0,(zt+zb)/2),(hw-x1+.1,1.6,zt-zb+.4),.12)
    cube(bl,(0,0,(10.55+zt)/2),(9.75,1.6,10.55-zt),.14);cube(bl,(0,0,(-10.55+zb)/2),(9.75,1.6,zb+10.55),.14)
    for z in(zt,zb):cube(steel,(0,-.78,z),(8.9,.2,.16),.05)
    for a in(-1,1):cube(steel,(a*x1,-.78,(zt+zb)/2),(.16,.2,zt-zb+.16),.05)
    # a striped awning over the window
    for i in range(10):
        x=-4.4+i*.98;m=mat('#e02a1a',.4) if i%2 else white
        cube(m,(x,-1.25,zt+.45),(.98,1.5,.14),.03,(.62,0,0));cyl(m,(x,-1.86,zt-.02),.49,.12,.03,(math.pi/2,0,0),v=40)
    # the tray the reward drops into
    cube(ink,(0,-.75,-7.35),(6.2,.3,1.7),.12);cube(steel,(0,-.95,-6.45),(6.6,.3,.2),.06);cube(steel,(0,-1.0,-8.25),(6.6,.5,.2),.06);cube(mat('#28345a',.25,coat=.5),(0,-.9,-6.95),(6.0,.08,.85),.04)
    for a in(-1,1):cube(steel,(a*3.25,-.95,-7.35),(.2,.3,1.9),.06)
    for k in range(3):cube(yel if k<2 else red,(4.02,-.85,-6.75-k*.55),(.6,.2,.36),.08)
    cube(ink,(-4.02,-.82,-6.95),(.5,.16,.9),.08);cube(steel,(-4.02,-.92,-6.95),(.12,.1,.6),.02)
    go('frame')
elif NAME=='shelf':
    # one shelf, 9.75 wide and 3.3 high, repeated 30 times: back wall, steel wire coils, the shelf's lip
    view(15,9.75,3.3,0,1.25);bk=mat('#bfe6f7',.7)
    cube(bk,(0,2.6,2),(12,.2,9),0);cube(mat('#e9f3fb',.4),(0,1.0,-.1),(12,3.4,.14),.03);cube(white,(0,-.72,-.12),(12,.12,.56),.05)
    for cx in(-2.75,2.75):
        P=[]
        for i in range(241):
            t=i/240;a=t*math.tau*4;P.append((cx+1.0*math.cos(a),-.3+2.5*t,1.02+.98*math.sin(a)))
        cv=bpy.data.curves.new('c','CURVE');cv.dimensions='3D';cv.bevel_depth=.075;sp=cv.splines.new('POLY');sp.points.add(len(P)-1)
        for i,p in enumerate(P):sp.points[i].co=(*p,1)
        o=bpy.data.objects.new('c',cv);s.collection.objects.link(o);o.data.materials.append(steel)
    go('shelf')
