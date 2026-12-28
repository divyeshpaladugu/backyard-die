"""Neighboring tank and two strands outside the play court."""
from math import cos,sin,tau,exp,atan
import random
import numpy as np
from kit import lin,V,box,ball,tube,join,obj
from city import night,Blocks

def tank(far):
    r=random.Random(428)
    x,z=-14.53,-22.27
    pieces=[]
    def beam(a,b,size,c,sides=6):
        pieces.append(tube([a,b],size,c,sides,smooth=False))
    def post(y1,y2,radius,c,sides=32):
        beam((x,y1,z),(x,y2,z),radius,c,sides)
    def slab(p,s,c):
        pieces.append(box(p,s,c,0))
    # The neighboring low roof is deliberately separated from the court.
    slab((-16.2,1.18,-22.92),(8.17,2.48,6.98),'#373a45')
    for dx in [-1,1]:
        slab((-16.2+dx*4.04,2.48,-22.92),(.18,.24,6.98),'#252b39')
        slab((-16.2+dx*4.04,2.62,-22.92),(.25,.05,7.01),'#4a5260')
    slab((-16.2,2.51,-19.48),(8.17,.24,.19),'#292838')
    slab((-16.2,2.64,-19.48),(8.22,.07,.24),'#4a5060')
    # Cross bracing, foot plates, service pipe and floor under the staves.
    for dx in [-1,1]:
        for dz in [-1,1]:
            a,b=x+dx*1.08,z+dz*1.08
            slab((a,2.46,b),(.35,.14,.35),'#191d29')
            slab((a,3.53,b),(.174,2.21,.174),'#1a1c27')
            beam((a,2.58,b),(x-dx*1.08,4.49,b),.046,'#1c1d29')
            beam((a,2.58,b),(a,4.49,z-dz*1.08),.046,'#1b1c28')
        slab((x+dx*1.08,4.52,z),(.2,.21,3.02),'#231f24')
        slab((x,4.53,z+1.08*dx),(3.02,.22,.21),'#201f2b')
    post(2.42,4.68,.142,'#242231',10)
    post(4.59,4.79,1.56,'#29242b')
    post(4.71,7.93,1.487,'#30262a',48)
    # Individual staves, under-band shadow, a soft warm reflection on the right.
    b=Blocks()
    for i in range(44):
        a=tau*i/44
        def point(t,y,rad=1.511):
            return V((x+sin(t)*rad,y,z+cos(t)*rad))
        def tint(y):
            v=.56+.43*max(0,cos(a-.78))+.37*max(0,cos(a-1.35))**8
            wash=lin('#72503b')*exp(-((y-5.81)/.85)**2)*max(0,cos(a-1.28))**5
            return (lin('#544037')*v+wash*.39)*f+lin('#0f1421')
        f=r.uniform(.64,1.05)
        levels=(4.76,4.89,5.56,6.32,7.26,7.76,7.91)
        for lo,hi in zip(levels,levels[1:]):
            t=a+tau/44-.007
            b.quad(point(a,lo),point(t,lo),point(t,hi),point(a,hi),tint(lo),tint(hi))
        for j in range(2):
            t=a+r.uniform(.012,.115)
            b.quad(point(t,4.84,1.515),point(t+.01,4.84,1.515),
                   point(t+.01,7.88,1.515),point(t,7.88,1.515),tint(5)*.75,tint(7)*.66)
    for y in [4.8,5.23,5.97,6.48,7,7.82]:
        post(y-.025,y+.025,1.532,'#241f25',48)
        post(y+.023,y+.039,1.534,'#41373a',48)
    # Folded radial steel roof and ribs.
    for i in range(24):
        a=tau*i/24
        t=a+tau/24
        grey=lin('#303342')*(.87+.26*cos(a-.8))*r.uniform(.79,1.12)
        b.quad(point(a,7.92,1.615),point(t,7.92,1.615),
               point(t,8.87,.058),point(a,8.87,.058),grey*.74,grey)
        if i%2==0:
            beam(point(a,7.92,1.62),point(a,8.89,.06),.023,'#202431',5)
    post(7.87,7.94,1.616,'#1c1f2c')
    post(8.82,9.04,.064,'#1d2130',8)
    for off in (0,.38):
        beam((x+1.52,2.43,z+.23+off),(x+1.52,7.83,z+.23+off),.024,'#21212c')
    for i in range(16):
        y=2.67+i*.33
        beam((x+1.52,y,z+.23),(x+1.52,y,z+.61),.018,'#20222a',5)
    far.extend([b.end('staves'),night(join(pieces,'water tower'))])

def strings(far):
    parts=[]
    wire='#241f27'
    glass=Blocks()
    def glow(center,size,upper):
        # Opaque, painted rings on the back of the glass. Color falls off
        # rapidly into the blue of the upper street or the darker brown brick.
        u=V((.975,0,-.222))
        v=V((0,1,0))
        center-=V((.021,0,.082))*size
        last=None
        for radius,tone in [(.052,'#ffedab'),(.094,'#ffc064'),(.123,'#b78852'),
                            (.159,'#76604d'),(.205,'#4c4447'),
                            (.265,'#313950' if upper else '#393039')]:
            ring=[center+(u*cos(tau*i/12)+v*sin(tau*i/12))*(radius*size) for i in range(12)]
            if last:
                for i in range(12):
                    j=(i+1)%12
                    glass.quad(ring[i],ring[j],last[j],last[i],lin(tone),prev)
            last,prev=ring,lin(tone)
    for x,z,base,h in [(-13.4,-21.6,2.43,10.52),(4.9,-16.33,7.38,10.54)]:
        parts.append(tube([(x,base,z),(x,h,z)],.047,'#252733',8))
        parts.append(tube([(x,h-.12,z),(x,h-.07,z)],.082,'#50453b',8))
    def span(start,end,sag,count,size):
        def at(t):
            return V(start).lerp(V(end),t)-V((0,4*sag*t*(1-t),0))
        parts.append(tube([at(i/44) for i in range(45)],.016,wire,5))
        for i in range(count):
            p=at((i+.51)/count)
            def down(d):
                return p-V((0,d*size,0))
            glow(down(.321),size,count==12)
            parts.append(tube([p,down(.16),down(.2)],[.039*size,.062*size,.059*size],'#3a2e24',7))
            parts.append(tube([down(.19),down(.23),down(.30),down(.34),down(.39),down(.417)],
                          [s*size for s in (.05,.066,.11,.109,.084,.034)],
                          lambda q,n: lin('#c58645')*(1-max(n.z,0)**2)+lin('#fff8bc')*max(n.z,0)**2,10))
            parts.append(ball(down(.31)+V((.009,0,.094))*size,
                              V((.043,.082,.039))*size,'#fffef0',2))
    span((-13.4,10.46,-21.6),(4.9,10.48,-16.33),3.22,12,1.1)
    span((-14.38,5.99,-20.74),(.1,7.03,-15.97),1.71,16,.91)
    far.append(glass.end('painted glass'))
    far.append(night(join(parts,'festoon lights')))

def amenities(hard,soft,far):
    """Utility side, reading bench, a low glazed rooflight, and drainage."""
    timber=[]
    iron=[]
    def steel(p,s,c='#545458',bev=.018,tilt=0):
        iron.append(box(p,s,c,bev,(tilt,0,0)))
    def pipe(a,b,r,c='#757478',sides=10):
        iron.append(tube([a,b],r,c,sides))
    # Cedar slats on two curved cast-iron ends. Face into the court.
    x,z=3.39,19.13
    from mathutils import noise
    def cedar(tone):
        def color(p,n):
            a=V((p.x*.57,p.y*10,p.z*10))
            return lin(tone)*(1+.13*noise.noise(a)+.12*noise.noise(a*3))
        return color
    shades=['#a77d60','#b88e6f','#a88468','#bb9275','#a47b5e']
    for j,c in enumerate(shades):
        timber.append(box((x,1.39,z-.64+.321*j),(5.66,.124,.291),cedar(c),.026,cuts=12))
    for j in range(4):
        timber.append(box((x,1.78+j*.354,z+.712+j*.064),(5.66,.323,.137),cedar(shades[3-j]),.026,(.18,0,0),cuts=12))
    for sign in (-1,1):
        u=x+sign*2.35
        for a in (-1,1):
            steel((u,.064,z+a*.61),(.35,.108,.47),'#39383d')
            pipe((u,.09,z+a*.65),(u,1.27,z+a*.50),.092,'#37393b')
        steel((u,1.25,z),(.18,.153,1.66),'#403e3d')
        steel((u,2.1,z+.9),(.142,1.85,.125),'#474649',.016,.18)
        iron.append(tube([(u,1.26,z-.54),(u,1.91,z-.54),(u,2.016,z-.45),
                          (u,2.04,z-.28),(u,2.04,z+.86)],.059,'#393939',8))
        timber.append(box((u,2.1,z+.08),(.206,.09,1.11),cedar('#ab8160'),.029))
        for j in range(4):
            pipe((u,1.78+j*.354,z+.605+j*.064),(u,1.78+j*.354,z+.66+j*.064),.032,'#4b4541',7)
    pipe((x-2.35,.62,z+.45),(x+2.35,.62,z+.45),.05,'#383839')
    wood=join(timber,'cedar bench')
    wood['dens']=1.02
    hard.append(wood)

    # Sloped glass with a low interior glow, seams, flashing and concrete curb.
    x,z=-5.61,18.35
    steel((x,.21,z),(4.65,.42,2.83),'#86817c',.028)
    steel((x,.425,z),(4.79,.115,2.99),'#55545c')
    glass=Blocks()
    for side in (-1,1):
        slope=side*atan(.58/1.331)
        steel((x,.748,z+side*.68),(4.59,.112,1.563),'#343b47',.012,slope)
        for j in range(5):
            steel((x-2.24+1.12*j,.844,z+side*.68),(.068,.092,1.55),'#7b7e82',.012,slope)
        for j in range(4):
            a=x-2.24+1.12*j
            # Slightly brighter interior near the middle of each pane.
            def point(u,t):
                return V((a+1.12*u,.543+.58*t,z+side*(1.339-1.331*t)))
            def tone(t):
                intensity=(.56+.44*sin(t*3.14159))*(.64,.98,.90,.72)[j]
                return lin('#443b39')+lin('#c89456')*intensity*(.83 if side>0 else 1.)
            lo,hi=(0,1) if side>0 else (1,0)
            for row in range(4):
                b,c=row/4,(row+1)/4
                glass.quad(point(lo,b),point(hi,b),point(hi,c),point(lo,c),tone(b),tone(c))
        steel((x,.525,z+side*1.345),(4.64,.118,.092),'#696970')
    # Solid gable end flashings.
    for k in (-1,1):
        u=x+k*2.279
        glass.quad((u,.461,z+k*1.34),(u,.461,z-k*1.34),
                   (u,1.11,z-k*.014),(u,1.11,z+k*.014),lin('#383745'),lin('#585765'))
    steel((x,1.143,z),(4.68,.112,.116),'#88878b')
    far.append(glass.end('skylight glass'))

    def vent(cx,cz,s,height):
        def drum(h1,h2,r1,r2,c):
            iron.append(tube([(cx,h1*s,cz),(cx,h2*s,cz)],[r1*s,r2*s],c,16))
        steel((cx,s*.076,cz),(s*1.86,.152*s,s*1.86),'#555356')
        steel((cx,s*.19,cz),(s*1.59,.16*s,s*1.59),'#808083')
        drum(.256,height,.615,.595,'#939598')
        drum(.31,.4,.66,.66,'#74757a')
        drum(height-.12,height+.02,.63,.66,'#62626b')
        drum(height,height+.46,.55,.56,'#343943')
        for i in range(3):
            h=height+.135*i
            drum(h,h+.073,.738,.681,'#a1a19e')
        drum(height+.39,height+.47,.828,.827,'#6b6f74')
        drum(height+.47,height+.711,.83,.36,'#a4a5a3')
        drum(height+.711,height+.735,.36,.36,'#b4b4ae')
    vent(12.14,-4.09,1.01,1.26)
    vent(12.37,-1.87,.79,1.34)
    vent(-10.23,-6.39,.85,1.36)
    vent(9.52,19.22,.86,1.44)
    # Horizontal return pipe with compression collars, saddle clips and elbows.
    for x,a,b,h in [(13.51,-11.94,7.51,.94),(-11.04,-6.42,10.51,.836)]:
        sign=1 if x>0 else -1
        iron.append(tube([(x,.07,a),(x,h-.25,a),(x,h-.09,a+.057),(x,h,a+.22),
                          (x,h,b-.23),(x,h-.06,b-.06),(x,h-.24,b),(x,.06,b)],.109,'#837469',12))
        for t in np.linspace(a+.63,b-.65,6):
            pipe((x,h,t-.071),(x,h,t+.071),.147,'#625c59',12)
            steel((x+.195*sign,h,t),(.37,.088,.108),'#545052')
        for t in (a,b):
            pipe((x,.024,t),(x,.17,t),.189,'#4b4544')
    # Closed louvered roof fan on the eastern side, visible over the table.
    x,z=12.38,-12.84
    steel((x,.144,z),(2.37,.278,2.037),'#57585a')
    steel((x,.977,z),(2.186,1.47,1.886),'#909292',.044)
    steel((x,1.76,z),(2.33,.142,2.006),'#aca9a2')
    steel((x,.989,z+.937),(1.78,1.125,.082),'#363a42')
    for i in range(8):
        steel((x,.55+i*.129,z+1.003),(1.824,.058,.119),'#878789',.011,.37)
    steel((x-1.081,.94,z),(.089,1.094,1.44),'#444752')
    for i in range(8):
        steel((x-1.15,.52+i*.129,z),(.119,.056,1.48),'#868689',.012)
    # Small metal drain grates sit in the painted stain centers.
    for x,z in [(-10.6,-9),(12.99,8),(-10,17),(-2,20)]:
        steel((x,.012,z),(.57,.024,.57),'#3e3a39',.006)
        for j in range(6):
            steel((x-.24+j*.096,.042,z),(.046,.038,.538),'#746d65',.007)
    metal=join(iron,'vents and trim')
    metal['dens']=.73
    hard.append(metal)
