"""Sand fencing, folded parasols and the palms beyond the banks."""
import math
import random
import bmesh
import numpy as np
from kit import V,lin,box,tube,ball,join,obj,material
from coast import dune

def fence(soft):
    rng=random.Random(156)
    parts=[]
    def section(path):
        anchors=[]
        for x,z in path:
            base=V((x,dune(x,z),z))
            anchors.append(base)
            parts.append(tube([base-V((0,.24,0)),base+V((rng.uniform(-.07,.07),rng.uniform(2.5,2.81),.034))],
                              [.109,.094],'#baa590',7,smooth=False))
        for a,b in zip(anchors,anchors[1:]):
            d=b-a
            yaw=math.atan2(-d.z,d.x)
            side=V((math.sin(yaw),0,math.cos(yaw)))
            count=round(d.length/.415)
            for j in range(1,count):
                p=a+d*((j+rng.uniform(-.068,.068))/count)
                p.y=dune(p.x,p.z)
                h=rng.uniform(2.04,2.45)
                colour=rng.choice(['#cab59c','#d0b69f','#baa78e','#c4ada0','#ecd6bb','#d8c8b5'])
                parts.append(box(p+V((0,h*.5-.15,0)),(rng.uniform(.178,.242),h,.052),colour,0,
                                 (rng.uniform(-.066,.066),yaw+rng.uniform(-.215,.215),rng.uniform(-.085,.085))))
            for height in [.49,1.71]:
                pts=[]
                for t in [0,.25,.5,.75,1]:
                    p=a.lerp(b,t)+side*.042
                    p.y=dune(p.x,p.z)+height-.097*math.sin(t*math.pi)
                    pts.append(p)
                parts.append(tube(pts,.018,'#816f5f',4))
    # Leave an offset path between two short runs at the rear.
    section([(-30,14),(-25,20),(-19,24),(-12,26),(-5.5,27),(-1.8,30),(-.41,35.7)])
    section([(5.5,37),(4.6,31.4),(9.8,28.6),(16.4,28.2),(23,25),(27.4,19.2)])
    for side in [-1,1]:
        section([(side*x,z) for x,z in [(36,-16),(31,-11),(29,-5),(28,2),(30,9),(30.5,15)]])
    soft.append(join(parts,'drift fence'))

def umbrella(hard,x,z,lean,colour,seed):
    rng=random.Random(seed)
    base=V((x,dune(x,z)-.082,z))
    axis=V((lean,1,rng.uniform(-.09,.09))).normalized()
    u=axis.orthogonal().normalized()
    v=axis.cross(u)
    def point(h,a=0,r=0):
        return base+axis*h+(u*math.cos(a)+v*math.sin(a))*r
    parts=[tube([base,point(6.08)],.054,'#dbba89',9),
           tube([point(5.98),point(6.10),point(6.16)],[.119,.084,.038],'#bc8e66',10),
           ball(point(6.17),.083,'#eee0b8',2)]
    bm=bmesh.new()
    alb=bm.verts.layers.float_color.new('alb')
    rgb=lin(colour)
    # Gather the fabric between eight long ribs, with a scalloped hem.
    rings=[]
    n=48
    for h,r,fold in [(2.01,.524,.35),(2.105,.504,.37),(2.52,.387,.42),
                     (3.03,.218,.3),(3.32,.17,.1),(3.55,.224,.18),
                     (4.32,.302,.38),(5.21,.226,.3),(5.93,.11,.07),(6.015,.064,.03)]:
        ring=[]
        for k in range(n):
            a=k*math.tau/n
            pleat=.5-.5*math.cos(a*8)
            radius=r*(1-fold*pleat+.079*math.sin(a*3+1))
            hem=max(0,1-(h-2)/.94)*(.26*pleat+.094*math.sin(3*a))
            p=point(h+hem,a+.41*(h-3)*.25,radius)
            vertex=bm.verts.new(p)
            c=rgb*(1-.26*pleat)
            if h<2.09:c=c*.71+lin('#ffedce')*.29
            vertex[alb]=(*c,0)
            ring.append(vertex)
        rings.append(ring)
    for a,b in zip(rings,rings[1:]):
        for k in range(n):
            bm.faces.new([a[k-1],a[k],b[k],b[k-1]])
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    o=obj('folded canvas',bm,smooth=True)
    o.data.materials.append(material())
    parts.append(o)
    parts.append(tube([point(3.23),point(3.39)],[.196,.193],'#f4dfbb',14))
    o=join(parts,'parasol')
    o['dens']=.78
    hard.append(o)

def beach_access(hard,soft):
    fence(soft)
    for i,(x,z,lean,tint) in enumerate([
        (-7.35,21.9,-.081,'#e88164'),(10.4,23.1,.117,'#f6d098'),
        (19,-4,.054,'#d9745d'),(23.6,7.18,-.077,'#f6cf8e'),
        (-21,1.3,-.11,'#efab87'),(-25,8.8,.056,'#ffebc9')]):
        umbrella(hard,x,z,lean,tint,41+i)

def palm_cell(draw,r):
    # A feathered palm frond, split towards the tips. Binary alpha.
    for side in (-1,1):
        for k in range(37):
            v=k/37
            y=243-v*223
            length=(math.sin(math.pi*(.09+.9*v))**.68)*r.uniform(72,116)
            x=128+side*length
            end=max(7,y-r.uniform(18,53)*(1-v**3))
            level=r.randint(182,249)
            ink=(level,int(level*.935),int(level*.82))
            draw.polygon([(128,y+5),(128,y-7),(128+side*length*.51,end+(y-end)*.28-3),
                          (x,end),(128+side*length*.48,end+(y-end)*.48+4)],ink)
            draw.line((128,y,x,end),fill=(level,level,int(level*.86)),width=1)
    draw.polygon([(124,255),(128,2),(132,255)],(255,236,182))

def palms(bm,uv,tint,far):
    import bpy
    r=random.Random(639)
    trunks=bmesh.new()
    colors=trunks.verts.layers.float_color.new('alb')
    def tree(x,z,h,dx):
        origin=V((x,dune(x,z)-1.,z))
        dz=r.uniform(-1,1)
        def stem(t):
            return origin+V((dx*(1.62*t-.62*t*t),h*t,dz*t))
        spread=r.uniform(.92,1.21)
        rings=[]
        distance=math.hypot(x,z)
        haze=min(.34,max(.11,(distance-30)/140))
        mist=lin('#f2bbb0')
        for j in range(13):
            t=j/12
            radius=spread*(.219-.074*t+.099*(1-t)**8+.089*t**12)
            ring=[]
            for k in range(7):
                a=k*math.tau/7
                p=stem(t)+V((radius*math.cos(a),0,radius*math.sin(a)))
                v=trunks.verts.new(p)
                col=lin('#7c5b4d')*(.9-.44*math.cos(a)+.22*math.sin(a)+.1*(j%2))
                v[colors]=(*(col*(1-haze)+mist*haze),1)
                ring.append(v)
            rings.append(ring)
        for a,b in zip(rings,rings[1:]):
            for k in range(7):
                trunks.faces.new([a[k-1],b[k-1],b[k],a[k]])
        trunks.faces.new(rings[-1][::-1])
        # Each arch bends down its midrib. Two facets form the folded blade.
        for i in range(17):
            angle=2.4*i+r.uniform(-.33,.33)
            radial=V((math.cos(angle),0,math.sin(angle)))
            lateral=V((math.sin(angle),0,-math.cos(angle)))
            cell=12+r.randrange(4)
            length=r.uniform(3.7,5.65)*spread
            pitch=(i-6.8)*.109+r.uniform(-.23,.23)
            reach=length*(1-.32*abs(pitch))
            fall=r.uniform(.26,.52)
            dark=lin('#727951') if i<4 else lin('#476846')
            pale=lin('#a4a959') if i<4 else lin('#8fa967')
            l=(i/17+r.random()*.54)*.63
            col=(dark*(1-l)+pale*l)*(1-haze)+haze*lin('#bdc4a0')
            roll=r.uniform(-.6,.6)
            def leaf(t,s):
                drift=V((.61*t*t,0,.28*t))
                height=length*t*(pitch+fall*(1-2*t))
                p=stem(1)+radial*(reach*t)+drift+V((0,height,0))
                width=length*.23
                p+=lateral*(s*width)+V((0,width*(s*roll-.33*abs(s)),0))
                return p
            for j in range(5):
                for half in [-1,1]:
                    vs=[]
                    coords=[]
                    for q,f in [(0,0),(1,0),(1,1),(0,1)]:
                        t,s=(j+f)/5,q*half
                        p=bm.verts.new(leaf(t,s))
                        glow=(.86+.31*t+.1*half)
                        p[tint]=(*np.clip(col*glow,0,1),1)
                        vs.append(p)
                        coords.append(((cell%4+.50+s*.49)/4,(.018+.968*t)/4))
                    for loop,coord in zip(bm.faces.new(vs).loops,coords):
                        loop[uv].uv=coord
    for group in [
         [(-16,51,14,-2),(-11,54,18,3),(-7,49,10,-1)],
         [(14,52,17,2.1),(20,56,11,-3.5),(34,47,14,-2)],
         [(52,13,13,1.8),(48,17,10,2.9),(56,28,15,-2.6)],
         [(51,-13,15,1.6),(55,-8,11,-1.6),(58,-17,10,.4)],
         [(-64,33,13,2),(-69,21,15,3),(-72,-10,12,-3),(-54,43,11,1)]]:
        for args in group:tree(*args)
    o=obj('coconut palms',trunks)
    o.data.materials.append(bpy.data.materials['pier haze'])
    o.visible_diffuse=False
    far.append(o)
