"""Open concrete grandstand, in forced perspective in the morning mist."""
import math, random
import bmesh
from kit import V, lin, obj
from foliage import distant_material
from place import SUN

def stadium(far):
    bm = bmesh.new()
    attr = bm.verts.layers.float_color.new('alb')
    haze = lin('#efe9db')
    r = random.Random(1387)
    def quad(a,b,c,d,color):
        poly=[]
        for p in (a,b,c,d):
            q=bm.verts.new(p)
            mist = .172+.0023*max(0,-p.z-67)+.025*max(0,1-p.y/7)+.062*max(0,p.y-10.5)
            q[attr]=(*(color*(1-mist)+haze*mist),1.)
            poly.append(q)
        bm.faces.new(poly)
    def cuboid(bottom,top,color,down=False):
        quad(*top,color*1.25)
        if down: quad(*bottom[::-1],color*.33)
        for j,k in ((0,1),(1,2),(2,3),(3,0)):
            n=(bottom[k]-bottom[j]).cross(top[j]-bottom[j]).normalized()
            quad(bottom[j],bottom[k],top[k],top[j],color*(.70+.55*max(0,n.dot(SUN))))
    def radial(a,d,h):
        return V((5.8+d*math.sin(a),h-.066,-99+d*math.cos(a)))
    def beam(a,b,d,e,y,h,color,rise=0,offset=0,down=False):
        def band(y,o):
            return [radial(a,d+o,y),radial(b,d+o,y+rise),radial(b,e+o,y+rise),radial(a,e+o,y)]
        cuboid(band(y,0),band(y+h,offset),color,down)
    stone,shadow,trim=map(lin,('#aa9988','#3e3937','#c8bcad'))
    step=math.pi/34
    for i in range(-18,19):
        a,b=i*step,(i+1)*step
        tint=stone*r.uniform(.90,1.04)
        # Interior shadow, pedestrian concourses and inclined access ramps.
        quad(radial(a,24,0),radial(b,24,0),radial(b,24,7),radial(a,24,7),shadow*.7)
        beam(a,b,29,26,0,.24,shadow)
        for level in (1.84,3.78,5.72):
            beam(a,b,29.9,25,level,.43,tint*.93,down=True)
        ramp=(i%12)
        alt=min(ramp,12-ramp)
        for y in (.18,2.12,4.06):
            beam(a,b,30.55,29.8,y+.323*alt,.28,stone*.88,rise=.323*(1 if ramp<6 else -1),down=True)
        beam(a-.006,a+.006,30.96,29.4,0,6.53,tint*.89)
        # Raked upper deck. Individual soffit steps sit between radial fins.
        for k in range(7):
            d = 29.6+.71*k
            y=6.29+k*.48
            # Recessed construction joint below each concrete riser.
            quad(radial(a,d+.71,y),radial(b,d+.71,y),radial(b,d+.71,y+.128),
                 radial(a,d+.71,y+.128),shadow*.76)
            beam(a,b,d+.71,d,y+.128,.36,stone*(.31+.022*k),down=True)
        beam(a-.006,a+.006,31.12,29.69,5.75,3.86,tint*1.13,offset=4.27,down=True)
        # Buttress on the sunward edge, with an inset dark bearing at its heel.
        beam(a-.009,a-.006,31.11,30.90,5.78,3.81,stone*.56,offset=4.22,down=True)
        beam(a,b,35.02,34.1,9.57,1.05,trim*r.uniform(.82,.94),down=True)
        beam(a-.004,a+.004,35.24,34.94,9.39,1.34,stone*.73,down=True)
        if i%2==0: beam(a-.0009,a+.0009,34.96,34.89,10.6,1.04,shadow)
    # Structural steel and repeated recessed floodlight heads. No signage.
    for i in (-14,-9,-4,1,6,11,16):
        mid=(i+.5)*step
        for j in (-1,1):
            a=mid+.056*j
            beam(a-.0018,a+.0018,34.05,33.93,10.48,1.96,shadow)
        rail=lin('#777471')
        for row in range(3):
            h=11.89+row*.28
            beam(mid-.077,mid+.077,34.04,33.94,h,.079,rail)
            for j in range(-8,9):
                a=mid+j*.0091
                quad(radial(a-.0032,34.08,h-.06),radial(a+.0032,34.08,h-.06),
                     radial(a+.0032,34.10,h+.148),radial(a-.0032,34.10,h+.148),shadow*.74)
                quad(radial(a-.0021,34.13,h-.027),radial(a+.0021,34.13,h-.027),
                     radial(a+.0021,34.16,h+.117),radial(a-.0021,34.16,h+.117),stone*r.uniform(.6,1.06))
    o=obj('concourse',bm)
    o.data.materials.append(distant_material())
    o.visible_diffuse=False
    far.append(o)
