"""Paint the sea in one strip inside the things atlas."""
import math,os
import numpy as np
import bpy,bmesh
from PIL import Image
from kit import obj
from turf import CACHE

W=2016
WATER=416
PIER_X,PIER_Z,PIER_SLOPE=-3.88,-69.,.726
BAY,BAYS=.941,70


def brush(seed,h):
    rng=np.random.default_rng(seed)
    def noise(nx,ny):
        a=np.pad(rng.standard_normal((ny,nx)).astype('f'),2,mode='wrap')
        return np.asarray(Image.fromarray(a).resize((W,h),Image.Resampling.BICUBIC,
                          box=(2,2,nx+2,ny+2)))
    return noise

def gradient(t,stops):
    values=[list(bytes.fromhex(c)) for _,c in stops]
    return np.stack([np.interp(t,[k for k,c in stops],channel) for channel in zip(*values)],axis=-1)

def ramp(a,b,t):
    k=np.clip((t-a)/(b-a),0,1)
    return k*k*(3-2*k)

def mix(a,b,t):
    return a+(b-a)*t[...,None]

def save(name,rgb):
    Image.fromarray(np.round(np.clip(rgb,0,255)).astype('u1')).save(os.path.join(CACHE,name+'.png'))

def horizon(x):
    # Straight reaches across the bay. The changes of bearing sit behind
    # the lookout and the pier, with the ends buried in the headlands.
    if x<-36: return -74.78-.54545*(x+36)
    if x<0: return -83.60-.245*x
    if x<26: return -83.60+.318*x
    return -75.332+.54545*(x-26)

def water():
    noise=brush(55,WATER)
    j,i=np.mgrid[:WATER,:W]
    x=(i/(W-1)-.5)*152
    z=-30+(np.array([horizon(u) for u in x[0]])+30)*(1-j/(WATER-1))
    # Depth from the tideline. Keep a dry lip around the three land edges.
    deep=-z-37.2-.139*x+4*np.sin(x*.059)*ramp(26,65,abs(x))
    d=deep+.23*noise(12,3)+.087*noise(98,5)+.038*noise(440,6)
    bg=gradient(d,[(-5,'C7A986'),(-2,'C9A98A'),(-1,'BC917B'),(-.14,'BD9A88'),
                  (.22,'C9B6AE'),(1,'CABCB7'),(3.2,'ABC1B9'),(5.5,'8FB5AC'),
                  (13,'88A7AC'),(19,'9EAEB6'),(30,'ABA7B3'),(53,'CCAEAF')])
    shimmer=noise(43,142)*4+noise(120,261)*6.8+noise(347,357)*5
    shine=np.exp(-((x+23+.29*deep)/13)**2)
    bg+=((shine*ramp(1,13,d))[...,None]*[36,15,11]+
         ((shimmer+noise(13,74)*4)*ramp(-2,2,d)*ramp(55,32,d))[...,None])
    for offset,height in [(12.5,.82),(5.4,1.)]:
        crest=d-offset+.38*noise(29,3)+.12*noise(91,6)+.08*noise(336,8)
        mass=ramp(-1.1,1.1,noise(14,2))
        face=ramp(-1.83,-.23,crest)*ramp(.21,0,crest)*height
        bg=mix(bg,np.array([54,114,101]),face*(.28+.48*mass))
        surf=ramp(-.4,1.3,noise(16,2)+.46*mass+2.9*np.exp(-((x+15)/3.7)**2))
        bubbles=noise(371,146)+noise(950,332)
        foam=ramp(-1.16-surf*.65,0,crest+bubbles*.233)*ramp(.52,.03,crest)*surf
        bg=mix(bg,np.array([255,245,232]),np.clip(foam*height*1.55,0,.98))
    lace=noise(580,256)*.46+noise(1385,381)*.33
    edge=ramp(-.1,.14,d)*ramp(1.69,.0,d+lace*.57)
    bg=mix(bg,np.array([255,243,230]),np.clip(edge*(.9+lace*.54),0,1))
    grains=noise(1470,395)*6.2+noise(565,228)*4.8
    sunlit=np.array([198.,169.,137.])+grains[...,None]
    bg+=(grains*ramp(-1,-4,d))[...,None]
    bg=mix(sunlit,bg,ramp(.0,4.,-z-30)*ramp(76,67,abs(x)))
    # Ground the piles with reflected uprights, broken into fragments by
    # ripples, and a broader shadow cast by the deck. Same spacing as mesh.
    u=x-PIER_X
    v=z-PIER_Z
    m=math.hypot(1,PIER_SLOPE)
    along=(u+v*PIER_SLOPE)/m
    across=(v-u*PIER_SLOPE)/m
    run=ramp(-1.7,.75,along)*ramp(BAYS*BAY+.9,BAYS*BAY-.2,along)
    ripple=noise(45,301)+.59*noise(583,358)
    shadow=ramp(2.56,.66,abs(across+.61+.113*ripple))
    foot=np.abs((along+.5*BAY+.062*ripple)%BAY-.5*BAY)
    post=np.exp(-((foot/.162)**2+((abs(across)-1.085)/.45)**2))
    streak=abs((along-.56*(across-1.085)+.5*BAY+ripple*.112)%BAY-.5*BAY)
    reflected=np.exp(-((streak/.187)**2+((across-1.76)/1.28)**2))
    shade=run*np.clip(.35*shadow+.55*post+.48*reflected+.064*ripple*shadow,0,.95)
    bg=mix(bg,np.array([76,64,76]),shade)
    bg=mix(bg,np.minimum(bg,[202,188,165]),ramp(-.5,-2,d))
    # Finish the distant water with rose haze. Attenuate the high
    # frequency wave detail at the line where it meets the game sky.
    sea_air=gradient(x,[(-65,'C5B0B6'),(-23,'CEB3B7'),(52,'B6AAB4')])
    bg=mix(bg,sea_air,ramp(41,0,j)*.79)
    save('breakers',bg)

def screen(name,rows):
    bm=bmesh.new()
    uv=bm.loops.layers.uv.new('uv')
    prev=None
    for j,row in enumerate(rows):
        verts=[bm.verts.new(p) for p in row]
        if prev:
            for i in range(len(verts)-1):
                face=bm.faces.new([prev[i],prev[i+1],verts[i+1],verts[i]])
                for l,(u,v) in zip(face.loops,[(i,j-1),(i+1,j-1),(i+1,j),(i,j)]):
                    l[uv].uv=(u/(len(verts)-1),v/(len(rows)-1))
        prev=verts
    o=obj(name,bm)
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    nt=m.node_tree
    tex=nt.nodes.new('ShaderNodeTexImage')
    tex.image=bpy.data.images.load(os.path.join(CACHE,name+'.png'))
    tex.image.pack()
    tex.extension='EXTEND'
    em=nt.nodes.new('ShaderNodeEmission')
    nt.links.new(tex.outputs[0],em.inputs[0])
    nt.links.new(em.outputs[0],nt.nodes['Material Output'].inputs[0])
    o.data.materials.append(m)
    for ray in ['shadow','diffuse','glossy','transmission','volume_scatter']:
        setattr(o,'visible_'+ray,False)
    return o

def backdrop():
    water()
    sea=screen('breakers',[[(x,0,z(x)) for x in range(-76,77,2)] for z in [lambda x:-30,horizon]])
    return [sea]
