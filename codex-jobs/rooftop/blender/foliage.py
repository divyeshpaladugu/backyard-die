"""Sea oats bent by a light onshore breeze. Binary coverage on both faces."""
import math, random, os
import bpy, bmesh
import numpy as np
from PIL import Image, ImageDraw
from kit import obj,lin
from coast import dune
from dunes import palms,palm_cell

def atlas(path):
    n=256
    sheet=Image.new('RGBA',(4*n,4*n),(201,184,122,0))
    for j in range(16):
        r=random.Random(j+11)
        cell=Image.new('RGBA',(n,n),(201,184,122,0))
        d=ImageDraw.Draw(cell)
        if j>=12:
            palm_cell(d,r)
            sheet.paste(cell,(j%4*n,j//4*n))
            continue
        for k in range(r.randint(14,22)):
            x=r.uniform(109,147)
            bend=r.uniform(-1,1)
            width=r.uniform(1.2,3.2)
            h=(1-abs(bend)*.47)*r.uniform(112,235)
            straw=r.random()<.36
            tone=r.uniform(.75,1.)
            color=np.array([243,210,141] if straw else [187,184,110])
            for i in range(12):
                def pt(t,w):
                    return (x+bend*96*t**1.53+12*t+w*(1-t**1.55),249-h*t+38*bend**2*t**3)
                t=i/12
                shade=tuple((color*tone*(.59+t*.47)).astype(int))
                d.polygon([pt(t,-width),pt(t,width),pt(t+1/12,width),pt(t+1/12,-width)],shade)
                if i<9:d.line([pt(t,0),pt(t+1/12,0)],tuple(int(c*.79) for c in shade))
            if straw and r.random()<.38:
                a,b=pt(1,0)
                d.line((a,b,a+9*bend,b-11),fill=(240,207,139),width=4)
        sheet.paste(cell,(j%4*n,j//4*n))
    sheet.save(path)

def leaf_material():
    from turf import CACHE
    path=os.path.join(CACHE,'leaf.png')
    atlas(path)
    m=bpy.data.materials.new('dune blades')
    m.use_nodes=True
    nt=m.node_tree
    new,link=nt.nodes.new,nt.links.new
    tex=new('ShaderNodeTexImage')
    tex.image=bpy.data.images.load(path)
    tex.image.pack()
    tint=new('ShaderNodeVertexColor')
    tint.layer_name='light'
    product=new('ShaderNodeVectorMath')
    product.operation='MULTIPLY'
    link(tex.outputs[0],product.inputs[0])
    link(tint.outputs[0],product.inputs[1])
    paint=new('ShaderNodeEmission')
    link(product.outputs[0],paint.inputs[0])
    mask=new('ShaderNodeMath')
    mask.operation='GREATER_THAN'
    mask.inputs[1].default_value=.5
    link(tex.outputs['Alpha'],mask.inputs[0])
    mix=new('ShaderNodeMixShader')
    link(mask.outputs[0],mix.inputs[0])
    link(new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1])
    link(paint.outputs[0],mix.inputs[2])
    link(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
    return m

def marram(far):
    bm=bmesh.new()
    uv=bm.loops.layers.uv.new('uv')
    tint=bm.verts.layers.float_color.new('light')
    r=random.Random(999)
    def bunch(x,z,h):
        y=dune(x,z)-.052*h
        spin=r.uniform(0,math.tau)
        for k in range(3):
            cell=r.randrange(12)
            vs=[]
            angle=spin+k*math.pi/3
            size=h*r.uniform(.72,1.14)
            strength=r.uniform(.78,.98)
            coords=[(0,0),(1,0),(1,1),(0,1)]
            for u,v in coords:
                d=(u-.5)*size
                p=(x+math.cos(angle)*d,y+v*size,z+math.sin(angle)*d)
                vert=bm.verts.new(p)
                vert[tint]=(*(np.array([1.,.89,.8])*strength*(.55+.45*v)),1)
                vs.append(vert)
            for l,(u,v) in zip(bm.faces.new(vs).loops,coords):
                l[uv].uv=((cell%4+.01+.98*u)/4,1-(cell//4+.99-.98*v)/4)
    def clump(x,z,h,n):
        for i in range(n):
            a=r.uniform(0,math.tau)
            t=r.random()
            dx,dz=x+t*h*math.cos(a)*1.52,z+t*h*math.sin(a)
            s=r.uniform(.52,1.15)*h*(1-.44*t)
            if abs(dx)>9.04+s*.6 or dz<-11.04-s*.6 or dz>16.04+s*.6:
                bunch(dx,dz,s)
    for x,z,h in [(-11.57,-15.6,2.28),(-9.84,-14.9,1.38),(-10.1,-10,.94),
                  (4.43,-20.2,1.42),(5.5,-15,1.24),(9.1,-11.9,1.52)]:
        clump(x,z,h,23)
    for sign in [1,-1]:
        for i in range(52):
            clump(sign*r.uniform(11,48),r.uniform(-18,42),r.uniform(.8,2.65),r.randint(5,11))
    for i in range(27):
        clump(r.uniform(-15,15),r.uniform(19,45),r.uniform(1.4,2.2),9)
    for side in [-1,1]:
        for i in range(12):
            clump(side*r.uniform(6,21),r.uniform(24,30),r.uniform(.89,1.73),13)
    palms(bm,uv,tint,far)
    o=obj('leaf',bm)
    o.data.materials.append(leaf_material())
    return o
