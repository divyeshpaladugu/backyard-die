"""Kettle grill and a stitched leather football at the edge of play."""
import math, random
import bmesh
from kit import V, Matrix, tube, box, ball, join, obj, lin

def grill(hard,soft):
    r = random.Random(922)
    metal, enamel, rubber = '#b0aaa3','#252329','#201e1e'
    frame = []
    shell = []
    # Cross-section of a spun enamel bowl, rolled lip and inner firebox.
    bm=bmesh.new()
    prev=None
    for y,rad in [(1.02,.035),(1.07,.34),(1.21,.581),(1.42,.777),
                  (1.64,.891),(1.86,.929),(1.918,.951),(1.961,.92),
                  (1.944,.884),(1.73,.852),(1.59,.79),(1.50,.02)]:
        row=[bm.verts.new((rad*math.cos(i*math.tau/28),y,rad*math.sin(i*math.tau/28))) for i in range(28)]
        if prev:
            for i in range(28):
                bm.faces.new((prev[i-1],row[i-1],row[i],prev[i]))
        prev=row
    shell.append(obj('basin',bm,lambda p,n:lin('#454243' if p.y>1.90 else enamel),True))
    # Short steel grate rods and cross braces over a bed of ashed coals.
    for i in range(-5,6):
        z=i*.158
        w=math.sqrt(.884**2-z*z)
        frame.append(tube([(-w,1.922,z),(w,1.922,z)],.015,metal,4))
    for sign in (-1,1):
        x=sign*.407
        frame.append(tube([(x,1.902,-.8),(x,1.902,.8)],.015,'#796958',4))
        frame.append(tube([(sign*.91,1.811,-.17),(sign*1.04,1.818,-.17),
                           (sign*1.04,1.818,.17),(sign*.91,1.811,.17)],.032,metal,5))
        frame.append(box((sign*1.04,1.82,0),(.102,.098,.38),rubber,.021))
    for i in range(38):
        a=i*2.39996
        d=.70*math.sqrt(i/38)
        col=r.choice(('#9b5032','#342b28','#615957','#433b39','#d54818','#c25221'))
        frame.append(ball((d*math.sin(a),r.uniform(1.756,1.808),d*math.cos(a)),
                         (.148,.103,.16),col,1,rot=(0,a,.16)))
    # Tripod with two wheels, axle and shallow ash catcher.
    feet=[(-.72,.184,.505),(-.59,.184,-.651),(.942,.032,0)]
    for x,y,z in feet:
        frame.append(tube([(x,y,z),(x*.487,1.232,z*.487)],[.027,.045],metal,7))
    for j in range(3):
        frame.append(tube([feet[j-1],feet[j]],.018,'#77726c',5))
    frame.append(tube([(0,.661,0),(0,.695,0),(0,.733,0)],[.342,.466,.48],metal,16))
    frame.append(tube([(0,.702,0),(0,1.09,0)],.039,'#837769',6))
    for x,y,z in feet[:2]:
        s=1 if z>0 else -1
        for a,b,radius,col in [(-.063,.067,.19,rubber),(.066,.081,.131,metal),(.078,.098,.069,enamel)]:
            frame.append(tube([(x,y,z+s*a),(x,y,z+s*b)],radius,col,12))
    body=join(shell,'enameled kettle')
    body['dens']=1.65
    hard.append(body)
    legs=join(frame,'grate and coals')
    soft.append(legs)
    for o in (body,legs):
        o.data.transform(Matrix.Translation((-9.52,0,-12.14)) @ Matrix.Rotation(.25,4,'Y'))

def football(hard,soft):
    leather,white='#954329','#ffebcd'
    bm=bmesh.new()
    # Longitudinal profile tapers more quickly than a sphere at both tips.
    def radius(x): return .307*max(0,1-(x/.556)**2)**.72
    prev=None
    col=bm.verts.layers.float_color.new('alb')
    n=16
    for x in (-.554,-.52,-.428,-.414,-.362,-.35,-.24,0,.24,.35,.362,.414,.428,.52,.554):
        stripe=.36<=abs(x)<=.415
        row=[]
        for i in range(n):
            t=math.tau*i/n
            v=bm.verts.new((x,radius(x)*math.cos(t),radius(x)*math.sin(t)))
            v[col]=(*lin(white if stripe else leather),1)
            row.append(v)
        if prev:
            for i in range(n): bm.faces.new((prev[i-1],prev[i],row[i],row[i-1]))
        prev=row
    o=obj('football',bm,smooth=True)
    from kit import material
    o.data.materials.append(material())
    o['dens']=2.05
    hard.append(o)
    def point(x,t,bump):
        return (x,(radius(x)+bump)*math.cos(t),(radius(x)+bump)*math.sin(t))
    def seam(a,b,c): return tube([point(i*.046,a,.002) for i in range(-11,12)],b,c,4)
    parts=[seam(.43,.008,'#552921')]
    for i in range(-3,4):
        parts.append(tube([point(i*.047,t,.012) for t in (.225,.43,.635)],.012,white,5))
    for t in (.32,.54):
        parts.append(tube([point(i*.046,t,.008) for i in range(-4,5)],.007,white,4))
    lace=join(parts,'laces')
    soft.append(lace)
    for part in (o,lace):
        part.data.transform(Matrix.Translation((-8.06,.307,-11.344)) @ Matrix.Rotation(.31,4,'Y'))
