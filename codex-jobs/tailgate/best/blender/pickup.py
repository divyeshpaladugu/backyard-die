"""Short-bed pickups. Model coordinates start at the rear sill, facing -z."""
import math, bmesh
from kit import V, Matrix, obj, tube, box, join, material

def pickup(hard,soft,x,z,angle,teal=False):
    paint,light,shade,inside = (('#28616b','#669694','#21474a','#3a6064') if teal else
                                 ('#86232a','#b95348','#671c23','#763332'))
    nickel,chrome,dark,glass = '#918778','#d6d2bc','#26232a','#627678'
    shell,detail = [],[]
    def part(c,s,col,bevel=0,rot=(0,0,0),panel=False):
        (shell if panel else detail).append(box(c,s,col,bevel,rot))
    def rod(points,rad,col,n=6):
        detail.append(tube(points,rad,col,n))
    def sheet(rows,col,to=shell):
        bm=bmesh.new()
        last=None
        for row in rows:
            vs=[bm.verts.new(p) for p in row]
            if last:
                for a,b,c,d in zip(last,last[1:],vs[1:],vs):
                    bm.faces.new((a,b,c,d))
            last=vs
        to.append(obj('panel',bm,col))
    # Frame rails, fuel tank, wheel wells, cab and the separate pickup bed.
    part((0,.88,-5.03),(3.19,.43,9.52),'#292529',.07)
    part((0,1.19,-2.18),(3.65,.27,4.36),paint,.044,panel=True)
    part((0,1.53,-7.12),(3.37,.97,5.38),shade,.08,panel=True)
    part((0,1.337,-2.16),(3.45,.048,4.26),inside,0,panel=True)
    for j in range(-8,9):
        part((.183*j,1.379,-2.13),(.055,.039,4.16),paint)
    part((0,1.89,-4.22),(3.7,1.16,.14),inside,.025,panel=True)
    for j in range(-7,8):
        part((.216*j,1.90,-4.13),(.042,.98,.048),paint)
    part((0,1.33,.554),(3.58,.15,1.102),paint,.038,panel=True)
    part((0,1.418,.532),(3.31,.028,.88),inside,0,panel=True)
    for j in range(-8,9):
        part((.187*j,1.45,.538),(.054,.04,.88),paint)
    part((0,1.40,1.081),(3.42,.066,.067),light,.012)
    part((0,.925,.15),(3.99,.28,.36),nickel,.048,panel=True)
    part((0,1.079,.165),(3.86,.052,.324),dark)
    part((0,.931,.343),(.856,.256,.041),dark)
    part((0,.937,.37),(.714,.193,.025),'#dfd6b6')
    part((0,1.14,-9.93),(4,.248,.313),chrome,.046,panel=True)
    part((0,1.675,-9.875),(3.78,.865,.16),dark,.05,panel=True)
    for i in range(5):
        part((0,1.345+i*.16,-9.969),(2.23,.061,.07),nickel)
    part((0,2.16,-8.39),(3.85,.26,3.04),paint,.084,panel=True)
    part((0,2.120,-5.70),(3.81,.62,2.87),paint,.068,panel=True)
    part((0,2.536,-6.76),(3.51,.41,.6),'#443937',.06,panel=True)
    part((0,2.42,-5.01),(3.43,.80,.38),'#5d4b40',.084,panel=True)
    # Green-grey reflected sky over a dark dashboard. The open rear window
    # is edged with black rubber. The seats and steering wheel show through.
    part((0,3.06,-6.705),(3.44,1.39,.074),glass,.029,(.428,0,0),True)
    part((0,3.012,-6.658),(3.43,.052,.08),'#646b66',0,(.428,0,0))
    part((0,3.73,-5.526),(3.55,.18,2.12),paint,.082,panel=True)
    part((0,3.575,-4.504),(3.33,.105,.135),dark)
    part((0,2.503,-4.346),(3.37,.087,.13),dark)
    part((0,3.655,-4.422),(.5,.079,.04),'#a23521')
    for j in (-1,1):
        part((j*.46,3.036,-4.419),(.046,1.03,.045),dark,0,(-.144,0,0))
    rod([(-.92,2.39,-6.71),(-.92,2.72,-6.21)],.056,dark)
    rod([(-.92+.329*math.cos(k*math.pi/8),2.731+.246*math.sin(k*math.pi/8),
          -6.21-.189*math.sin(k*math.pi/8)) for k in range(17)],.026,dark,5)
    for s in (-1,1):
        part((s*.96,2.869,-5.03),(.80,.421,.29),'#58483c',.09,panel=True)
        part((s*1.748,3.028,-4.483),(.30,1.32,.232),paint,.06,(-.144,0,-s*.118),True)
        part((s*1.58,3.032,-4.458),(.08,1.114,.143),dark,.022,(-.144,0,-s*.101))
        part((s*1.74,3.032,-6.7),(.177,1.493,.196),paint,.033,(.428,0,-s*.117),True)
        part((s*1.80,3.03,-6.254),(.054,1.252,.066),dark,0,(0,0,-s*.124))
        part((s*1.88,2.439,-5.728),(.09,.071,2.55),chrome)
        part((s*1.81,3.708,-5.538),(.072,.056,2.132),light)
        for y in (2.46,2.70):
            rod([(s*1.85,y,-6.74),(s*2.18,2.66,-6.48)],.026,nickel)
        part((s*2.22,2.751,-6.47),(.31,.398,.137),dark,.042)
        part((s*2.22,2.753,-6.394),(.232,.32,.042),nickel)
        part((s*1.527,1.807,-9.984),(.594,.328,.085),'#e6e2cc',.031)
        part((s*1.527,1.466,-9.977),(.571,.162,.068),'#d68b3c')
        # Stamped quarter panels wrap the arch. Each strip runs from the
        # cut-away below the fender to a highlight along the upper shoulder.
        for wheel,begin,end,top in ((-1.84,-4.19,-.03,2.436),(-8.183,-9.84,-4.294,2.281)):
            arch=[(wheel-.887,.76),(wheel-.846,1.157),(wheel-.755,1.47),
                  (wheel-.552,1.649),(wheel-.317,1.71),(wheel+.317,1.71),
                  (wheel+.552,1.649),(wheel+.755,1.47),(wheel+.846,1.157),(wheel+.887,.76)]
            line=[(begin,.76)]+arch+[(end,.76)]
            if s>0: line.reverse()
            def edge(w,delta=0):
                return [(s*w,y+delta,t) for t,y in line]
            def rail(w,y):
                return [(s*w,y,t) for t,h in line]
            sheet([edge(1.886),[(s*1.95,max(1.05,h+.087),t) for t,h in line],rail(1.95,1.887),
                   rail(1.98,1.989),rail(1.959,2.062),rail(1.93,top),rail(1.743,top)],paint)
            sheet([edge(1.576),edge(1.886)],dark,detail)
            rod([(s*1.969,h+.015,t) for t,h in arch],.035,nickel)
            for lo,hi in ((begin,wheel-.866),(wheel+.866,end)):
                part((s*1.95,1.052,(lo+hi)/2),(.034,.07,hi-lo),nickel)
            part((s*1.988,1.994,(begin+end)/2),(.019,.039,end-begin),light)
            # Molded blackwalls, dished steel rim, trim ring and hub.
            def axle(profile,color,n=18):
                rod([(s*a,.781,wheel) for a,b in profile],[b for a,b in profile],color,n)
            axle([(1.448,.664),(1.52,.767),(1.866,.785),(1.941,.758),(2.007,.66),(2.025,.5)],'#211f20',20)
            axle([(2.017,.49),(2.044,.445),(2.047,.411)],'#b7ad94')
            axle([(2.05,.387),(2.055,.32)],'#605b52')
            axle([(2.057,.311),(2.09,.233),(2.108,.144)],chrome,14)
            for j in range(6):
                a=j*math.pi/3
                rod([(s*b,.781+.259*math.cos(a),wheel+.259*math.sin(a)) for b in (2.082,2.112)],.031,dark,5)
        part((s*1.947,1.52,-5.573),(.053,1.611,2.40),paint,.022,panel=True)
        for t in (-4.348,-6.804):
            part((s*1.98,1.607,t),(.021,1.452,.03),shade)
        part((s*2.004,2.22,-4.86),(.081,.067,.351),chrome,.018)
        part((s*1.769,1.895,-2.102),(.181,1.078,4.173),inside,.027,panel=True)
        part((s*1.507,1.54,-1.84),(.464,.576,1.77),paint,.175,panel=True)
        part((s*1.83,2.445,-2.104),(.217,.051,4.139),light)
        part((s*1.834,1.803,-.052),(.286,1.29,.196),paint,.037,panel=True)
        part((s*1.844,1.881,.058),(.237,.89,.089),shade,.031)
        for y,h,k in ((1.574,.154,'#e5d2af'),(1.834,.33,'#ae271c'),(2.122,.197,'#ec4932')):
            part((s*1.845,y,.116),(.213,h,.07),k,.023)
        rod([(s*1.695,2.34,.052),(s*1.651,1.493,1.011)],.017,nickel)
        part((s*1.627,.944,.351),(.297,.075,.031),'#a23122')
        rod([(s*1.234,.51,-.48),(s*1.234,.52,.183)],.087,'#4c4642',9)
    transform=Matrix.Translation((x,0,z)) @ Matrix.Rotation(angle,4,'Y')
    body=join(shell,'pickup paint')
    body['dens']=1.29
    # Reflected ambient light over enamel, even inside the shaded bed.
    enamel=material().copy()
    enamel.name='enamel'
    nt=enamel.node_tree
    pigment=next(n for n in nt.nodes if n.type=='VERTEX_COLOR')
    bs=nt.nodes['Principled BSDF']
    nt.links.new(pigment.outputs[0],bs.inputs['Emission Color'])
    bs.inputs['Emission Strength'].default_value=.125
    bs.inputs['Roughness'].default_value=.64
    body.data.materials[0]=enamel
    hard.append(body)
    trim=join(detail,'pickup trim')
    soft.append(trim)
    for o in (body,trim): o.data.transform(transform)
