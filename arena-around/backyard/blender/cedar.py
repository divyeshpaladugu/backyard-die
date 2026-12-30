"""Procedural grain for baking the fence. The intermediate map is Blender-only."""
import os
import numpy as np
from PIL import Image
import bpy
from kit import lin

def cedar():
    rng = np.random.default_rng(865)
    y,x = np.mgrid[:768,:2048].astype('f')/128
    warp = np.zeros_like(x)
    knots = np.zeros_like(x)
    for i in range(16):
        for _ in range(rng.integers(0,3)):
            dx = x-i-rng.uniform(.16,.84)
            dy = y-rng.uniform(.37,5.5)
            r = rng.uniform(.029,.082)
            d = np.hypot(dx,dy*.56+.22*dx)/r
            warp -= dx*np.exp(-.2*d*d)*.78
            knots += .40*np.exp(-2*d*d)+.19*np.exp(-((d-1)*4)**2)+.07*np.exp(-((d-1.7)*5)**2)
    def noise(w,h):
        return np.array(Image.fromarray(rng.standard_normal((h,w)).astype('f')).resize((2048,768),Image.Resampling.BICUBIC))
    u = x+warp+noise(26,4)*.016+noise(110,8)*.005+noise(480,44)*.0015
    j = (u*128).astype(int).clip(0,2047)
    i = np.arange(768)[:,None]
    grain = (noise(95,5)*.052+noise(421,7)*.052+noise(970,13)*.055+noise(1870,55)*.038)[i,j]
    tone = .91+grain*1.36-knots*.76+.019*noise(1550,350)
    path = os.path.abspath(os.path.join(os.path.dirname(__file__),'../cache/cedar.png'))
    Image.fromarray(np.clip(255*tone,0,255).astype('u1')).save(path)
    m = bpy.data.materials.new('silver cedar')
    m.use_nodes = True
    nt = m.node_tree
    new,link = nt.nodes.new,nt.links.new
    uv = new('ShaderNodeAttribute')
    uv.attribute_name = 'plank'
    tex = new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(path)
    tex.image.colorspace_settings.name = 'Non-Color'
    tex.image.pack()
    link(uv.outputs['Vector'],tex.inputs[0])
    mul = new('ShaderNodeVectorMath')
    mul.operation = 'MULTIPLY'
    color = new('ShaderNodeVertexColor')
    color.layer_name = 'alb'
    link(color.outputs[0],mul.inputs[0])
    link(tex.outputs[0],mul.inputs[1])
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 1
    b.inputs['Specular IOR Level'].default_value = 0
    link(mul.outputs[0],b.inputs['Base Color'])
    # Soft fill on the shaded cedar, baked with the rest of the yard.
    fill = new('ShaderNodeVectorMath')
    fill.operation = 'MULTIPLY'
    link(mul.outputs[0],fill.inputs[0])
    fill.inputs[1].default_value = (1.01,1.,1.125)
    link(fill.outputs[0],b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = .195
    return m

def board(o,mat,ax,start,width,index,rail=False):
    o.data.materials.clear()
    o.data.materials.append(mat)
    uv = o.data.attributes.new('plank','FLOAT_VECTOR','POINT')
    for v in o.data.vertices:
        if rail:
            u = .5+(v.co.y-start)
            vtex = v.co[ax]/6
        else:
            u = min(.997,max(.003,(v.co[ax]-start)/width))
            vtex = 1-(v.co.y+.08)/6
        uv.data[v.index].vector = (((index*7)%16+u)/16,vtex,0)
    return o
