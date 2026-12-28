from kit import *
W='#fffaf0';K='#1d1512'
def wd(l=(0,0,0),r=(.12,0,.6),s=1,bev=.15):return die(mat(W,.3,coat=.4),mat(K,.4),l,r,s,bev)
def scene(bg,floor=None,z=-1.2,cam=(0,-9,2.6),look=(0,0,0),lens=62):
    s=reset();s.render.film_transparent=False;s.render.resolution_x=360;s.render.resolution_y=480;s.cycles.samples=48
    b=mat(bg,.9);f=mat(floor or bg,.85)
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,z));fin(f,0,False)
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,7,0),rotation=(math.pi/2,0,0));fin(b,0,False)
    c=s.camera;c.location=cam;c.data.lens=lens;c.rotation_euler=(Vector(look)-c.location).to_track_quat('-Z','Y').to_euler();return s
def flame(c,s,l,rz=0,e=.6):
    p=[(math.sin(math.pi*(i/18)**.55)*.5*(1-i/18*.2),i/18*2.6) for i in range(19)];o=lathe(p,mat(c,.5,emit=e));o.scale=(s,s*.6,s);o.location=l;o.rotation_euler=(0,rz,0)
    for v in o.data.vertices:v.co.x+=math.sin(v.co.z*2.6)*.16*v.co.z
    return o
def cup(l=(0,0,0),s=1,r=(0,0,0)):
    m=mat('#e02a1a',.3,coat=.5);w=mat('#fffaf0',.4);o=[lathe([(0,0),(.6,0),(.68,.5),(.70,.52),(.78,1.1),(.8,1.12),(.87,1.72)],m),tor(w,(0,0,1.74),.86,.055),lathe([(.84,1.7),(.55,.1),(0,.1)],w)];return grp(o,l,r,s)
C={}
def reg(f):C[f.__name__]=f;return f
@reg
def fireball():
    s=scene('#8e1410',z=-9,look=(0,0,.35))
    for c,k,l,r in[('#ff4a12',1.75,(.55,.9,-.4),.42),('#ff4a12',1.35,(-.65,.8,-.5),.05),('#ff4a12',1.3,(1.1,.8,-.7),.75),('#ff8a14',1.35,(.35,.5,-.35),.4),('#ff8a14',1.05,(-.4,.45,-.45),.1),('#ffd21f',.95,(.2,.2,-.2),.36)]:flame(c,k,l,r,.9)
    wd((-.25,-.9,-.65),(.35,.35,.75),1.5)
    for x,z,r in[(-1.3,1.6,.09),(1.45,.4,.07),(-1.45,.3,.06),(1.3,2.3,.08),(-.8,2.4,.06)]:ball(mat('#ffb01f',emit=1.2),(x,0,z),r)
    return s
@reg
def pots():
    s=scene('#f2a11d','#f2a11d',cam=(0,-8,5),look=(0,0,.15));st=mat('#c3cbd2',.22,metal=.75);k=mat('#22262b',.4)
    lathe([(0,-1.2),(1.2,-1.2),(1.32,-1.08),(1.32,.35),(1.42,.4),(1.42,.48),(1.26,.48),(1.24,-1)],st);cyl(mat('#49bfe8',.08,coat=1),(0,0,.2),1.25,.05,0)
    for x in(-1,1):o=tor(k,(x*1.42,0,.0),.28,.085,(0,0,0));o.scale=(1,1.25,1)
    wd((.1,-.1,1.35),(.5,.5,.5),.85)
    for a in range(9):
        t=a/9*6.28;b=ball(mat('#7fd9f7',.08,coat=1),(.1+math.cos(t)*.62,math.sin(t)*.62,.55+.18*(a%3)),.11+.04*(a%2),(1,1,1.5))
    tor(mat('#d8f5ff',.1),(.1,-.1,.24),.55,.05);return s
@reg
def drop():
    s=scene('#d9471f','#e9b872',z=-1,cam=(0,-6.5,6.2),look=(0,0,.1));dk=mat('#5d3417',.9)
    for i in range(9):
        a=i/9*6.28+.2;r=1.35+.45*(i%2);o=mesh([(math.cos(a-.16)*.5,math.sin(a-.16)*.5,-.985),(math.cos(a+.16)*.5,math.sin(a+.16)*.5,-.985),(math.cos(a+.06)*r*1.15,math.sin(a+.06)*r*1.15,-.985)],[(0,1,2)],dk)
        b=cube(mat('#d79a4c',.8),(math.cos(a)*(1.25+.2*(i%3)),math.sin(a)*1.25,-.6+.33*(i%3)),(.34,.16,.12),.02,(i,i*2,i))
    cyl(dk,(0,0,-1),.8,.04,0);wd((0,0,-.25),(.45,.35,.7),1.5)
    return s
@reg
def ghost():
    s=scene('#c2266f','#9c1a57',look=(0,0,.12))
    # a die wearing a bed sheet
    n=96;P=[]
    m=mat('#ffffff',.75);v=[];f=[];rows=26
    for j in range(rows+1):
        t=j/rows
        for i in range(n):
            a=i/n*math.tau;c,q=math.cos(a),math.sin(a);p=5;sq=(abs(c)**p+abs(q)**p)**(-1/p)
            if t<.35:
                u=t/.35;r=.85*math.sin(u*math.pi/2)**.8*sq;z=1.0-.16*(1-math.cos(u*math.pi/2))
            else:
                u=(t-.35)/.65;r=.85*sq*(1-u*.12)+u*(.30+.13*math.sin(a*9));z=.84-u*1.95+.09*u*math.sin(a*9+1)
            v.append((r*c,r*q,z))
    for j in range(rows):
        for i in range(n):k=(i+1)%n;f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    o=mesh(v,f,m,0,True);L=[o];kk=mat('#17121d',.4)
    for x in(-.33,.33):L.append(ball(kk,(x,-.87,.38),1,(.15,.07,.2)))
    L.append(ball(kk,(0,-.89,-.08),1,(.14,.07,.17)));grp(L,(0,0,.3),(-.05,.1,.28),1.15)
    for x,z,r in[(-1.35,1.6,.1),(1.4,1.9,.07),(1.5,.3,.09),(-1.5,.2,.06)]:cube(mat('#ffd21f',emit=.7),(x,1,z),(r*2,)*3,.03,(.5,.5,.5))
    return s
@reg
def slowmo():
    s=scene('#1b86b8','#4aa84a',z=-1.15,cam=(0,-9,2.2),look=(0,0,.05));g=mat('#f0b46a',.4,coat=.3)
    pts=[(-1.55,-.95,.17),(-1.2,-.92,.25),(-.8,-.88,.31),(-.3,-.86,.34),(.2,-.86,.35),(.65,-.82,.35),(.95,-.6,.34),(1.1,-.25,.33),(1.15,.05,.36)]
    mb=bpy.data.metaballs.new('b');mb.resolution=.07;mb.render_resolution=.05;o=bpy.data.objects.new('b',mb);bpy.context.scene.collection.objects.link(o)
    for i in range(len(pts)-1):
        for k in range(4):
            u=k/4;p=[pts[i][q]*(1-u)+pts[i+1][q]*u for q in range(3)];e=mb.elements.new();e.co=(p[0],0,p[1]);e.radius=p[2]*1.75
    mb.materials.append(g)
    for y in(-.16,.2):
        c=cyl(g,(1.25+y*.5,y,.6),.055,.7,.02,(0,.22,0));ball(mat('#fff'+'fff',.2),(1.33+y*.5,y-.02,1.0),.2);ball(mat(K,.2),(1.42+y*.5,y-.16,1.0),.09)
    wd((-.35,0,.28),(.0,-.16,.42),1.5,.2)
    for i in range(7):o=cube(mat('#36903a',.8),(-2+i*.7,-1.2+.5*(i%2),-1.0),(.06,.03,.5),.01,(0,.3*((i%3)-1),0))
    return s
@reg
def hands():
    s=scene('#1766c2','#1766c2',z=-5,look=(0,0,.1));r=mat('#ffc814',.55);d=mat('#e09a00',.6)
    def hand(x,sg,rz):
        L=[ball(r,(0,0,0),1,(.62,.3,.66))]
        for a,l,q in[(.38,.62,.19),(.12,.85,.21),(-.14,.85,.21),(-.4,.66,.19)]:
            px,pz=math.sin(a)*.5,math.cos(a)*.5
            for i in range(30):t=i/29*l;L.append(ball(r,(px+math.sin(a)*t,-.12*t*t,pz+math.cos(a)*t),q))
        for i in range(26):t=i/25*.62;L.append(ball(r,(sg*(.42+t*.75),-.1-.25*t,-.18+t*.6),.21))
        L.append(cyl(mat('#e02a1a',.5),(0,.02,-.72),.44,.34,.08));return grp(L,(x,0,-.55),(-.15,rz,0),1.3)
    hand(-.95,1,-.22);hand(.95,-1,.22);wd((0,-.75,.35),(.3,.4,.6),.95)
    return s
@reg
def lids():
    s=scene('#12a08f','#0f8f80',z=-1.45,cam=(0,-9,3.4),look=(0,0,.2));cup((0,0,-1.45),1.12)
    w=mat('#ffffff',.3,coat=.4);lathe([(0,.72),(.72,.72),(.78,.66),(.8,.52),(1.06,.52),(1.09,.46),(1.09,.32),(1.0,.32)],w)
    y=mat('#ffd21f',.5,emit=.35)
    st=[(math.sin(i*math.pi/8)*(1.0 if i%2==0 else .5),math.cos(i*math.pi/8)*(1.0 if i%2==0 else .5)) for i in range(16)];o=ext([(a*.95,b*.95) for a,b in st],.1,y,.02,(math.pi/2,.1,0),(.15,.5,1.2))
    wd((.15,-.1,1.35),(.5,.6,.4),.95);return s
@reg
def second():
    s=scene('#5648e0','#4438c4',z=-1.5,cam=(0,-9,2.4),look=(0,0,.15));m=mat('#d5dbe0',.2,metal=.7)
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=.085;cu.bevel_resolution=6;p=cu.splines.new('POLY');N=300;p.points.add(N-1)
    for i in range(N):t=i/(N-1);p.points[i].co=(math.cos(t*32)*.55+t*t*.2,math.sin(t*32)*.55,-1.4+t*1.75,1)
    o=bpy.data.objects.new('c',cu);bpy.context.scene.collection.objects.link(o);cu.materials.append(m);cyl(mat('#ffc814',.4),(0,0,-1.45),.95,.18,.05)
    e=wd((.25,0,1.02),(.1,.22,.62),1.45);t=mat('#f3b98a',.7);u=mat('#e39f6c',.8)
    for rot in(.6,-.6):
        a=cube(t,(-.0,-.525,.0),(.78,.03,.2),.09,(0,rot,0));a.parent=e;b=cube(u,(0,-.535,0),(.2,.035,.19),.02,(0,rot,0));b.parent=e
    return s
if __name__=='__main__':
    for k in(sys.argv[1:] or C):s=C[k]();shot('c_'+k,s);print('did',k,flush=True)
