"""Dry beach from the play court to the banks behind it."""
import bmesh, math, random
from kit import obj, lin, join, ball
from turf import shader

def smooth(a,b,x):
    t=min(1,max(0,(x-a)/(b-a)))
    return t*t*(3-2*t)

def dune(x,z):
    # The first derivative also goes to zero at the playground boundary.
    d=max(abs(x)-17.5,z-23.5,0.)
    side=smooth(0,19,d)*smooth(-30,-10,z)
    ridge=1.14+.65*math.sin(.15*x+.12*z)+.39*math.cos(.23*z-.062*x)+.26*math.sin(.19*x-.31*z)
    bank=3.45*smooth(24,46,z+5.3*math.sin(x*.16))
    bank+=smooth(28,43,z)*(.76*math.sin(x*.18+z*.093)+.83*math.cos(x*.095))
    bank+=smooth(22,39,abs(x))*1.15*math.sin(z*.145+x*.106)
    return side*max(.06,ridge+bank+smooth(34,60,abs(x))*2.9)

def terrain(hard):
    sand=shader(outer=True)
    def patch(xs,zs,den):
        bm=bmesh.new()
        rows=[[bm.verts.new((x,dune(x,z),z)) for x in xs] for z in zs]
        for a,b in zip(rows,rows[1:]):
            for i in range(len(a)-1):
                bm.faces.new([a[i],b[i],b[i+1],a[i+1]])
        o=obj('windblown sand',bm,smooth=True)
        o.data.materials.append(sand)
        o['dens']=den
        hard.append(o)
    xs=[-17.5]+list(range(-16,17,2))+[17.5]
    zs=[-17.5]+list(range(-16,23,2))+[23.5]
    patch(xs,[-30,-24,-17.5],.52)
    back=[23.5]+list(range(25,51,2))+[55,62,73,94,125]
    patch(xs,back[:10],.29)
    patch(xs,back[9:],.076)
    for side in [-1,1]:
        x=[17.5]+list(range(19,50,2))+[52,55,58,61,65,70,77,85,99,125]
        a,b,c=[sorted(side*i for i in q) for q in [x[:6],x[5:15],x[14:]]]
        z=[-30,-24,-21]+zs+back[1:]
        for w,den in [(a,.38),(b,.19),(c,.084)]:
            patch(w,z[:-7],den)
            patch(w,z[-8:],.056)

def seashells():
    r=random.Random(60)
    pieces=[]
    for i in range(95):
        x,z=r.uniform(-12,12),r.uniform(-16,17)
        if abs(x)<2 and abs(z)<4: continue
        for j in range(r.randint(1,3)):
            a=r.uniform(.018,.066)
            pieces.append(ball((x+r.uniform(-.2,.2),.012,z+r.uniform(-.2,.2)),
                               (a,.011,a*.71),r.choice(('#edc5a8','#fff1db','#ad8063','#dba47b')),
                               1,(0,r.uniform(0,6),0)))
    return join(pieces,'shell fragments')

def points(hard):
    # Two low sandy spits sweep across the ends of the breaker strip.
    sand=shader(outer=True)
    for side in (-1,1):
        bm=bmesh.new()
        rows=[]
        for j in range(23):
            z=-20-j*2
            start=42+.021*(z+37)**2+1.9*math.cos(.29*z+side)
            row=[]
            for i in range(22):
                x=start+i*2.9
                a=smooth(0,5,i)*smooth(-64,-46,z)*smooth(-20,-31,z)
                y=-.14+a*(.96+.34*math.sin(.22*x+.03*z)+.26*math.cos(.35*z-.10*x)+
                          3.7*smooth(0,9,i)*(.74+.17*math.cos(x*.25+z*.21)))
                row.append(bm.verts.new((x*side,y,z)))
            rows.append(row)
        for a,b in zip(rows,rows[1:]):
            for i in range(len(a)-1):
                f=[a[i],a[i+1],b[i+1],b[i]]
                bm.faces.new(f if side==1 else f[::-1])
        o=obj('dune point',bm,smooth=True)
        o.data.materials.append(sand)
        o['dens']=.09
        hard.append(o)
