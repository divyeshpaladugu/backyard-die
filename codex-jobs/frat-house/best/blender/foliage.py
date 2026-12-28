"""Branch sprays painted into one atlas. All positions and light are in yard space."""
import math, random, os
import bpy, bmesh
import numpy as np
from PIL import Image, ImageDraw
from mathutils import Vector as V, noise
from kit import lin, obj, material
from place import SUN

def atlas(path):
    # Upper half: lobed oak leaves. Lower half: denser distant twigs.
    rng = random.Random(775)
    N = 256
    sheet = Image.new('RGBA', (4*N, 4*N))
    for cell in range(16):
        im = Image.new('RGBA', (N*3, N*3))
        dr = ImageDraw.Draw(im)
        def pt(p): return tuple(round(x*3) for x in p)
        def draw_leaf(root, end, width):
            v = V(end)-root
            perp = V((-v.y,v.x)).normalized()*width
            bend = rng.uniform(-.31,.31)
            def loc(t, s=0):
                return pt(root+t*v + perp*(s + bend*math.sin(t*math.pi)))
            color = np.array(rng.choice([(188,196,92),(202,202,105),(152,170,74),(172,185,80),(206,209,112)]))
            if cell >= 8:
                color = color*.33+np.array([115,139,82])
            def rgb(f): return tuple(np.minimum(color*f,255).astype(int).tolist())
            for side in (-1,1):
                strength = rng.uniform(.87,1.06)
                rim = []
                for i in range(33):
                    t = i/32
                    lobe = 1-.38*(.5+.5*math.cos(8*math.pi*t+.48*side))**2 if cell < 8 else 1
                    w = math.sin(t*math.pi)**.67*(.82+.36*t)*lobe
                    rim.append(loc(t, side*w*rng.uniform(.94,1.04)))
                dr.polygon(rim+[loc(i/8) for i in range(8,-1,-1)],rgb(strength))
                if cell < 8:
                    for t in (.13,.37,.62,.86):
                        dr.line([loc(t-.1),loc(t,side*.75*math.sin(math.pi*t)**.6)],rgb(strength*1.1),2)
            dr.line([loc(i/16) for i in range(16)],rgb(1.13),3)
        def twig(a,b,w):
            dr.line([pt(a),pt(b)],(138,117,59),w)
        bx = rng.uniform(108,146)
        base = V((bx,246))
        tip = V((rng.uniform(105,150),69))
        twig(base,tip,9)
        if cell < 8:
            # A second, shaded twig fills gaps at the base of an oak spray.
            # The four sparse variants are used on the outermost twigs.
            if cell >= 4:
                for sign in (-1,1):
                    for j in range(3):
                        a = V((bx+sign*12,228-j*68))
                        b = V((128+sign*(98-j*6),235-j*84))
                        twig(base,a,6)
                        draw_leaf(a,b,19)
                for j in (-1,1):
                    draw_leaf(V((134,125)),V((128+53*j,18)),19)
            leaves = []
            for s in [-1,1]:
                for i in range(3):
                    t = .09+.32*i+rng.uniform(-.07,.08)
                    a = base.lerp(tip,t)
                    end = V((128+s*(111-i*14+rng.uniform(-7,6)), (202,133,55)[i]+rng.uniform(-18,14)))
                    leaves.append((a,end,rng.uniform(20,29)))
            leaves.append((base.lerp(tip,.82),V((rng.uniform(95,161),9)),25))
            for a,b,w in leaves:
                twig(a,b,5)
                draw_leaf(a.lerp(b,.13),b,w)
        else:
            for s in [-1,1]:
                for i in range(3):
                    a = base.lerp(tip,.04+.31*i+rng.uniform(-.04,.04))
                    b = V((128+s*(87-8*i), (199,132,71)[i]+rng.uniform(-12,12)))
                    twig(a,b,6)
                    for j in range(5):
                        start = a.lerp(b,.16*j)
                        end = start+V((s*rng.uniform(18,50),(-1 if j%2 else .5)*rng.uniform(31,54)))
                        draw_leaf(start,end,rng.uniform(11,19))
            for j in range(3):
                draw_leaf(tip+V((0,15)),V((128+(j-1)*42,10+abs(j-1)*24)),16)
            # Break up the distant outlines with a finer second layer of leaflets.
            for j in range(34):
                a = rng.random()*math.tau
                length = rng.uniform(26,92)
                direction = V((math.cos(a),math.sin(a)))
                origin = V((128,122))+direction*(length-26)
                draw_leaf(origin, origin+direction*38,rng.uniform(7,13))
        sheet.paste(im.resize((N,N),Image.Resampling.LANCZOS), (cell%4*N, cell//4*N))
    from magnolia import leaf_tile
    for j in range(4):
        sheet.paste(leaf_tile(j,N),(j*N,0))
    # Fill RGB right through the transparent texels to avoid dark mip fringes.
    pix = np.array(sheet)
    pix[pix[:,:,3]<25,:3] = [170,181,85]
    Image.fromarray(pix).save(path)

def leaf_material():
    path = os.path.abspath(os.path.join(os.path.dirname(__file__),'../cache/leaf.png'))
    atlas(path)
    m = bpy.data.materials.new('cutout')
    m.use_nodes = True
    nt = m.node_tree
    node, link = nt.nodes.new, nt.links.new
    tex = node('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(path)
    tex.image.pack()
    tint = node('ShaderNodeVertexColor')
    tint.layer_name = 'light'
    product = node('ShaderNodeVectorMath')
    product.operation = 'MULTIPLY'
    link(tex.outputs[0], product.inputs[0])
    link(tint.outputs[0], product.inputs[1])
    paint = node('ShaderNodeEmission')
    link(product.outputs[0],paint.inputs[0])
    mask = node('ShaderNodeMath')
    mask.operation = 'GREATER_THAN'
    mask.inputs[1].default_value = .5
    link(tex.outputs['Alpha'],mask.inputs[0])
    mix = node('ShaderNodeMixShader')
    link(mask.outputs[0],mix.inputs[0])
    link(node('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1])
    link(paint.outputs[0],mix.inputs[2])
    link(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
    return m

class Sprays:
    def __init__(self):
        self.bm = bmesh.new()
        self.uv = self.bm.loops.layers.uv.new('uv')
        self.color = self.bm.verts.layers.float_color.new('light')
        self.rng = random.Random(325)
    def add(self, p, normal, span, light, distant, dense=False):
        r = self.rng
        axis = (normal+V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))).normalized()
        if dense:
            # Face the canopy interior towards the yard so that the deep
            # sprays cover more of the core than edge-on leaves would.
            view = (V((0,6,5))-p).normalized()
            if axis.dot(view)<0: axis.negate()
            axis = axis.lerp(view,.52).normalized()
        side = axis.orthogonal().normalized()
        t = r.random()*math.tau
        along = side*math.cos(t)+axis.cross(side)*math.sin(t)
        across = axis.cross(along)
        cell = r.randrange(4,8) if dense else r.randrange(8)+8*distant
        if cell<4: cell+=4
        corners = [(0,0),(1,0),(1,1),(0,1)]
        points = [p+span*((x-.5)*across+(y-.5)*along) for x,y in corners]
        if (max(v.x for v in points) >= -9.01 and min(v.x for v in points) <= 9.01
                and max(v.z for v in points) >= -11.01 and min(v.z for v in points) <= 16.01):
            return
        vs = []
        for (x,y),pos in zip(corners,points):
            v = self.bm.verts.new(pos)
            v[self.color] = (*np.clip(light*(.81+y*.19),0,1),1)
            vs.append(v)
        for l,(x,y) in zip(self.bm.faces.new(vs).loops,corners):
            l[self.uv].uv = ((cell%4+.015+x*.97)/4,1-(cell//4+.985-y*.97)/4)
    def finish(self):
        o = obj('leaf', self.bm)
        o.data.materials.append(leaf_material())
        return o

sprays = Sprays()

def distant_material():
    # Match the vertex lighting of each inner clump to its own outer sprays.
    if 'hazy crown' in bpy.data.materials:
        return bpy.data.materials['hazy crown']
    m = bpy.data.materials.new('hazy crown')
    m.use_nodes = True
    nt = m.node_tree
    pigment = nt.nodes.new('ShaderNodeVertexColor')
    pigment.layer_name = 'alb'
    paint = nt.nodes.new('ShaderNodeEmission')
    nt.links.new(pigment.outputs[0],paint.inputs[0])
    nt.links.new(paint.outputs[0],nt.nodes['Material Output'].inputs[0])
    return m

def crown(center, radii, seed, distant=False, bush=False):
    """Cloud of lobes with broken surface. Skip buried patches before making quads."""
    r = random.Random(seed)
    c = V(center)
    scale = V(radii)
    size = scale.x
    oak = not (distant or bush)
    haze = min(.32,max(.05,(math.hypot(c.x,c.z+8)-15)*.009)) if distant else 0
    backdrop = distant and c.z < -18 and -21 < c.x < 21
    def distant_light(n,p):
        # Light upper lobes as a group, with deeper pockets below each fork.
        k = .18+.33*n.dot(SUN)+.34*n.y+.105*math.sin(seed*2.31)+.039*(p.y-8)
        k += .43*noise.noise(p*.81)+.21*noise.noise(p*2.4)
        k = max(0,min(1,k))
        tint = np.array([.075,.112,.09])+np.array([.58,.54,.47])*k
        return tint*(1-haze)+np.array([.42,.48,.46])*haze
    low = lin('#414c21') if not bush else lin('#395f2e')
    high = lin('#95a349') if not bush else lin('#76994b')
    bm = bmesh.new()
    color = bm.verts.layers.float_color.new('alb')
    bumps = [V((math.sin(i*2.4),r.uniform(-1,1),math.cos(i*2.4))).normalized() for i in range(7)]
    def point(n):
        bulge = max(n.dot(d) for d in bumps)
        depth = .85+.22*noise.noise(c*3+n*3.4)+.38*max(0,bulge-.67)
        return c+n*scale*depth
    # Inner masses carry color variation all the way into the silhouette.
    verts = bmesh.ops.create_icosphere(bm,subdivisions=2 if bush or (distant and not backdrop) else 3,radius=1)['verts']
    for v in verts:
        n = v.co.normalized()
        v.co = point(n)
        if oak:
            # Keep the opaque volume deep inside the irregular leaf shell.
            v.co = c+(v.co-c)*r.uniform(.39,.73)
        elif distant:
            v.co = c+(v.co-c)*r.uniform(.56,.79)
        k = np.clip(.24+.25*n.y+.17*n.dot(SUN)+r.uniform(-.25,.21),0,1)
        if distant:
            v[color] = (*(distant_light(n,v.co)*np.array([.38,.50,.21])*r.uniform(.79,1.08)),0)
        elif oak:
            v[color] = (*(lin('#4d501f')*(.48+k*.5)*r.uniform(.58,1.25)),0)
        else:
            v[color] = (*(low*(1-k)+high*k),0)
    core = obj('canopy',bm,smooth=True)
    core.data.materials.append(distant_material() if not bush else material())
    width = (1.35 if backdrop else 2.14) if distant else (1.18 if oak else .65)
    count = int(4*math.pi*size**2/width**2*(2.68 if backdrop else 1.44 if distant else 3.33 if oak else 2.41))
    for i in range(count):
        y = 1-2*(i+r.random())/count
        a = i*2.4+r.uniform(-.32,.32)
        h = math.sqrt(1-y*y)
        n = V((h*math.cos(a),y,h*math.sin(a)))
        p = point(n)+n*(width*r.uniform(-.04,.22))
        if distant:
            view = V((-c.x,6-c.y,4-c.z)).normalized()
            if n.dot(view) < -.43: continue
            # Tilt the sprays facing the yard to fill occasional holes on lit crowns.
            if backdrop and n.dot(view) > .20:
                n = n.lerp(view,.26).normalized()
        if oak:
            # Break up the outer edge, leave fewer cards hidden behind the trunk.
            if n.dot(V((-c.x,6-c.y,4-c.z)).normalized()) < -.57: continue
            p = c+(p-c)*r.uniform(.85,1.05)
        sun = np.clip(.24+.39*n.dot(SUN)+.19*n.y+.31*noise.noise(p*1.7)+r.uniform(-.28,.28),0,1)
        rgb = np.array([.09,.142,.102])+np.array([.48,.74,.63])*sun**1.7
        if distant:
            rgb = distant_light(n,p)*r.uniform(.96,1.09)
            if backdrop and c.x > 9 and n.dot(view) > .10 and i%2==0:
                # A staggered inner layer over bright gaps in the east crown.
                sprays.add(c+(p-c)*.78,view,width*1.04,rgb*.84,True)
        elif not bush:
            rgb = np.array([.094,.103,.086])+np.array([1.02,.89,.67])*sun**1.55
            if i%3==0:
                inner = c+(p-c)*.68
                sprays.add(inner,n,width*r.uniform(.94,1.24),rgb*.57,False,True)
        sprays.add(p,n,width*r.uniform(.76,1.28),rgb,distant)
    return core
