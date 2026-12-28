"""Sparse short blades catch the light along the worn edges."""
import math, random, bmesh
from kit import obj,lin,V,material
from place import dirt

def blades():
    r = random.Random(133)
    bm = bmesh.new()
    for _ in range(4460):
        x,z = r.uniform(-16.5,16.5),r.uniform(-16.6,18)
        if r.random() < .67:
            x,z = r.uniform(-9,9),r.uniform(-16.6,8.4)
        k = dirt(x,z)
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
    a,b = lin('#635823'),lin('#ffe07b')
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
