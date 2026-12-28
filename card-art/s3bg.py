# Soft scenes behind the stickers. Same light and materials, colors kept close to the card's own so the sticker stays in front.
import sys;sys.path.insert(0,'/tmp/m/r2')
from s3d import *
R=random.Random
def flat(c):
    m=bpy.data.materials.new('f');m.use_nodes=True;nt=m.node_tree;o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL');e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=hexc(c);nt.links.new(e.outputs[0],o.inputs[0]);return m
def soft(c):return mat(c,.6,coat=.12)
def disc(m,l,r):
    o=cyl(m,l,r,.3,.1,(math.pi/2,0,0),v=128);return o
def sky(c,ray=None,at=(0,3.2),n=22,off=0):
    mesh([(-30,30,-20),(30,30,-20),(30,30,30),(-30,30,30)],[(0,1,2,3)],flat(c))
    if ray:
        v=[(at[0]*1.6,29.8,at[1]*1.6)];f=[]
        for i in range(n):
            for d in(0,.5):a=(i+d+off)/n*math.tau;v.append((at[0]*1.6+40*math.cos(a),29.8,at[1]*1.6+40*math.sin(a)))
            f.append((0,2*i+1,2*i+2))
        mesh(v,f,flat(ray))
def cloud(m,x,z,y=16,s=1,seed=0):
    q=R(seed);L=[ball(m,(x+(i-2)*s*.95,y+q.uniform(-.3,.3),z+(1.05-.42*abs(i-2)+q.uniform(-.1,.25))*s*.6),s*(1.05-.2*abs(i-2)+q.uniform(-.05,.1))) for i in range(5)]
    L.append(ball(m,(x,y,z),s,(2.5,.8,.5)));return join(L,m,.09*s,5)
def ground(m,z=0,y0=-8,y1=26):return mesh([(-30,y0,z),(30,y0,z),(30,y1,z),(-30,y1,z)],[(0,1,2,3)],m)
def boards(c1,c2,z=0,y1=7):
    A=[soft(c1),soft(c2)]
    for i in range(-9,10):cube(A[i%2],(i*1.0,y1-9,z-.12),(.98,18,.24),.03)
def fence(m,y,h=1.7,z=0,w=.62):
    n=int(9/w)
    for i in range(-n,n+1):ext([(-w*.38,0),(w*.38,0),(w*.38,h-.25),(0,h),(-w*.38,h-.25)],.12,m,.03,l=(i*w,y,z))
    for k in(.3,.72):cube(m,(0,y+.12,z+h*k),(22,.1,.16),.03)
def pine(m,x,y,s=1,z=0):
    for i in range(4):cyl(m,(x,y,z+(.9+i*.85)*s),(1.15-.25*i)*s,1.35*s,.06,r2=.05*s,v=40)
    cyl(m,(x,y,z+.2*s),.16*s,.6*s)
def tree(m,t,x,y,s=1,z=0,seed=1):
    q=R(seed);cyl(t,(x,y,z+.9*s),.16*s,1.8*s);join([ball(m,(x+q.uniform(-.7,.7)*s,y+q.uniform(-.4,.4)*s,z+(2.3+q.uniform(-.4,.7))*s),q.uniform(.6,.85)*s) for _ in range(7)],m,.07*s,4)
def hill(m,x,y,rx,rz):ball(m,(x,y,-.1),1,(rx,rx*.6,rz))
def star(m,x,z,r,y=22):
    P=[(r*(1 if i%2==0 else .34)*math.cos(i*math.pi/4+math.pi/2),r*(1 if i%2==0 else .34)*math.sin(i*math.pi/4+math.pi/2)) for i in range(8)];ext(P,.12,m,.03,l=(x,y,z))
def cup(x,y,c,z=0,s=1,rim=WHITE):
    lathe2([(0,z),(.5*s,z),(.56*s,z+.45*s),(.6*s,z+.46*s),(.72*s,z+1.4*s)],soft(c),(x,y,0),64);tor(soft(rim),(x,y,z+1.4*s),.72*s,.06*s);cyl(soft('#7fc4f5'),(x,y,z+1.25*s),.68*s,.04)
def tuft(m,x,y,s=.3):
    for d in(-.35,0,.35):cyl(m,(x+d*s*.6,y,s*.5),s*.16,s*1.1,0,(0,d,0),0.01,12)
def flower(x,y,c,s=1):
    cyl(soft('#2f9e3a'),(x,y,.3*s),.04*s,.6*s)
    for i in range(6):a=i/6*math.tau;ball(soft(c),(x+.17*s*math.cos(a),y-.02,.66*s+.17*s*math.sin(a)),.12*s,(1,.5,1))
    ball(soft('#ffc814'),(x,y-.08*s,.66*s),.1*s)
def lights(y,z,sag,m,g,n=9):
    P=[(-5.5+11*i/40,y,z-sag*(1-((i/40)*2-1)**2)) for i in range(41)];tube(P[::4],.03,m,res=4)
    for i in range(2,40,4):ball(g,(P[i][0],y,P[i][2]-.17),.15,(1,1,1.2))
def fireball():
    sky('#6a2bd0','#7a3ae0',(0,2.2));disc(soft('#ff9a3c'),(0,24,3.6),4.2);c=soft('#8f5bea');cloud(c,-5.6,3.6,18,1.25,1);cloud(c,5.8,5.4,18,1.2,2);cloud(c,4.9,1.6,15,.9,3);hill(soft('#4c1aa8'),-5,17,6,2);hill(soft('#4c1aa8'),6,18,6.5,1.6)
    boards('#5a21b8','#5220ab',0);cup(-3.1,3.5,'#c22a4c');cup(3.1,3.5,'#c22a4c')
def pots():
    sky('#ff8412','#ff951f',(0,3));disc(soft('#ffd25a'),(0,24,5.2),4.4);c=soft('#ffc07a');cloud(c,-5.4,6.6,18,1.15,4);cloud(c,5.6,7.4,18,1.1,5);tree(soft('#e06a08'),soft('#c95a00'),-4.6,11,1.5,0,3);tree(soft('#e06a08'),soft('#c95a00'),4.8,12,1.6,0,4)
    fence(soft('#ffb35c'),9);ground(soft('#f0740a'),0,4.4);boards('#e8690c','#dc600a',0,5);ground(soft('#b84a02'),-.1,-8,6)
def drop():
    sky('#12b0c6','#22bdd1',(0,4));c=soft('#a4ecf4')
    for x,z,y,s,k in((-4.2,8.4,18,1.1,1),(4.8,6.3,18,1.25,2),(-5.0,4.0,16,1.1,3),(4.4,1.8,14,.95,4),(-3.6,.9,12,.85,5)):cloud(c,x,z,y,s,k)
    for x,rx,rz,cc in((-6,7,2.0,'#0b98a6'),(6,8,1.5,'#0b98a6'),(0,9,.8,'#0fa58f')):hill(soft(cc),x,20,rx,rz)
    ground(soft('#0fa58f'));fence(soft('#8fe0d2'),15,.9,0,.4)
    for i in range(7):tree(soft('#0a8576'),soft('#0a6b60'),-6+i*2.1,17,.55,0,i)
def ghost():
    sky('#35104f','#3c145a',(1.0,4.6));disc(soft('#e9d9a0'),(1.6,24,8.0),2.6);st=soft('#b99ad6')
    for x,z,r in((-4.6,9.2,.35),(-2.4,7.4,.22),(-5.4,6.2,.2),(5.6,9.6,.25),(5.4,5.6,.3),(-.9,9.9,.2)):star(st,x,z,r)
    p=soft('#271040')
    for x,s in((-6.2,1.7),(-4.3,1.25),(-2.7,.95),(3.2,1.0),(4.7,1.45),(6.4,1.8)):pine(p,x,14,s)
    fence(soft('#6b4a8c'),8,1.5);ground(soft('#46215f'))
    q=R(4)
    for _ in range(26):tuft(soft('#5a3178'),q.uniform(-4,4),q.uniform(-2,7),.42)
def zigzag():
    sky('#ee2f8c','#f5439a',(1.5,7),18);c=soft('#b3156a');d=soft('#cf2280')
    for x,z,y,s,k,m in((-4.6,9.0,16,1.6,1,c),(.2,10.0,17,1.7,2,c),(4.9,9.2,16,1.6,3,c),(-5.4,5.8,18,1.0,4,d),(5.6,5.2,18,1.0,5,d)):cloud(m,x,z,y,s,k)
    hill(soft('#c21f78'),-5,18,7,1.9);hill(soft('#c21f78'),5,19,7,2.4);boards('#a81463','#9c115b',0);cup(-3.1,4.2,'#d8213c');cup(3.1,4.2,'#d8213c')
def slowmo():
    sky('#3fa9f8','#52b4fb',(-2,5));disc(soft('#ffe07a'),(3.6,24,8.6),1.7);c=soft('#c9e8ff');cloud(c,-4.4,7.6,18,1.2,1);cloud(c,4.4,5.2,18,1.0,3)
    hill(soft('#4fb98a'),-4,20,8,2.6);hill(soft('#43ab7d'),6,19,8,2.0);fence(soft('#e6f3ff'),9);ground(soft('#59bf86'))
    for i in range(6):cyl(soft('#b9d3e6'),((i%2)*1.5-.75,-3+i*1.75,.03),1.05,.1,.04,v=48).scale=(1.25,.8,1)
    for x,y,k in((-3.2,3.5,'#ff6f91'),(-2.5,5.2,'#fffaf0'),(3.0,3.2,'#ff9a3c'),(2.6,5.4,'#ff6f91'),(-3.7,6.3,'#ff9a3c'),(3.6,6.4,'#fffaf0')):flower(x,y,k,1.35)
def hands():
    sky('#ffcf1f','#ffd93f',(0,6))
    st=[soft('#f0a80c'),soft('#e69c06')];q=R(7);H=[soft(c) for c in('#ffb84a','#f7941d','#e8820e','#ffd98a')]
    for i in range(6):
        y=9+i*1.15;z=.5+i*.95;cube(st[i%2],(0,y,z-.45),(26,1.15,.95),.04)
        for j in range(-9,10):
            x=j*.95+(i%2)*.47+q.uniform(-.12,.12);m=H[q.randrange(4)];ball(m,(x,y-.2,z+.95),.27);ball(H[q.randrange(4)],(x,y-.2,z+.4),.36,(1,.7,1.05))
            if q.random()<.35:cyl(m,(x+.3,y-.25,z+1.0),.07,.7,.02,(0,.3,0))
    for x in(-4.6,4.6):
        cyl(soft('#d98a00'),(x,18,5),.16,10)
        for a in range(3):
            for b in range(2):ball(soft('#fff6cf'),(x-.75+a*.75,17.8,9.3+b*.75),.33,(1,.5,1))
    ground(soft('#7db82a'));
    for i in range(-4,5):cube(soft('#8cc636'),(i*2.4,2,.0),(1.2,20,.02),0)
def dive():
    sky('#0c9f7c','#18ac88',(3,3.4));disc(soft('#ffe07a'),(3.4,24,4.6),2.1);c=soft('#8fe0c4');cloud(c,-4.4,8.4,18,1.2,2);cloud(c,3.9,8.9,18,1.0,6);cloud(c,-4.9,4.9,17,.9,3)
    g=soft('#087a5c')
    for i in range(9):ball(g,(-7+i*1.75,12,.5),1.25,(1,.7,1))
    fence(soft('#c8f0e0'),9.5,1.5);ground(soft('#0b8a62'));q=R(3)
    for _ in range(46):tuft(soft('#12a274'),q.uniform(-4.5,4.5),q.uniform(-3,8),.4)
def tramp():
    sky('#8fdc22','#9ee63a',(0,6));c=soft('#dcf7ae');cloud(c,-4.3,8.8,20,1.1,2);cloud(c,4.5,9.3,20,1.0,4)
    w=soft('#c9ef8a');f=soft('#5da812');cube(w,(0,17,1.9),(7.4,3,3.8),.05);ext([(-4.4,0),(4.4,0),(0,2.7)],3.6,f,.06,l=(0,17,3.8))
    for x in(-2.4,0,2.4):cube(soft('#fbffe8'),(x,15.4,2.1),(1.25,.2,1.6),.04);cube(f,(x,15.28,2.1),(1.0,.1,1.35),.02)
    tree(soft('#64b517'),soft('#4f9410'),-5.2,13,1.75,0,2);tree(soft('#64b517'),soft('#4f9410'),5.4,13,1.85,0,5);fence(soft('#e8fbc4'),9.5,1.25);ground(soft('#73c41c'));q=R(5)
    for _ in range(34):tuft(soft('#86d62c'),q.uniform(-4.5,4.5),q.uniform(-3,8),.36)
def lids():
    sky('#827cf0','#8f8af5',(0,5));c=soft('#b9b5fb');cloud(c,-4.6,6.6,18,1.0,1);cloud(c,4.7,5.6,18,1.1,2)
    w=soft('#a7a2fa');f=soft('#5b54cf')
    for x in(-5.2,5.2):cube(w,(x,10,4.5),(.8,.8,10),.05)
    g=mat('#fff0a8',.4,emit=1.3);lights(9,8.9,1.5,f,g);lights(11,10.2,1.2,f,g)
    tree(f,f,-3.1,16,1.4,0,3);tree(f,f,3.3,16,1.5,0,6);fence(w,10,1.6);boards('#655ede','#5d56d6',0,6);cup(-3.0,4.6,'#c93a5a');cup(3.0,4.6,'#c93a5a')
B=dict(fireball=fireball,pots=pots,drop=drop,ghost=ghost,zigzag=zigzag,slowmo=slowmo,hands=hands,dive=dive,tramp=tramp,lids=lids)
if __name__=='__main__':
    q=int(sys.argv[1])
    for k in sys.argv[2:]:
        s=setup(768*q//100,900*q//100,16 if q<60 else 40);s.render.film_transparent=False;s.render.threads_mode='FIXED';s.render.threads=2 if q<60 else 4
        c=s.camera;c.data.type='PERSP';c.data.sensor_fit='VERTICAL';c.data.lens=46;c.location=(0,-9.5,2.9);c.rotation_euler=(math.radians(91.5),0,0)
        for o in[o for o in bpy.data.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
        l=bpy.data.lights.new('s','SUN');l.energy=2.6;l.angle=.25;l.color=(1,.95,.86);o=bpy.data.objects.new('s',l);s.collection.objects.link(o);o.rotation_euler=(math.radians(52),0,math.radians(-32))
        s.render.filepath=f'/tmp/m/r2/s3d/bg-{k}.png';B[k]();bpy.ops.render.render(write_still=True)
