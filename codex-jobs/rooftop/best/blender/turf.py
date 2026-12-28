"""Poured concrete for the fixed lawn shader, using both game tile samples."""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CACHE = os.path.abspath(os.path.join(os.path.dirname(__file__),'../cache'))
N = 1024
GRASS = (.507,.411,.342)

def field(rng,w,h=None):
    h=h or w
    a=np.pad(rng.standard_normal((h,w)).astype('f'),2,mode='wrap')
    return np.asarray(Image.fromarray(a).resize((N,N),Image.Resampling.BICUBIC,
                      box=(2,2,w+2,h+2)))

def save(name,data):
    Image.fromarray(np.uint8(np.clip(data*255+.5,0,255))).save(os.path.join(CACHE,name+'.png'))

def tile():
    rng=np.random.default_rng(409)
    f=lambda *n:field(rng,*n)
    # Lime bloom, dragged trowel marks, broken aggregate and small pinholes.
    lime=.023*f(4)+.022*f(13)+.019*f(32)+.024*f(86)+.014*f(33,202)
    dust=rng.standard_normal((N,N)).astype('f')
    pits=np.maximum(f(313)-1.47,0)
    t=.505+lime+.036*dust-.13*pits
    save('tile',np.stack([t,.5+lime*.83-.018*dust,np.zeros_like(t)],-1))

def prepare():
    os.makedirs(CACHE,exist_ok=True)
    tile()
    rng=np.random.default_rng(23)
    r=random.Random(238)
    f=lambda w:field(rng,w)
    z,x=np.mgrid[:N,:N]
    x=(x+.5)*35/N-17.5
    z=(z+.5)*41/N-17.5
    def spot(cx,cz,rx,rz):
        return np.exp(-((x-cx)/rx)**2-((z-cz)/rz)**2)
    # Warm overhead lamps, with smaller pools by the door and along the walk.
    direct=.33*spot(0,0,6.1,8.7)
    for lamp in [(-3.48,-3.1,3.22,4.39),(3.8,2.4,3.17,4.4),
                 (-1,5.12,4.23,4.1),(1.2,-7.5,3.62,4.2),
                 (-4.74,-11.9,3.19,3.67),(1.95,-15.24,2.75,2.68)]:
        direct+=.88*spot(*lamp)
    direct+=.5*spot(4.3,17,4.5,4)+.37*spot(12,.1,3.65,4.8)
    # Feather the shoulders of the light pools only toward the walls.
    t=np.clip((np.maximum(abs(x)/11,abs(z)/15)-.32)/.56,0,1)
    blend=.58*t*t*(3-2*t)
    broad=Image.fromarray(np.uint8(np.clip(direct*160,0,255))).filter(ImageFilter.GaussianBlur(46))
    direct+=(np.asarray(broad)/160-direct)*blend
    sky=.64+.4*spot(0,0,12,15)
    wear=.302+f(7)*.039+f(26)*.027+f(89)*.015
    wear-=.055*np.clip(1-2*direct,0,1)
    shade=1+.071*f(11)+.046*f(44)
    # Rust-colored moisture at the scuppers, with a granular drying rim.
    rag=f(48)+.48*f(123)
    for cx,cz in [(-10.6,-9),(-9,-16.3),(9,-16.6),(12.99,8),(-10,17),(-2,20)]:
        t=spot(cx,cz,1.17,1.43)
        stain=np.clip(t*(1+.21*rag),0,1)
        wear+=stain*.193
        shade-=stain*.39+.107*np.exp(-((stain-.29)/.061)**2)
    # Repoured squares have a cooler finish and broken, narrow perimeters.
    for cx,cz,w,h in [(-3.95,3.58,1.38,1.42),(3.89,-6,1.37,1.47),
                       (-5.45,-9.6,1.24,1.21),(.36,8.92,1.07,1.16),
                       (7.64,13.8,1.82,1.82),(10.3,-5.8,1.34,1.48)]:
        q=np.maximum(abs(x-cx)/w,abs(z-cz)/h)+.008*rag
        shade-=.086*(q<1)+.118*(abs(q-1)<.019)
        wear-=.063*(q<1)
    # A few repairs are pale chips with one darker lip.
    flecks=np.maximum(f(544)-2.02,0)
    shade-=flecks*.152
    # Very fine discontinuous expansion joints and branching hairlines.
    damage=Image.new('L',(N*3,N*3))
    d=ImageDraw.Draw(damage)
    def pt(a,b):
        return ((a+17.5)*3*N/35,(b+17.5)*3*N/41)
    def fracture(a,b,angle,count,depth):
        base=angle
        for i in range(count):
            angle=base+.54*(angle-base)+r.uniform(-.62,.62)
            step=r.uniform(.048,.16)
            c=a+math.cos(angle)*step
            e=b+math.sin(angle)*step
            d.line([pt(a,b),pt(c,e)],r.randint(72,162),width=depth+2)
            if depth and r.random()<.075:
                fracture(c,e,angle+r.choice([-1,1])*.95,r.randint(3,12),depth-1)
            a,b=c,e
    for a in np.arange(-13.1,17,5.28):
        d.line([pt(a,-17.5),pt(a,23.5)],49,3)
    for b in np.arange(-16,23,5.85):
        d.line([pt(-17.5,b),pt(17.5,b)],56,3)
    for a,b in [(-1.46,5.22),(-4,-4),(-2.4,-10),(3,1),(-6.2,-10),(1,8)]:
        fracture(a,b,r.uniform(0,6),r.randint(17,29),2)
    for i in range(48):
        fracture(r.uniform(-11,13),r.uniform(-17,21),r.uniform(0,6),r.randint(7,31),1)
    cracks=np.asarray(damage.resize((N,N),Image.Resampling.LANCZOS))/255
    shade*=1-cracks*(1-.24*spot(0,0,4.8,7.4))
    shade-=.114*np.asarray(damage.filter(ImageFilter.GaussianBlur(5)).resize((N,N)))/255
    save('wear',np.clip(wear,.16,.55))
    save('pool',np.stack([np.minimum(1,direct)*shade,np.minimum(1,sky)*shade,0*x],-1))

def shader():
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
        if file!='tile.png': tex.extension='EXTEND'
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
    # Preview the ground map's direct and indirect factors together.
    from palette import SUN_COLOR, POWER, AMBIENT
    from place import SUN
    direct=np.array(SUN_COLOR)*POWER*SUN.y
    ratio=direct/(direct+AMBIENT)
    sun,sky,_=sample('pool.png',add(mul(x,1/35),.5),mul(add(23.5,mul(z,-1)),1/41))
    light=op('ADD',scale(tuple(ratio),sun),scale(tuple(1-ratio),sky),True)
    link(scale(scale(mix.outputs[0],add(1,mul(-.2,rim))),light),b.inputs['Base Color'])
    return m
