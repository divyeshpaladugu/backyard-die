"""Sparse short blades catch the light along the worn edges."""
import math, random, bmesh
from kit import obj,lin,V,material
from place import dirt

def blades():
    r = random.Random(133)
    bm = bmesh.new()
    for _ in range(4800):
        x,z = r.uniform(-16.5,16.5),r.uniform(-16.6,18)
        if r.random() < .67:
            x,z = r.uniform(-9,9),r.uniform(-16.6,8.4)
        # Tufts encroach on the broken outer edges and open joints.
        rim=4460<=_<4630
        if rim:
            x=r.choice([-3.95,.85])+r.uniform(-.19,.19)
            z=r.uniform(-16,-8.97)
            if _>4585:
                x,z=r.uniform(-3.94,.85),r.choice([-13.94,-11.44,-9.05])+r.uniform(-.035,.035)
        elif _>=4630:
            # Small clumps around the worn patches catch sunlight low in frame.
            x,z=r.choice([(-2.42,4.67),(1.93,6.38),(-1.04,7.09),(3.56,-4.75),(-5.68,-9.31)])
            x+=r.uniform(-.96,.96)
            z+=r.uniform(-.89,.89)
        elif -3.86 < x < .76 and -16.8 < z < -8.98: continue
        k = dirt(x,z)
        if rim or _>=4630: k=.31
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
    # A sparser band breaks up the silhouette beyond each side hedge.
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
    # The neighbors' houses stand where the far side blades were.
    gone=[v for v in bm.verts if abs(v.co.x)>27.5]
    bmesh.ops.delete(bm,geom=gone,context='VERTS')
    a,b = lin('#514925'),lin('#c7bd77')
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
