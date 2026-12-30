"""Concrete walk, hedge and trees around the playable lawn."""
from kit import *
from house import group, quads, weather
from foliage import crown, sprays
from PIL import Image, ImageDraw

def flat(a,b,z,t,y,tone):
    return ([(a,y,z),(a,y,t),(b,y,t),(b,y,z)],tone)

def reach(a):
    # The tree line stays put behind the frat house and swings out around the neighbors.
    front=math.degrees(math.acos(max(-1,min(1,-math.sin(a)))))
    t=min(1,max(0,(front-32)/30)); return 1+(.36+.24*max(0,math.sin(a)))*t*t*(3-2*t)

def path(hard):
    rng=random.Random(134)
    # Direction changes along the cracks, with finer hairlines off the main run.
    tone=Image.new('L',(480,750),255)
    draw=ImageDraw.Draw(tone)
    def crack(x,z,ang,n,w):
        for i in range(n):
            d=ang+rng.uniform(-.92,.92)
            xx=x+math.cos(d)*rng.uniform(5,17)
            zz=z+math.sin(d)*rng.uniform(5,17)
            draw.line((x,z,xx,zz),rng.randint(66,139),w)
            if w>1 and rng.random()<.21:
                crack(xx,zz,d+rng.choice([-1.03,1.1]),rng.randint(2,9),1)
            x,z=xx,zz
    for args in [(480,102,2.57,24,4),(0,317,-.41,16,3),(153,501,-1.11,16,3),
                 (480,641,3.69,20,3),(18,749,-.84,28,4),(0,137,.59,8,2)]:
        crack(*args)
    for _ in range(1200):
        x,z=rng.randrange(480),rng.randrange(750)
        r=rng.randint(1,3)
        if min(x,480-x,z%250,250-z%250)<rng.uniform(1,26): draw.ellipse((x-r,z-r,x+r,z+r),rng.randint(55,185))
    pix=np.asarray(tone,dtype='f')/255
    im=bpy.data.images.new('spalling',480,750)
    im.colorspace_settings.name='Non-Color'
    im.pixels.foreach_set(np.stack([pix,pix,pix,np.ones_like(pix)],-1).ravel())
    im.pack()
    m=weather('aggregate',(3.7,1,3.7),.32,'#b19d79')
    nt=m.node_tree
    link,new=nt.links.new,nt.nodes.new
    uv=new('ShaderNodeSeparateXYZ')
    link(new('ShaderNodeTexCoord').outputs['Generated'],uv.inputs[0])
    xy=new('ShaderNodeCombineXYZ')
    for i,j in [(0,0),(2,1)]: link(uv.outputs[i],xy.inputs[j])
    tex=new('ShaderNodeTexImage')
    tex.image=im
    link(xy.outputs[0],tex.inputs[0])
    b=nt.nodes['Principled BSDF'].inputs['Base Color']
    mix=new('ShaderNodeMixRGB')
    mix.blend_type='MULTIPLY'
    mix.inputs[0].default_value=1
    link(b.links[0].from_socket,mix.inputs[1])
    link(tex.outputs[0],mix.inputs[2])
    link(mix.outputs[0],b)
    # Three planar slabs with chipped corners and uneven edges. Shared
    # vertices keep each slab together in the baked texture.
    bm=bmesh.new()
    attr=bm.verts.layers.float_color.new('alb')
    for j,col in enumerate(['#cabba0','#ccbea5','#cfbfa6']):
        start=-16.41+2.5*j
        rows=[]
        erosion=[rng.uniform(.035,.208) for _ in range(6)]
        for k in range(27):
            z=start+k*2.46/26
            end=min(k,26-k)
            chip=.19*max(0,1-end/3)
            def edge(x):
                return chip+rng.uniform(.01,.097)+.19*max(0,noise.noise(V((x,z*3,.6))))+.09*rng.random()**4
            row=[]
            for x in [-3.95+edge(-3),-3.27,-2.12,-.53,.27,.85-edge(2)]:
                dz=rng.uniform(-.016,.016) if not end else 0
                if j==2 and k>21: dz-=erosion[len(row)]*(k-21)/5
                v=bm.verts.new((x,.012,z+dz))
                v[attr]=(*lin(col),0)
                row.append(v)
            if rows:
                prev=rows[-1]
                for u in range(len(row)-1):
                    bm.faces.new([prev[u],row[u],row[u+1],prev[u+1]])
            rows.append(row)
    group(hard,[obj('walk',bm)],'walk',2.62,m)

CUT={3,4,9,10,12,13,14,15,16,17,18}
def street(hard,soft,far):
    path(hard)
    rng=random.Random(942)
    # Keep the original lawn bounds intact. Continue the verge underneath the house.
    lots=[flat(-95,95,-75,-41,-.017,'#79804b'),flat(-12,12,-41,-17.49,-.017,'#79804b'),
          flat(-95,95,23.49,90,-.017,'#778350'),flat(-95,95,28,42,.008,'#797875')]
    turf,near=[],[]
    for side in (-1,1):
        def patch(x1,x2,z1,z2,col):
            a,b=sorted((x1*side,x2*side))
            return flat(a,b,z1,z2,-.017,col)
        lots.append(patch(43,95,-41,23.49,'#778350'))
        near.append(patch(17.49,43,-9,23.49,'#9ca565'))
        turf.append(patch(12,43,-41,-17.49,'#9ca565'))
        turf.append(patch(17.49,43,-17.49,-9,'#9ca565'))
    group(soft,[quads('verge',lots)],'verge')
    # Receive shadows from the street trees and carry turf mottling through
    # the distant strips. Low UV density keeps the porch atlas dominant.
    verge=weather('verge grass',(1.35,1,1.35),.406,'#a19761')
    nt=verge.node_tree
    node,link=nt.nodes.new,nt.links.new
    noise_tex=node('ShaderNodeTexNoise')
    noise_tex.inputs['Scale'].default_value=5.6
    noise_tex.inputs['Detail'].default_value=2
    link(node('ShaderNodeTexCoord').outputs['Object'],noise_tex.inputs[0])
    detail=node('ShaderNodeMixRGB')
    detail.blend_type='MULTIPLY'
    detail.inputs[0].default_value=.62
    base=nt.nodes['Principled BSDF'].inputs['Base Color']
    link(base.links[0].from_socket,detail.inputs[1])
    link(noise_tex.outputs[0],detail.inputs[2])
    link(detail.outputs[0],base)
    group(hard,[quads('outer grass',turf)],'outer grass',.275,verge)
    group(hard,[quads('side yards',near)],'side yards',.2,verge)
    sidewalk=[]
    for x in np.arange(-88,90,4.):
        sidewalk.append(box((x,.068,23.94),(3.964,.14,3.72),rng.choice(['#bab7a7','#b8b1a4','#b2ad9f']),0))
    for z in np.arange(-22,21,4.):
        for side in (-1,1):
            sidewalk.append(box((side*19.15,.065,z),(3.54,.14,3.965),'#b5b0a4',0))
    for z in (28,42): sidewalk.append(box((0,.085,z),(180,.2,.44),'#c1c0b3',0))
    group(hard,sidewalk,'sidewalk',.24)
    # Clipped privet with a loose surface of cutout twigs
    def hedge(x,z,along,n):
        for i in range(n):
            c=V((x,1,z))
            c[along]+=2.5*i
            top=rng.uniform(2.18,2.51)
            size=[2.15,top,2.15]
            size[along]=2.63
            c.y=top/2
            o=box(c,size,lambda p,n:lin('#5b803e')*(.48+.54*p.y/top+.21*noise.noise(p*2)),.37)
            soft.append(o)
            for _ in range(51):
                q=c.copy()
                q[along]+=rng.uniform(-1.44,1.44)
                side=2-along
                q[side]+=rng.uniform(-1,1)
                q.y=top+rng.uniform(-.21,.06)
                normal=V((0,1,0))
                if rng.random()<.58:
                    q[side]=c[side]-math.copysign(1.04,c[side])
                    q.y=rng.uniform(.22,top-.14)
                    normal[side]=-math.copysign(1,c[side])
                sprays.add(q,normal,rng.uniform(.81,1.23),np.array([.38,.56,.46])*rng.uniform(.44,1.06)*(.42+.39*q.y),False)
    for x in (-15.88,15.88): hedge(x,-15,2,15)
    hedge(-13.35,20.13,0,5)
    hedge(3.35,20.13,0,5)
    for i,(x,z) in enumerate([(-15.25,-17.26),(4.4,-17.3),(7.2,-17.4),(9,-17.3),(11,-17.6)]):
        soft.append(crown((x,.79,z),(1.21,1.06,1.02),15+i,False,True))
    def tree(x,z,h,r,seed):
        root=V((x,0,z))
        fork=V((x+.14,h*.48,z+.24))
        far.append(tube([root,root+V((-.14,1,0)),fork,V((x,h,z))],[.66,.48,.36,.135],'#75604f',8))
        for j in range(4):
            a=1.57*j+seed*.81
            d=V((math.sin(a),0,math.cos(a)))
            p=root+V((0,h-r*rng.uniform(.18,.49),0))+d*r*.62
            far.append(tube([fork,fork+d*r*.33+V((0,1,0)),p],[.245,.16,.072],'#73604a',6))
            soft.append(crown(p,(r*.66,r*.6,r*.67),seed*13+j,True))
        soft.append(crown((x,h,z),(r,r*.79,r),seed*13+4,True))
    for i,(x,z) in enumerate([(-21,-24),(19,-29),(23,-17),(-28.6,-10.7),(23,-4),(-22,3),
                              (21,11),(-24,16),(-14,27),(-2,27),(12,27),(25,26),
                              (-37,-5),(36,-10),(-31,34),(33,32),(-12,47),(7,46),(27,45)]):
        # Trees 3, 4, 9, 10 and 12 up made way for the houses. They are still grown, then cut,
        # so that everything after them keeps exactly the shape it had.
        if i in CUT:
            sprays.bm.verts.ensure_lookup_table(); mark=len(sprays.bm.verts); keep=(len(soft),len(far))
            tree(x,z,rng.uniform(8.3,12.5),rng.uniform(4.46,6.31),i+33)
            sprays.bm.verts.ensure_lookup_table(); bmesh.ops.delete(sprays.bm,geom=list(sprays.bm.verts)[mark:],context='VERTS')
            for o in soft[keep[0]:]+far[keep[1]:]: bpy.data.objects.remove(o)
            del soft[keep[0]:]; del far[keep[1]:]
            continue
        tree(x,z,rng.uniform(8.3,12.5),rng.uniform(4.46,6.31),i+33)
    # Surround the street with two uneven belts of distant scrub. The far edge
    # stays below the tree crowns and hides the ends of the pavement.
    for layer,rad in enumerate((49,56)):
        N=123
        patches=[]
        for j in range(N):
            a=math.tau*j/N
            p=V((math.cos(a),0,math.sin(a)))*(rad*reach(a)+rng.uniform(-1.22,1.22))
            p.y=(4.65+layer*4.26)+1.45*math.sin(7*a)+rng.uniform(-1.33,1.33)
            patches.append(p)
        band=[]
        for j,p in enumerate(patches):
            q=patches[j-1]
            band.append(([p,q,(q.x,-.21,q.z),(p.x,-.21,p.z)],rng.choice(['#607449','#627547','#687c54','#6c8150'])))
            for k in range(8):
                w=q.lerp(p,k/8)
                w.y+=rng.uniform(-2.56,.36) if k%3 else rng.uniform(-4.8,-2.1)
                axis=V((-w.x,0,-w.z)).normalized()
                sprays.add(w+axis*1.28,axis,3.76*reach(math.atan2(w.z,w.x)),np.array([.35,.425,.34])*rng.uniform(.63,1)*max(.36,min(1.1,.31+w.y*.085)),True,False)
        group(far,[quads('scrub',band)],'woodline')
