"""Cream folding shelters. Sewn ridge, tensioned roof panels and hanging hems."""
import math
import bmesh
from kit import V, obj, join, box, tube, lin, material

def tents(hard,soft):
    canvas = material().copy()
    canvas.name = 'ivory duck'
    bs = canvas.node_tree.nodes['Principled BSDF']
    # Transmitted light through the thin fabric, including the shaded wall.
    bs.inputs['Emission Color'].default_value = (.122,.101,.082,1)
    bs.inputs['Emission Strength'].default_value = 1
    def cloth(name, panels, col, density):
        bm = bmesh.new()
        for patch in panels:
            prev = None
            for row in patch:
                vs = [bm.verts.new(v) for v in row]
                if prev:
                    for a,b,c,d in zip(prev,prev[1:],vs[1:],vs):
                        bm.faces.new((a,b,c,d))
                prev = vs
        o = obj(name,bm,col,True)
        o.data.materials[0] = canvas
        o['dens'] = density
        hard.append(o)
    tau = math.tau
    for idx,(x,z,w) in enumerate([(-5.47,-14.60,3.37),(1.57,-14.31,3.45)]):
        c = V((x,0,z-w))
        parts, roof, skirt = [],[],[]
        height = 5.355-idx*.10
        for i in range(4):
            out = V(((0,0,1),(1,0,0),(0,0,-1),(-1,0,0))[i])
            side = V((out.z,0,-out.x))
            def pos(u,v,y):
                p = c + side*u + out*v + V((0,y,0))
                # Wider outboard bay over the teal truck.
                if idx and p.x>x: p.x += (p.x-x)*.71
                return p
            def peak(u,t):
                ripple = math.sin((u*3+t*.21)*tau)*.012*math.cos(u*1.57)
                y = height + 1.78*t - (.29-.10*u*u)*math.sin(t*math.pi)
                return pos(u*w*(1-t),w*(1-t),y+(ripple-.045*(1-u*u))*(1-t))
            roof.append([[peak(j/6,t) for j in range(-6,7)] for t in (0,.065,.23,.48,.74,.91,.992)])
            parts.append(tube([peak(-1,t) for t in (0,.23,.48,.74,.91,1)],.018,'#ebddbe',5))
            def flap(u,t):
                fold = math.sin(12*t+u*2+i)*(.026+.018*u*u)+.009*math.sin(u*21+2*i+t)
                sag = (1-u*u)*(.035+.018*math.sin(u*5))
                return pos(u*w,w+.007+fold*(.78+.22*math.cos(7*u)),height-.72+.73*t-sag)
            skirt.append([[flap(j/9,t) for j in range(-9,10)] for t in (0,.08,.24,.42,.64,.82,1)])
            for h in (0,1):
                parts.append(tube([flap(j/4,h)+out*.009 for j in range(-4,5)],.016,'#e8d7b2',5))
            p = pos(-w+.095,w-.095,0)
            def post(y,sz,col):
                parts.append(box(p+V((0,y,0)),sz,col,0))
            post(1.05,(.087,2.10,.087),'#d5d4c4')
            post(3.39,(.111,2.83,.111),'#e6e4d8')
            post(2.01,(.14,.112,.14),'#595552')
            post(4.57,(.147,.19,.147),'#625c53')
            post(.031,(.225,.062,.22),'#777064')
        parts.append(box((x,height+1.77,z-w),(.105,.09,.105),'#fff5db',.02))
        cloth('hip',roof,'#e9dccb',.91)
        cloth('valance',skirt,'#f0debf',1.24)
        soft.append(join(parts,'folding frame'))
    # A continuous backdrop clipped to the back rails. Keep the center seam
    # away from either player's head in the two mirrored aiming views.
    def rear(u,t):
        sway = (.09*math.cos(5*u)+.06*math.sin(8*u+t*2))*(1-t)
        return (u, .072+4.99*t+.032*math.sin(u*4)*(1-t),-20.76+sway+.16*math.sin(t*3.14))
    for lo,hi in ((-8.8,-2.06),(-2.06,2.49)):
        patch=[[rear(lo+(hi-lo)*j/26,t) for j in range(27)] for t in (0,.04,.13,.28,.50,.73,.91,1)]
        cloth('windbreak',[patch],'#f7e7c7',1.25)
