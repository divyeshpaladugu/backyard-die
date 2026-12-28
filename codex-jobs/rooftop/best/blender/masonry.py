"""Hard-baked brick and stone. All surfaces and gradients are in world feet."""
import math, os, random
import bmesh, bpy
import numpy as np
from kit import V, lin, obj, box, join, tube, ball
from turf import CACHE, N, field, save

LEFT,RIGHT,FRONT,BACK=-11.45,13.9,-16.74,20.8
HUT=-16.05
DOOR=2.16

def tile():
    # Sixteen courses of running bond. Soft bevels catch the string light.
    rng=np.random.default_rng(554)
    f=lambda n:field(rng,n)
    y,x=np.mgrid[:N,:N]
    y=y+.8*f(23)+.53*f(132)
    row=np.floor(y/64).astype(int)
    x=x+row*83+1.2*f(25)+f(89)
    col=np.floor(x/(N/6)).astype(int)
    h,v=(x%(N/6)-N/12),y%64-32
    radius=7
    a,b=abs(h)-N/12+radius+2.3,abs(v)-32+radius+2.4
    dist=np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0)-radius
    side=np.where(a>b,-np.sign(h)*.47,-np.sign(v))
    bevel=np.exp(-((dist+3.4)/3.2)**2)*side
    tint=rng.normal(0,.044,(16,6))[row%16,col%6]
    g=1+.025*f(12)+.039*f(92)+.024*f(286)+.03*rng.normal(size=(N,N))
    g*=np.where(dist>0,.735,1+tint+.21*bevel)
    # Occasional spalled paint at brick shoulders. Small connected flakes
    # follow the mortar instead of sprinkling noise over every face.
    chipped=np.zeros_like(g)
    rough=f(65)*.41+f(224)*.24
    for course,column,dx,dy in [(1,2,-.62,.56),(4,5,.73,-.53),(8,1,.56,.64),
                                 (11,3,-.79,-.62),(14,0,.31,-.71)]:
        here=(row%16==course)&(col%6==column)&(dist<0)
        eroded=((h/85-dx)/.28)**2+((v/32-dy)/.4)**2+rough
        chipped[here]=np.clip(1.13-eroded[here],0,1)
    g*=1-.41*chipped
    save('masonry',np.clip(g*.65,.2,1))

def wash(name,brick=False):
    # A camera-visible painted component for the indirect and local lamp wash.
    # Keep material emission out of global illumination and other light bakes.
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    m.cycles.emission_sampling='NONE'
    t=m.node_tree
    new,link=t.nodes.new,t.links.new
    a=new('ShaderNodeVertexColor')
    a.layer_name='alb'
    tex=new('ShaderNodeTexCoord').outputs['Object']
    if brick:
        xyz=new('ShaderNodeSeparateXYZ')
        link(tex,xyz.inputs[0])
        uv=new('ShaderNodeCombineXYZ')
        add=new('ShaderNodeMath')
        add.operation='ADD'
        link(xyz.outputs[0],add.inputs[0])
        link(xyz.outputs[2],add.inputs[1])
        link(add.outputs[0],uv.inputs[0])
        link(xyz.outputs[1],uv.inputs[1])
        scale=new('ShaderNodeVectorMath')
        scale.operation='SCALE'
        scale.inputs['Scale'].default_value=1/4.56
        link(uv.outputs[0],scale.inputs[0])
        img=new('ShaderNodeTexImage')
        img.image=bpy.data.images.load(os.path.join(CACHE,'masonry.png'))
        img.image.colorspace_settings.name='Non-Color'
        img.image.pack()
        link(scale.outputs[0],img.inputs[0])
        factor=img.outputs[0]
    else:
        n=new('ShaderNodeTexNoise')
        n.inputs['Scale'].default_value=4.7
        n.inputs['Detail'].default_value=5
        if name=='Steel':
            grain=new('ShaderNodeVectorMath')
            grain.operation='MULTIPLY'
            link(tex,grain.inputs[0])
            grain.inputs[1].default_value=(3.7,.31,1)
            link(grain.outputs[0],n.inputs[0])
        else:
            link(tex,n.inputs[0])
        remap=new('ShaderNodeMapRange')
        remap.inputs[3].default_value=.515 if name=='Steel' else .43
        remap.inputs[4].default_value=.785 if name=='Steel' else .87
        link(n.outputs[0],remap.inputs[0])
        factor=remap.outputs[0]
    mixed=new('ShaderNodeVectorMath')
    mixed.operation='MULTIPLY'
    link(a.outputs[0],mixed.inputs[0])
    link(factor,mixed.inputs[1])
    diffuse=new('ShaderNodeBsdfDiffuse')
    link(mixed.outputs[0],diffuse.inputs['Color'])
    em=new('ShaderNodeEmission')
    em.inputs[1].default_value=1.54
    link(mixed.outputs[0],em.inputs[0])
    mix=new('ShaderNodeMixShader')
    mix.inputs[0].default_value=.84
    link(diffuse.outputs[0],mix.inputs[1])
    link(em.outputs[0],mix.inputs[2])
    link(mix.outputs[0],t.nodes['Material Output'].inputs[0])
    return m

def grid(name,lo,hi,alt,top,z,normal,fn,spacing=.81):
    """Upright wall facing inward. Horizontal coordinate increases along tangent."""
    bm=bmesh.new()
    n=V(normal)
    tangent=V((n.z,0,-n.x))
    last=None
    for y in np.linspace(alt,top,math.ceil((top-alt)/spacing)+1):
        line=[bm.verts.new(n*z+tangent*t+V((0,y,0)))
              for t in np.linspace(lo,hi,math.ceil((hi-lo)/spacing)+1)]
        if last:
            for a,b,c,d in zip(last,last[1:],line[1:],line):
                bm.faces.new((a,b,c,d))
        last=line
    return obj(name,bm,fn)

def color(p,n):
    x,y,z=p
    # Slightly cooler at return walls, darkest in corners and along the flashing.
    key=math.exp(-((x+3)/8.8)**2-((z+16)/6)**2)
    back=math.exp(-((x-2)/12)**2-((z-19)/10)**2)
    edge=math.exp(-(z/11)**2)
    shade=.56+.44*min(1,max(y,0)/.98)
    shade*=1-.52*math.exp(-((y-3.31)/.188)**2)
    glints=sum(math.exp(-((x-h)/.82)**2) for h in [-7.24,-5.24,-3.25,-1.32])
    glints*=math.exp(-((z+16.8)/.76)**2-((y-3.42)/.51)**2)
    return glints*lin('#895a36')*.56+shade*(lin('#505463')+lin('#ab8853')*key+lin('#896c4a')*(back+.74*edge))

def build(hard,far):
    tile()
    brick=wash('Painted common brick',True)
    stone=wash('Stone and plaster')
    def keep(parts,name,mat,density):
        o=join(parts,name) if len(parts)>1 else parts[0]
        o.name=name
        o.data.materials.clear()
        o.data.materials.append(mat)
        o['dens']=density
        hard.append(o)
    facade,cap=[],[]
    r=random.Random(123)
    for n,d,lo,hi in [((0,0,1),FRONT,LEFT,RIGHT),((1,0,0),LEFT,-BACK,-FRONT),
                       ((0,0,-1),-BACK,-RIGHT,-LEFT),((-1,0,0),-RIGHT,FRONT,BACK)]:
        normal=V(n)
        tangent=V((n[2],0,-n[0]))
        def slab(a,b,y,h,w,c,bev=.018,offset=-.23):
            p=normal*(d+offset)+tangent*((a+b)*.5)+V((0,y,0))
            return box(p,(b-a,h,w) if n[2] else (w,h,b-a),c,bev)
        facade.append(grid('face',lo,hi,-.04,3.36,d,n,color,.57))
        # The back of the parapet is hidden by the coping in play views.
        facade.append(grid('return',-hi,-lo,-.08,3.36,-d+.46,-normal,color,2.))
        # Recessed mortar underneath the individual stones closes each
        # joint. The drip groove forms a fine line of shade above the brick.
        edges=np.linspace(lo-.23,hi+.23,round((hi-lo)/3.15)+1)
        cap.append(slab(lo-.22,hi+.22,3.304,.073,.575,lambda p,n:color(p,n)*.55,.007))
        for a,b in zip(edges,edges[1:]):
            f=r.uniform(.885,1.07)
            def limestone(p,n):
                h=p.y
                end=min(abs(p.dot(tangent)-a),abs(p.dot(tangent)-b))
                k=.69 if end<.036 else 1.
                return color(p,n)*f*k*(.96 if h>3.58 else .79 if h>3.48 else .63)
            cap.append(slab(a+.023,b-.023,3.47,.29,.68,limestone,.033))
            if b<edges[-1]:
                cap.append(slab(b-.03,b+.03,3.465,.267,.637,lambda p,n:color(p,n)*.34,0))
            cap.append(slab(a,b,.18,.385,.56,lambda p,n:color(p,n)*.77,.014))
    keep(facade,'parapet',brick,1.0)
    keep(cap,'coping',stone,.92)
    # Stair enclosure. Front is flush with the parapet except for a small return.
    def plaster(p,n):
        x,y,z=p
        base=lin('#a7896e')*(.52+.49*math.exp(-((x-2)/4.15)**2))*(.54+.46*min(1,y))
        lamp=math.exp(-((x-DOOR)/1.21)**2-((y-5.84)/.68)**2)
        spill=math.exp(-((x-DOOR)/1.89)**2-((y-4.88)/1.8)**2)
        return (base+lamp*lin('#ffdaa0')*.91+spill*lin('#996332')*.62)*(1-.29*math.exp(-((y-7.11)/.26)**2))
    parts=[grid('stair',.02,6.6,0,7.13,HUT,(0,0,1),plaster,.19),
           grid('west',FRONT,HUT,0,7.13,-.02,(-1,0,0),plaster),
           grid('east',-HUT,-FRONT,0,7.13,6.6,(1,0,0),plaster)]
    keep(parts,'stair hut',brick,1.35)
    keep([box((3.31,7.26,-16.68),(6.93,.32,1.64),lambda p,n:plaster(p,n)*.81,.046,cuts=6)],'lintel',stone,.91)
    # Zinc door with subdued oxidized drips. Keep the center light enough
    # behind the player's face in both aim and defense.
    from city import night
    from mathutils import noise
    dents=[(-.74,4.27,.187,.074),(.52,1.03,.239,.101),
           (-.59,.64,.32,.097),(.68,3.09,.095,.163)]
    def steel(p,n):
        x,y,z=p
        u=x-DOOR
        edge=max(0,min(1.23-abs(u),y,5.49-y))
        streak=noise.noise(V((u*8.9,y*.73,5.81)))
        washout=noise.noise(V((u*2.77,y*.44,4.1)))
        base=lin('#998a78')*(.67+.33*min(1,y*.72))
        spill=math.exp(-((u+.02)/1.24)**2-((y-5.63)/1.29)**2)
        base+=spill*lin('#e1af73')*.82
        ox=(.47+.27*streak)*math.exp(-edge*12)
        ox+=.76*math.exp(-y*3.4)*(.77+.55*washout)
        for h in (.74,2.93,4.82):
            ox+=.68*math.exp(-((u+1.13)/.115)**2-((y-h+.19)/.59)**2)
        ox+=.16*math.exp(-((u+1.17)/.113)**2)*(.91+.41*washout)
        # Rain streaks and abraded kick area, interrupted at the latch.
        value=(.936+.061*math.cos(1.7*u))*(.78+.22*min(1,edge*6))
        value+=.061*streak+.044*washout
        # Narrow rain tracks below the folded top edge. Keep a clear center.
        for a,length in [(-1.1,1.53),(-.76,.78),(.51,.59),(.88,1.49)]:
            streakline=math.exp(-((u-a)/.041)**2-max(0,5.49-y)/length)
            value-=.18*streakline
            ox+=.21*streakline
        for a,h,w,radius in dents:
            v=(y-h)/radius
            value+=.34*v*math.exp(-((u-a)/w)**2-v*v)
        for a,h,w,slope in [(-.31,.51,.48,.062),(-.5,.65,.27,-.14),
                             (.76,2.56,.27,.23),(-.14,3.81,.31,-.11)]:
            v=y-h-slope*(u-a)
            value+=.158*math.exp(-((u-a)/w)**2-(v/.038)**2)
        ox=min(.88,ox)
        return (base*(1-ox)+lin('#794622')*ox)*value
    door=grid('sheet',DOOR-1.23,DOOR+1.23,.03,5.49,HUT+.138,(0,0,1),steel,.057)
    for vert in door.data.vertices:
        x,y,z=vert.co
        for a,h,w,radius in dents:
            vert.co.z-=.027*math.exp(-((x-DOOR-a)/w)**2-((y-h)/radius)**2)
    keep([door],'door',wash('Steel'),1.79)
    frame=[box((DOOR,2.77,HUT+.036),(2.59,5.54,.082),'#483e38',.012)]
    for x in (DOOR-1.319,DOOR+1.319):
        frame.append(box((x,2.81,HUT+.076),(.13,5.62,.189),'#8c7962',.014))
        frame.append(box((x,2.81,HUT+.17),(.067,5.62,.04),'#b19a79',.009))
    frame.append(box((DOOR,5.575,HUT+.07),(2.77,.14,.22),'#9a876a',.016))
    frame.append(box((DOOR,.045,HUT+.14),(2.74,.09,.36),'#8e7b65',.018))
    for y in (.74,2.93,4.82):
        x=DOOR-1.24
        frame.append(tube([(x,y-.112,HUT+.17),(x,y+.112,HUT+.17)],.031,'#634935',8))
    x,y,z=DOOR+1.037,2.72,HUT+.172
    frame.append(box((x,y,z),(.17,.52,.085),'#aa9377',.016))
    frame.append(tube([(x,y,z),(x,y,z+.16),(x-.075,y,z+.21),(x-.36,y,z+.21)],.046,'#bcaa90',10))
    frame.append(tube([(x,y-.136,z+.04),(x,y-.136,z+.083)],.047,'#534539',8))
    o=join(frame,'metalwork')
    o['dens']=1.17
    hard.append(o)
    # Gooseneck lamp. Its light pool is part of the brick and steel colors.
    x,z=DOOR,HUT+.64
    enamel='#4e4740'
    def disc(y1,y2,r,c):
        return tube([(x,y1,z),(x,y2,z)],r,c,24,smooth=False)
    lamp=[tube([(x,6.8,HUT),(x,6.8,HUT+.096)],.13,enamel,16),
          tube([(x,6.8,HUT),(x,6.8,z-.23),(x,6.77,z-.116),(x,6.69,z-.036),(x,6.57,z),(x,6.44,z)],.041,enamel,10),
          disc(6.41,6.6,[.13,.099],enamel),
          tube([(x,h,z) for h in [6.13,6.17,6.29,6.36,6.42]],
               [.464,.451,.318,.168,.121],enamel,24),
          disc(6.123,6.147,.485,'#302e30')]
    lamp.append(tube([(.06,.28,HUT+.13),(.06,6.88,HUT+.13),(.06,7.04,HUT+.06)],.063,'#584739',10))
    for h in (.41,2.7,5.38):
        lamp.append(tube([(.06,h,HUT+.13),(.06,h+.07,HUT+.13)],.078,'#766658',10))
    for h0,h1,rad in [(7.38,8.38,.107),(8.32,8.37,.21),(8.37,8.46,[.201,.058])]:
        lamp.append(tube([(3.27,h0,-16.8),(3.27,h1,-16.8)],rad,'#493e35',12))
    o=join(lamp,'lamp')
    o['dens']=1.09
    hard.append(o)
    far.append(night(join([disc(6.106,6.122,.44,'#f4ba60'),
                            ball((x,6.105,z),(.17,.094,.17),'#fffbd3',2)],'lamp glass')))
