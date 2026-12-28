"""Branch sprays painted into one atlas. All positions and light are in yard space."""
import math, random, os
import bpy, bmesh
import numpy as np
from PIL import Image, ImageDraw
from mathutils import Vector as V, noise
from kit import lin, obj, material
from place import SUN

def atlas(path):
    N=256
    sheet=Image.new('RGBA',(4*N,4*N))
    for j in range(16):
        cell=soft_clump(j) if j<4 else branch_tip(j)
        sheet.paste(cell,(j%4*N,j//4*N))
    # Fill RGB right through the transparent texels to avoid dark mip fringes.
    pix = np.array(sheet)
    pix[pix[:,:,3]<25,:3] = [223,219,209]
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


def soft_clump(cell):
    """A light and shade pattern for small sprays at long viewing distances."""
    r=random.Random(1227+cell)
    im=Image.new('RGBA',(512,512))
    draw=ImageDraw.Draw(im)
    for i in range(84):
        a=2.39996*i
        d=176*math.sqrt(1-i/84)*r.uniform(.72,1.2)
        x=256+d*math.cos(a)
        y=252+d*math.sin(a)
        size=r.uniform(37,69)
        lum=201+r.uniform(-10,10)+(254-y)*.067
        for k in range(72):
            t=r.random()*math.tau
            u=math.sqrt(r.random())*size
            px,py=x+u*math.cos(t),y+u*math.sin(t)
            if not (13<px<499 and 13<py<499): continue
            rad=r.uniform(3.2,10.8)
            f=int(min(255,lum+r.uniform(-12,12)-(py-y)*.21))
            draw.ellipse((px-rad,py-rad*.85,px+rad,py+rad*.85),(f,f,f,255))
    return im.resize((256,256),Image.Resampling.LANCZOS)

def tree_line():
    """Two staggered layers of trees against the pale horizon. The shorter
    crowns in the north leave the upper stands and light towers visible."""
    r=random.Random(441)
    fog=lin('#ebe0cc')
    palette=list(map(lin,('#995229','#c38034','#8b593b','#8f813c','#946033','#6f6039','#ab5533')))
    def clump(center,side,w,h,c,stem=False):
        vertical=V((0,h,0))
        vs=[]
        coords=[(0,0),(1,0),(1,1),(0,1)]
        for x,y in coords:
            v=sprays.bm.verts.new(center+side*((x-.5)*w)+vertical*(y-.5))
            v[sprays.color]=(*np.minimum(1,c*(.94+.44*y)),1)
            vs.append(v)
        cell=r.randrange(4)
        for loop,(x,y) in zip(sprays.bm.faces.new(vs).loops,coords):
            u,v=(.42+.16*x,.24+.46*y) if stem else (.012+x*.976,.012+y*.976)
            loop[sprays.uv].uv=((cell+u)/4,1-(1-v)/4)
    for count,distance,mist in ((86,78,.43),(85,57,.173)):
        for i in range(count):
            a=(i+r.uniform(-.29,.29))*math.tau/count
            f=V((math.sin(a),0,-math.cos(a)))
            side=V((math.cos(a),0,math.sin(a)))
            p=f*(distance+r.uniform(-4,4))
            near_stands=max(0,min(1,(.458-abs(f.x-.05))*13)) if f.z<0 else 0
            if near_stands>.85: continue
            # Keep a stepped skyline. Open up the sky behind the tall maple.
            north=max(0,min(1,(-f.z-.70)*6.8))
            high=r.uniform(7.2,13.6)*(1-.51*near_stands)*(1-.49*north)
            air=mist+.124*north
            c=r.choice(palette)
            # Stagger smaller crowns behind the maple. They share the
            # horizon light while keeping distinct sunlit green and gold.
            west=max(0,min(1,(.225-abs(f.x+.46))/.09)) if f.z<-.65 else 0
            if west:
                high*=1-west*(.38 if i%3 else .04)
                air+=.19*west
                color=lin(('#d6b242','#b4c868','#f0ce77','#9fb357')[i%4])
                c=(1-west)*c+west*color
            for j in range(7):
                y=r.uniform(.48,.82) if j>1 else .036
                w=r.uniform(6.1,10.8)*(1-.34*west)
                pos=p+side*r.uniform(-3.8,3.8)+V((0,high*y,0))+f*r.uniform(-1.4,1.4)
                tint=c*(.18+.88*y)+lin('#463731')*.20
                # A low band of undergrowth lets the shaded trunks show.
                if j<2:
                    tint=lin('#6b6731')*r.uniform(.58,1.21)
                    w*=.76
                elif j==2:
                    x0=p+V((0,high*.288,0))
                    clump(x0,side,.298,high*.58,lin('#453721')*.73+fog*air*.51,True)
                height=high*r.uniform(.54,.85)*(1-.18*west) if j>1 else r.uniform(.91,2.06)
                if j<2 and distance<65 and i%3: continue
                veil=air if j>1 else air*.45
                clump(pos,side,w,height,tint*(1-veil)+fog*veil)

def branch_tip(cell):
    """Small irregular groups of sunlit and shaded leaves. The broadest
    spray is less than a foot across on the nearest tree."""
    r=random.Random(720+cell)
    im=Image.new('RGBA',(512,512))
    dr=ImageDraw.Draw(im)
    for i in range(13 if cell<8 else 20):
        a=2.4*i+cell
        d=r.uniform(52,173)
        cx,cy=256+d*math.cos(a),256+d*math.sin(a)
        strength=r.uniform(165,232)
        for j in range(9 if cell<8 else 13):
            t=r.random()*math.tau
            w=r.uniform(6,79)
            x,y=cx+w*math.cos(t),cy+w*math.sin(t)
            if min(x,512-x,y,512-y)<39: continue
            turn=t+r.uniform(-1.31,1.31)
            dx,dy=math.cos(turn),math.sin(turn)
            radius=r.uniform(13,34)
            c=min(255,int(strength+r.uniform(-25,27)+(256-y)*.069))
            poly=[(x+radius*(dx*u-dy*v),y+radius*(dy*u+dx*v)) for u,v in
                  ((-1,0),(-.46,-.55),(-.21,-.46),(.1,-.6),(.87,-.29),(1.14,0),(.41,.44),(.19,.37),(-.33,.51))]
            dr.polygon(poly,(c,c,int(.955*c),255))
    return im.resize((256,256),Image.Resampling.LANCZOS)
