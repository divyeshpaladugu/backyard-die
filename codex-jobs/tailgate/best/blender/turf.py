"""Shared linear data maps for the preview and game. R grass and G dirt in tile."""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw

CACHE = os.path.abspath(os.path.join(os.path.dirname(__file__),'../cache'))
N = 1024
GRASS = (.276,.353,.073)

def tile():
    rng = np.random.default_rng(404)
    r = random.Random(907)
    def clouds(n):
        # Wrap the border before interpolating for seamless repetition.
        a = np.pad(rng.standard_normal((n,n)).astype('f'),2,mode='wrap')
        return np.asarray(Image.fromarray(a).resize((N,N),Image.Resampling.BICUBIC,box=(2,2,n+2,n+2)))
    def layer(count,paint):
        pad = 40
        im = Image.new('L',(N+pad*2,N+pad*2),128)
        draw = ImageDraw.Draw(im)
        for _ in range(count):
            x,y = r.randrange(N),r.randrange(N)
            paint(draw,x+pad,y+pad)
        buf = np.array(im,dtype='f')-128
        a = buf[pad:-pad,pad:-pad].copy()
        for i in (-1,0,1):
            for j in (-1,0,1):
                if i==j==0: continue
                x,y = max(0,i*N-pad),max(0,j*N-pad)
                x1,y1 = min(N,N+i*N+pad),min(N,N+j*N+pad)
                patch = buf[y+pad-j*N:y1+pad-j*N,x+pad-i*N:x1+pad-i*N]
                target = a[y:y1,x:x1]
                target[patch!=0] = patch[patch!=0]
        return a
    flow = clouds(18)
    def blades(draw,x,y):
        angle = flow[y-40,x-40]*.88+r.uniform(-1.25,1.25)
        for _ in range(3):
            t = angle+r.uniform(-.65,.65)
            h = r.uniform(5,16)
            a,b = x+r.uniform(-6,6),y+r.uniform(-6,6)
            dx,dy = math.sin(t),math.cos(t)
            k = r.randrange(24,235)
            w = r.uniform(.42,1.02)
            draw.polygon([(a-w*dy,b+w*dx),(a+w*dy,b-w*dx),(a+h*dx,b+h*dy)],k)
    def grit(draw,x,y):
        s = 1+r.random()**4*6
        draw.ellipse((x-s*.65,y-s*.35,x+s*1.2,y+s*.88),r.randrange(8,87))
        draw.ellipse((x-s,y-s*.74,x+s*.64,y+s*.4),r.randrange(80,232))
        if s>2: draw.line((x-s*.56,y-s*.54,x+s*.12,y-s*.6),r.randrange(157,239))
    blades_map = layer(39700,blades)
    # A few wind-combed patches of straw run across the short grass. The
    # two scales in the game tile break up the repetition of these patches.
    grass = 104+clouds(5)*13+clouds(26)*11+clouds(82)*12+blades_map*1.20+clouds(512)*8
    soil = 111+clouds(8)*25+clouds(44)*25+clouds(175)*25+clouds(610)*34+layer(6900,grit)*1.32
    def stubble(draw,x,y):
        direction=flow[y-40,x-40]*.41-.27
        for j in range(10):
            a,b=x+r.uniform(-14,14),y+r.uniform(-9,9)
            theta=direction+r.uniform(-.53,.53)
            length=r.uniform(6,23)
            draw.line((a,b,a+length*math.sin(theta),b+length*math.cos(theta)),
                      r.randint(160,244),r.choice((1,2,2)))
    dry=np.clip((clouds(4)+.66*clouds(14)+.29*clouds(53)-.26)*.89,0,1)
    stems=layer(7660,stubble)*dry
    grass+=dry*11+stems*.72
    soil+=dry*7+stems*.60
    rgb = np.stack([grass,soil,np.full_like(soil,128)],axis=-1)
    # Drop one low bit of procedural noise before lossless data compression.
    im = Image.fromarray(np.clip(np.rint(rgb*.5)*2,0,255).astype('u1'))
    im.save(os.path.join(CACHE,'tile.png'))

def prepare():
    from place import X0,X1,Z0,Z1,dirt
    os.makedirs(CACHE,exist_ok=True)
    tile()
    # Row zero is the -Z edge, matching the raw ground map.
    X = [X0-.5+(i+.5)/N*(X1-X0+1) for i in range(N)]
    Z = [Z0-.5+(j+.5)/N*(Z1-Z0+1) for j in range(N)]
    mask = np.array([[dirt(x,z) for x in X] for z in Z])
    # Trace of dry thatch in open grass. Only the brightest blade tips
    # reach the dirt blend threshold, preserving the game's fixed palette.
    mask = .427+.473*mask
    Image.fromarray(np.round(mask*255).astype('u1')).save(os.path.join(CACHE,'wear.png'))

def shader(outer=False):
    """Match the two tile samples, linear data channels and smoothsteps in the game."""
    import bpy
    m = bpy.data.materials.new('turf')
    m.use_nodes = True
    nt = m.node_tree
    new,link = nt.nodes.new,nt.links.new
    def connect(source,socket):
        if isinstance(source,(float,int,tuple)): socket.default_value = source
        else: link(source,socket)
    def op(code,a,b,vector=False):
        n = new('ShaderNodeVectorMath' if vector else 'ShaderNodeMath')
        n.operation = code
        connect(a,n.inputs[0])
        connect(b,n.inputs[1])
        return n.outputs[0]
    def add(a,b): return op('ADD',a,b)
    def mul(a,b): return op('MULTIPLY',a,b)
    def smooth(lo,hi,x):
        f = new('ShaderNodeMapRange')
        f.interpolation_type = 'SMOOTHSTEP'
        link(x,f.inputs[0])
        f.inputs[1].default_value = lo
        f.inputs[2].default_value = hi
        return f.outputs[0]
    def sample(file,u,v):
        tex = new('ShaderNodeTexImage')
        tex.image = bpy.data.images.load(os.path.join(CACHE,file),check_existing=True)
        tex.image.colorspace_settings.name = 'Non-Color'
        if file=='wear.png': tex.extension='EXTEND'
        xyz = new('ShaderNodeCombineXYZ')
        link(u,xyz.inputs[0])
        link(v,xyz.inputs[1])
        link(xyz.outputs[0],tex.inputs[0])
        data = new('ShaderNodeSeparateXYZ')
        link(tex.outputs[0],data.inputs[0])
        return data.outputs
    coords = new('ShaderNodeSeparateXYZ')
    link(new('ShaderNodeTexCoord').outputs['Object'],coords.inputs[0])
    x,y,z = coords.outputs
    wear = sample('wear.png',add(mul(x,1/35),.5),mul(add(23.5,mul(z,-1)),1/41))[0]
    if outer:
        # Carry wear across the shared edge and feather it out into grass.
        dx=add(op('ABSOLUTE',x,0),-17.5)
        dz=add(op('ABSOLUTE',add(z,-3),0),-20.5)
        fade=smooth(0,3,op('MAXIMUM',dx,dz))
        wear=add(wear,mul(fade,add(.427,mul(wear,-1))))
    a = sample('tile.png',mul(x,1/6),mul(z,1/6))
    b = sample('tile.png',add(mul(z,1/17),.3),add(mul(x,1/17),.3))
    gr = add(add(a[0],mul(b[0],.8)),-.9)
    di = add(add(a[1],mul(b[1],.6)),-.8)
    k = smooth(.34,.66,add(wear,mul(gr,.55)))
    scale = lambda color,x: op('MULTIPLY',color,x,True)
    g = op('ADD',scale(GRASS,add(1,mul(gr,.95))),scale((.05,.03,0),op('MAXIMUM',0,gr)),True)
    d = scale((.434,.270,.147),add(1,mul(di,.8)))
    mix = new('ShaderNodeMixRGB')
    for i,s in enumerate((k,g,d)): link(s,mix.inputs[i])
    rim = mul(smooth(0,.5,k),add(1,mul(-1,smooth(.5,1,k))))
    b = nt.nodes['Principled BSDF']
    b.inputs['Specular IOR Level'].default_value = 0
    b.inputs['Roughness'].default_value = 1
    link(scale(mix.outputs[0],add(1,mul(-.2,rim))),b.inputs['Base Color'])
    return m
