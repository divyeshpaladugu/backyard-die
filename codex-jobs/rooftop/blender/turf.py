"""Linear data maps. R dry sand, G compacted sand, B unused in tile."""
import math, random, os
import numpy as np
from PIL import Image

CACHE = os.path.abspath(os.path.join(os.path.dirname(__file__),'../cache'))
N = 1024
GRASS = (.727,.578,.412)

def field(rng,w,h=None):
    h=h or w
    a=np.pad(rng.standard_normal((h,w)).astype('f'),2,mode='wrap')
    return np.asarray(Image.fromarray(a).resize((N,N),Image.Resampling.BICUBIC,
                      box=(2,2,w+2,h+2)))

def tile():
    # The game samples this height shading twice, swapping axes at 17 ft.
    rng=np.random.default_rng(409)
    noise=lambda *n:field(rng,*n)
    y,x=np.mgrid[:N,:N]/N
    phase=math.tau*(23*x+6*y)+noise(8,9)*1.55+noise(22,21)*.77
    ripple=np.sin(phase)*np.clip(noise(7)*.32+.57,0,1)
    # Each small depression has a sharp, raised lip on the sunward side,
    # followed by a crescent in shade and a broader lit slope. Wrap marks
    # through the tile boundary, including partial rims.
    pits=np.zeros((N,N),'f')
    for i in range(1370):
        cx,cy=rng.integers(0,N,2)
        rx=rng.uniform(4,25)
        ry=rx*rng.uniform(.64,1.28)
        v,u=np.mgrid[-int(1.4*ry):int(1.4*ry)+1,-int(1.4*rx):int(1.4*rx)+1]
        dx=u/rx; dy=v/ry
        across=(dx+dy)*.707
        along=(dx-dy)*.707
        curve=along+.71-rng.uniform(.2,.89)*across*across+.16*np.sin(4*across+cx)
        strength=np.exp(-2.2*across**4)
        lip=np.exp(-((curve+.056)/.095)**2)
        hollow=np.exp(-((curve-.21)/.305)**2)
        pits[(cy+v)%N,(cx+u)%N]+=strength*(.78*lip-hollow)*rng.uniform(.48,1.17)
    grain=noise(220)*3+noise(501)*4.5+rng.standard_normal(x.shape)*4.5
    dry=np.clip(136+6*ripple+noise(9)*1.2+pits*65+grain,62,134)
    # Fine grains and shell grit cut across the larger forms. A shallow
    # scratch catches the low light on the opposite edge of each grain.
    speck=rng.random(dry.shape)>.974
    dry=np.clip(dry-speck*rng.uniform(23,91,dry.shape)+12*np.roll(speck,1,axis=1),38,134)
    wet=199+ripple*8+noise(37)*5+pits*58+grain*2.4-speck*74
    rgb=np.stack([dry,wet,np.full_like(wet,128)],axis=-1)
    Image.fromarray(np.clip(np.rint(rgb*.5)*2,0,255).astype('u1')).save(os.path.join(CACHE,'tile.png'))

def prepare():
    os.makedirs(CACHE,exist_ok=True)
    tile()
    rng=np.random.default_rng(23)
    z,x=np.mgrid[:N,:N]
    x=(x+.5)*35/N-17.5
    z=(z+.5)*41/N-17.5
    worn=np.maximum.reduce([np.exp(-((x-cx)/a)**2-((z-cz)/b)**2)
          for cx,cz,a,b in [(0,5.1,4.2,2.6),(0,-5.4,4.9,2.1),(-3.1,0,1.5,6),(3.1,0,1.5,6)]])
    # A small change of wear here models shading without crossing into
    # the shader's full brown dirt band. Fade to the same tile at the edges.
    edge=np.clip(np.minimum(17.5-abs(x),20.5-abs(z-3))/3,0,1)
    mask=.335+.057*worn+.004*field(rng,23)+.004*field(rng,91)
    # Direct the wear gradient across each hollow, keeping the sunlit lip
    # one or two ground texels across. Softer impressions near the sea.
    hollow=np.zeros_like(mask)
    for j in range(3,87):
        for i in range(3,83):
            cx=(i+.5*(j%2)+rng.uniform(-.49,.49))*.403-17.5
            cz=(j+rng.uniform(-.51,.51))*.455-17.5
            rx=rng.uniform(.095,.244)
            rz=rng.uniform(.115,.29)
            iz,ix=round((cz+17.5)*N/41),round((cx+17.5)*N/35)
            s=np.s_[iz-13:iz+14,ix-13:ix+14]
            u,v=(x[s]-cx)/rx,(z[s]-cz)/rz
            a=rng.uniform(-.98,.21)
            along=u*math.cos(a)+v*math.sin(a)
            across=v*math.cos(a)-u*math.sin(a)
            rim=along+.78-rng.uniform(.12,.84)*across**2+.1*across**3
            rim+=rng.uniform(.025,.185)*np.sin(across*5+cx*3)
            bite=np.exp(-((rim-.255)/rng.uniform(.41,.67))**2)*np.exp(-1.68*across**4)
            roll=np.exp(-((rim+.12)/.17)**2)*np.exp(-1.07*across**4)
            hollow[s]+=rng.uniform(.39,1.18)*(.153*bite-.14*roll)
    mask+=hollow*(1-.56*worn)
    # Walking trails and scuffed prints. Alternate the arch and toe fan.
    def step(cx,cz,angle,side,depth):
        j,i=int((cz+17.5)*N/41),int((cx+17.5)*N/35)
        s=np.s_[max(j-25,0):j+25,max(i-25,0):i+25]
        u,v=x[s]-cx,z[s]-cz
        co,si=math.cos(angle),math.sin(angle)
        a,b=side*(u*co+v*si),v*co-u*si
        def pad(dx,dz,w,h):
            return np.exp(-(((a-dx)/w)**2+((b-dz)/h)**2)**1.65)
        impression=np.maximum.reduce([pad(.008,.265,.116,.141),pad(.053,.067,.079,.209),
                                      pad(0,-.154,.16,.135)])
        for k in range(5):
            impression=np.maximum(impression,pad(-.114+.061*k,-.338+.005*k*k,.048-.004*k,.065-.007*k))
        # Shaded inside wall toward the sun and a raised, sunlit far lip.
        near=np.roll(impression,(1,-1),axis=(0,1))
        far=np.roll(impression,(-1,2),axis=(0,1))
        lip=np.roll(impression,(1,-3),axis=(0,1))
        cut=np.clip(1.34*impression+.46*near-.5*lip,0,1)
        mask[s]+=depth*(.69*cut+.98*near-1.08*far-.94*lip)
    for cx,cz,angle,n in [(-.96,10,-.34,6),(-2.35,8.55,-.22,5),(3.1,10,.02,11),(-8,-1,.52,10),(2,-7,.19,6),
                           (6,6,1.88,7),(-5.3,4,-.42,8),(10,17,2.8,5),(-2.5,-5,-.82,6)]:
        for k in range(n):
            side=(-1)**k
            step(cx+.23*side*math.cos(angle),cz+.23*side*math.sin(angle),
                 angle-.14*side,side,rng.uniform(.09,.121))
            angle+=rng.normal()*.095
            cx+=1.79*math.sin(angle); cz-=1.79*math.cos(angle)
    for i in range(30):
        step(rng.uniform(-4,4),rng.choice([-1,1])*rng.uniform(4,7),rng.uniform(-3,3),
             rng.choice([-1,1]),rng.uniform(.045,.087))
    # A short pivot by the near end of the table. Break up the soft
    # edges of the compacted sand where heels came down twice.
    for cx,cz,angle,side,d in [(-.71,4.9,-.64,-1,.139),(.18,5.26,.31,1,.131),
                              (1.1,4.48,-.84,1,.108),(-.11,4.17,.78,-1,.09)]:
        step(cx,cz,angle,side,d)
    mask+=field(rng,516)*.012*(.43+worn)
    mask=.335+edge*(np.clip(mask,.24,.49)-.335)
    Image.fromarray(np.clip(np.round(mask*255),0,255).astype('u1')).save(os.path.join(CACHE,'wear.png'))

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
        # Carry wear across the shared edge and feather it into dry sand.
        dx=add(op('ABSOLUTE',x,0),-17.5)
        dz=add(op('ABSOLUTE',add(z,-3),0),-20.5)
        fade=smooth(0,3,op('MAXIMUM',dx,dz))
        wear=add(wear,mul(fade,add(.335,mul(wear,-1))))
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
