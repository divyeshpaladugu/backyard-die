"""Secondary parking rows, folding awnings, and a low cord along the field."""
import math
from kit import V, Matrix, obj, box, tube, join
import bmesh

def pickup(parts,paint):
    def b(x,y,z,w,h,l,col,bevel=0):
        parts.append(box((x,y,z),(w,h,l),col,bevel))
    def axle(x,z,r,w,col):
        parts.append(tube([(x-w,.738,z),(x+w,.738,z)],r,col,10))
    metal='#b6b5a8'
    glass='#506064'
    rubber='#282526'
    b(0,.87,0,3.53,.44,9.64,rubber)
    b(0,1.65,-2.08,3.92,1.32,5.91,paint,.08)
    b(0,1.23,2.88,3.92,.44,3.96,paint)
    b(0,1.451,2.88,3.35,.06,3.66,'#5c5349')
    # A recessed windshield and bench leave the rear opening in shade.
    b(0,2.955,-1.85,3.34,1.25,.059,glass)
    b(0,2.573,.17,3.28,.53,.24,'#52443a')
    b(0,2.934,.63,.07,1.224,.051,rubber)
    b(0,3.54,.616,3.29,.121,.105,rubber)
    b(0,2.35,.584,3.52,.12,.12,rubber)
    for sign in (-1,1):
        b(sign*.863,2.934,.225,.654,.339,.188,'#514239')
        b(sign*1.712,2.934,-.11,.068,1.287,.094,paint)
        b(sign*1.72,3.574,-.63,.16,.109,2.53,paint)
        b(sign*1.821,2.362,-.65,.058,.063,2.595,metal)
        b(sign*2.0,2.515,-1.565,.212,.267,.11,rubber)
    b(0,3.69,-.65,3.66,.18,2.64,paint,.061)
    b(0,1.785,-5.062,3.66,.621,.082,'#433e39')
    b(0,1.19,-5.136,3.94,.204,.243,metal)
    b(0,1.19,4.94,3.97,.204,.223,metal)
    b(0,1.864,4.756,3.64,1.04,.19,paint)
    b(0,1.8,4.858,.79,.275,.042,'#ece5cd')
    b(0,2.29,.91,3.78,.24,.182,paint)
    for s in (-1,1):
        b(s*1.808,1.86,2.87,.30,1.065,4.025,paint)
        b(s*1.818,1.875,4.907,.252,.819,.082,'#a5321e')
        b(s*1.41,1.821,-5.12,.654,.427,.045,'#f5ebcf')
        for z in (.568,-1.848):
            b(s*1.694,2.967,z,.147,1.31,.208,paint)
        b(s*1.973,1.869,-.65,.055,.082,2.84,metal)
        b(s*1.967,1.879,2.89,.031,.065,3.79,metal)
        for z in (-3.38,3.06):
            axle(s*1.84,z,.748,.245,rubber)
            axle(s*2.092,z,.427,.025,metal)

def canopy(parts,col):
    bm=bmesh.new()
    tip=bm.verts.new((0,7.39,0))
    corners=[(-1,1),(1,1),(1,-1),(-1,-1)]
    rows=[]
    for y,w in ((4.62,3.75),(5.29,3.75),(6.17,1.79)):
        row=[bm.verts.new((x*w,y,z*w)) for x,z in corners]
        if rows:
            for i in range(4): bm.faces.new((rows[-1][i-1],rows[-1][i],row[i],row[i-1]))
        rows.append(row)
    for i in range(4): bm.faces.new((row[i-1],row[i],tip))
    parts.append(obj('far canopy',bm,col))
    for x,z in corners:
        parts.append(box((3.66*x,2.43,3.66*z),(.11,4.86,.11),'#c8c1b0',0))
        parts.append(box((3.71*x,4.66,0),(.134,.112,7.45),'#d5c7ac',0))

def line(parts,a,b,n):
    a,b=V(a),V(b)
    for j in range(n+1):
        p=a.lerp(b,j/n)
        parts.append(tube([p,p+V((0,1.96,0))],[.061,.054],'#9e8363',6))
        if j>0:
            pts=[q.lerp(p,t/5)+V((0,1.79-.35*math.sin(t*math.pi/5),0)) for t in range(6)]
            parts.append(tube(pts,.026,'#f4e7c3',4))
        q=p

def parking(soft):
    parts=[]
    def park(model,x,z,theta,color):
        local=[]
        model(local,color)
        transform=Matrix.Translation((x,0,z)) @ Matrix.Rotation(theta,4,'Y')
        for o in local: o.data.transform(transform)
        parts.extend(local)
    cream,sand,silver='#e4ddcc','#dac8ab','#dddeda'
    for x,z,a,col in [(-27,-25,1.24,'#657174'),(-36,-10,1.63,'#b99f75'),
                      (-28,1,1.29,'#824031'),(-29,22,2.05,'#53655c'),
                      (-14,40,2.91,'#a2684b'), (2,37,3.51,'#48656b'),
                      (23,36,3.59,'#b2a28d'),(31,20,-1.87,'#884934'),
                      (35,5,-1.26,'#c2b697'),(32,-13,-1.57,'#46616b'),
                      (19,-30,-.86,'#9f7459'),(10,-38,-.16,'#7e473a')]:
        park(pickup,x,z,a,col)
    for x,z,a,c in [(-30,-34,.04,cream),(-27,-9,.12,silver),(-27,14,-.13,sand),
                    (-16,31,.17,cream),(-6,33,.04,silver),(11,35,-.21,sand),
                    (25,27,.42,cream),(27,5,-.12,cream),(23,-14,.055,silver),
                    (12,-27,-.22,sand)]:
        park(canopy,x,z,a,c)
    for sign in (-1,1):
        line(parts,(sign*17.6,0,-21),(sign*17.6,0,23),6)
        line(parts,(sign*17.6,0,-21),(sign*10.6,0,-27),2)
    line(parts,(-17.6,0,23),(17.6,0,23),5)
    soft.append(join(parts,'parking'))
