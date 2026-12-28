"""Sparse short blades catch the light along the worn edges."""
import math, random, bmesh
from kit import obj,lin,V,material
from place import dirt

def blades():
    r = random.Random(133)
    bm = bmesh.new()
    for _ in range(3820):
        x,z = r.uniform(-16.5,16.5),r.uniform(-16.6,18)
        if r.random() < .67:
            x,z = r.uniform(-9,9),r.uniform(-16.6,8.4)
        if _>=3670:
            x,z=r.choice([(-2.42,4.67),(1.93,6.38),(-1.04,7.09),(3.56,-4.75),(-5.68,-9.31)])
            x+=r.uniform(-.96,.96)
            z+=r.uniform(-.89,.89)
        k = dirt(x,z)
        if _>=3670: k=.31
        if k>.78 or (abs(x)<1.9 and abs(z)<3): continue
        if k < .14 and r.random()<.51: continue
        h = r.uniform(.105,.195) if k<.14 else r.uniform(.156,.21)
        for j in range(r.randint(4,8)):
            angle = r.random()*math.tau
            d = V((math.cos(angle),0,math.sin(angle)))
            p = V((x+r.uniform(-.045,.045),.0,z+r.uniform(-.045,.045)))+d*.027
            side = V((r.uniform(.007,.014),0,r.uniform(-.01,.01)))
            tip = p+d*r.uniform(.35,.91)*h+V((.02,h*r.uniform(.6,1.15),0))
            vs = [bm.verts.new(q) for q in (p-side,p+side,tip)]
            bm.faces.new(vs)
            # Separate reverse side for the game's front-face-only mesh.
            bm.faces.new([bm.verts.new(v.co) for v in reversed(vs)])
    # Fine grass catches light at the front edge of the worn playing area.
    # A sparser band breaks up the silhouette beyond each lawn edge.
    def whiskers(x,z,h,n,width):
        for j in range(n):
            a=r.random()*math.tau
            d=V((math.sin(a),0,math.cos(a)))
            base=V((x+r.uniform(-.06,.06),0,z+r.uniform(-.06,.06)))
            side=V((d.z,0,-d.x))*width
            tip=base+d*r.uniform(.025,.113)+V((.018,h*r.uniform(.7,1),0))
            vs=[bm.verts.new(q) for q in (base-side,base+side,tip)]
            bm.faces.new(vs)
            bm.faces.new([bm.verts.new(v.co) for v in reversed(vs)])
    for i in range(430):
        x,z=r.uniform(-3.7,4.3),r.uniform(2.65,7.51)
        k=dirt(x,z)
        if k>.71 or (abs(x)<1.9 and z<3.35): continue
        whiskers(x,z,r.uniform(.084,.176),4,.009)
    for side in (-1,1):
        for i in range(78):
            x=side*r.uniform(21.3,35.7)
            z=r.uniform(-30,-16.1)
            whiskers(x,z,r.uniform(.18,.242),4,.024)
    # Uneven straw tufts along the compressed vehicle tracks.
    for i in range(184):
        x,z=r.choice([(-6.2,-6.9),(-3.63,-3.5),(4.85,-6.35),(2.33,5.04),
                      (-2.85,6.12),(3.35,-9.33),(-4.57,-12.18)])
        x+=r.gauss(0,.81)
        z+=r.gauss(0,1.2)
        if dirt(x,z)<.61: whiskers(x,z,r.uniform(.151,.236),5,.0145)
    a,b = lin('#59441b'),lin('#e0c571')
    o = obj('tufts',bm,lambda p,n: a+(b-a)*min(1,p.y/.149)**1.22,True)
    o.data.normals_split_custom_set_from_vertices([(0,1,0)]*len(o.data.vertices))
    # Diffuse fill keeps the upward-lit blades readable from both sides.
    m = material().copy()
    m.name = 'grass blades'
    b = m.node_tree.nodes['Principled BSDF']
    pigment = next(n for n in m.node_tree.nodes if n.type=='VERTEX_COLOR')
    m.node_tree.links.new(pigment.outputs[0],b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = .625
    o.data.materials[0] = m
    return o

def fallen():
    """Folded leaves lie among the grass tips and share the low tuft mesh."""
    r=random.Random(1628)
    bm=bmesh.new()
    pigment=bm.verts.layers.float_color.new('alb')
    sites=[(-7.1,-9.6),(6.5,-8.2),(-3.65,3.5),(3.2,4.3),(-1.28,7.63),
           (-12,-8.7),(9.8,5.0),(-6.4,-3.5),(2.8,-6.4),(-2.4,-6.41)]
    colors=[lin(k) for k in ('#c0561b','#e09729','#c37e26','#ebaf32','#b85922','#ab4d1a','#df9b48')]
    for j in range(189):
        x,z=r.choice(sites)
        x+=r.gauss(0,1.83)
        z+=r.gauss(0,1.38)
        if abs(x)<1.83 and abs(z)<3.9: continue
        angle=r.random()*math.tau
        size=r.uniform(.122,.26)
        p=V((x,.015+r.random()*.038,z))
        u=V((math.cos(angle),0,math.sin(angle)))*size
        v=V((-u.z,0,u.x))
        base=r.choice(colors)*r.uniform(.64,1.12)
        ring=[]
        for a,b,y in ((-.48,0,.016),(-.26,.31,.028),(-.06,.21,.009),(.176,.323,.037),
                      (.59,0,.015),(.163,-.285,.014),(-.26,-.304,.025)):
            q=bm.verts.new(p+u*a+v*b+V((0,y,0)))
            q[pigment]=(*(base*(.84+.44*b+.36*a)),1)
            ring.append(q)
        bm.faces.new(ring)
    o=obj('leaf litter',bm)
    o.data.materials.append(material())
    return o
