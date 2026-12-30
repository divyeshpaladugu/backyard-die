"""The gabled house beyond the far fence."""
import math, random, bmesh
from kit import box, obj, join

def cottage(hard):
    P = []
    bm = bmesh.new()
    rng = random.Random(343)
    white,trim = '#f3ede4','#fffaf0'
    z = -25.65
    def block(x,y,d,w,h,depth,col=trim,angle=0):
        P.append(box((x,y,z+d),(w,h,depth),col,0,rot=(0,0,angle)))
    def panel(points):
        bm.faces.new([bm.verts.new((x,y,z+d)) for x,y,d in points])
    block(5.5,5,-4.55,10.95,9.08,9,white)
    rise = .64
    for i in range(21):
        y = 3.15+i*.445
        a = max(0,(y-9.5)/rise)
        b = max(0,(y+.445-9.5)/rise)
        panel([(a,y,.08),(11-a,y,.08),(11-b,y+.45,0),(b,y+.45,0)])
        panel([(a,y,0),(11-a,y,0),(11-a,y,.08),(a,y,.08)])
        if y<9.5:
            panel([(-.08,y,-9),(-.08,y,0),(0,y+.45,0),(0,y+.45,-9)])
            panel([(11.08,y,0),(11.08,y,-9),(11,y+.45,-9),(11,y+.45,0)])
    panel([(4.9,12.49,0),(6.1,12.49,0),(5.5,13.03,0)])
    P.append(obj('laps',bm,white))
    for x in (.09,10.91): block(x,6.44,.07,.22,6.23,.18)
    # Pitched roof, barge boards, rake trim.
    ridge = 9.5+rise*5.5
    angle = math.atan(rise)
    for s in (-1,1):
        a = -angle*s
        block(5.5+s*3.02,ridge-3.02*rise,-4.2,7.26,.25,10.7,'#706359',a)
        block(5.5+s*3.02,ridge-3.02*rise-.09,1.17,7.27,.34,.22,trim,a)
        block(5.5+s*3.02,ridge-3.02*rise-.25,1.05,7.28,.10,.27,'#ded5c5',a)
    # Inset screen door, cross rail, and sash windows.
    for x,w,base in ((2.92,2.24,2.55),(6.53,1.96,4.8),(9.15,1.96,4.8)):
        block(x,(8.1+base)/2,.14,w,8.1-base,.11,'#504b48')
        block(x,(8+base)/2,.21,w-.24,7.8-base,.055,'#645f59' if base<4 else '#827f79')
        for s in (-1,1): block(x+s*w/2,(base+8.1)/2,.24,.17,8.1-base,.18)
        for y in (base,6.6,8.1): block(x,y,.26,w+.18,.135,.18)
        if base>4: block(x,6.5,.245,.06,3.16,.09)
        else: block(x+.87,5.57,.36,.10,.32,.12,'#a08a62')
    block(5.5,3.02,1.62,11.25,.32,3.5,'#c2b097')
    for x in (.29,5.47,10.71):
        block(x,6.05,3.12,.23,5.78,.25)
        for y in (6.2,8.41): block(x,y,3.12,.32,.2,.34)
    for y in (3.58,6.13): block(5.5,y,3.14,10.62,.155,.28,'#e1cfb5')
    for i in range(26): block(.51+i*.4,4.85,3.13,.108,2.53,.115,'#e5d7bd')
    for x in (.29,10.71):
        block(x,6.13,1.62,.2,.155,3.04,'#e1cfb5')
        for i in range(7): block(x,4.85,.36+i*.4,.108,2.53,.12,'#e5d7bd')
    # Staggered shingle courses on the shallow porch roof.
    block(5.5,8.71,1.72,11.44,.22,3.62)
    block(5.5,8.78,3.58,11.61,.21,.22)
    block(5.5,8.93,3.6,11.67,.085,.26,'#c8bdb1')
    roof = bmesh.new()
    colors = ['#7e7067','#897870','#918178','#74685f','#96867a']
    from kit import lin
    alb = roof.verts.layers.float_color.new('alb')
    for j in range(8):
        d = 3.62-j*.46
        x = -.29
        while x < 11.28:
            end = min(11.29,x+rng.uniform(.56,.96))
            y = 8.94+j*.111+rng.uniform(-.014,.014)
            color = lin(rng.choice(colors))
            vs = []
            for X,Y,D in ((x,y,d),(end,y,d),(end,y+.15,d-.49),(x,y+.15,d-.49),
                          (x,y-.065,d),(end,y-.065,d)):
                v = roof.verts.new((X,Y,z+D))
                v[alb] = (*color,0)
                vs.append(v)
            roof.faces.new(vs[:4])
            roof.faces.new([vs[i] for i in (4,5,1,0)])
            x = end
    from kit import material
    shingles = obj('shingles',roof)
    shingles.data.materials.append(material())
    P.append(shingles)
    o = join(P,'cottage')
    o['dens'] = .72
    hard.append(o)
