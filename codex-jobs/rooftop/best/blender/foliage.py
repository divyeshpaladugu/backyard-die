"""Hard cutout houseplants. The atlas is shared by all the pots."""
import math, random, os
import bpy, bmesh
import numpy as np
from PIL import Image
from mathutils import Matrix
from kit import obj,lin,box,tube,join,V

def atlas(path):
    y,x=np.mgrid[:256,:256]
    t=(249-y)/242
    sheet=np.zeros((1024,1024,4),'u1')
    r=random.Random(23)
    for j in range(16):
        side=r.uniform(-1,1)
        mid=127+side*np.sin(t*4)*12
        radius=101*np.maximum(0,np.sin(np.pi*t))**(.58+.12*(j%4))*(.84+.23*t)
        a=(x-mid)/(radius+1)
        veins=np.sin((t-np.abs(a)*.055)*math.tau*18)
        shape=(t>0)&(t<1)&(abs(a)<1+.022*veins)
        color=np.array(r.choice([[72,103,38],[77,94,36],[119,132,57],[74,103,48],[50,89,45]]))
        tone=(.56+.55*t+.14*(a<0)+.06*veins+.59*(abs(x-mid)<3.5))
        if j<4:
            color=np.array([[93,121,52],[75,108,48],[61,91,39],[105,123,63]][j])
            tone=.55+.38*t+.16*(a<0)+.048*veins+.62*(abs(x-mid)<4.1)
        region=sheet[j//4*256:j//4*256+256,j%4*256:j%4*256+256]
        region[:,:,:3]=np.uint8(np.clip(tone[:,:,None]*color,0,255))
        region[:,:,3]=255*shape
    Image.fromarray(sheet).save(path)

def leaf_material():
    from turf import CACHE
    path=os.path.join(CACHE,'leaf.png')
    atlas(path)
    m=bpy.data.materials.new('leaves')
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

def plants(hard,soft):
    bm=bmesh.new()
    uv=bm.loops.layers.uv.new('uv')
    light=bm.verts.layers.float_color.new('light')
    r=random.Random(436)
    pots,stems=[],[]
    def blade(a,b,perp,arch,cell,f,segments):
        # Continuous UVs over a bent strip. Color varies from the shaded
        # petiole to the highlight on the crest and falls off at the tip.
        def point(u,v):
            p=a.lerp(b,v)+perp*(u-.5)
            p.y+=4*v*(1-v)*arch
            return p
        for k in range(segments):
            coords=[(0,k/segments),(1,k/segments),(1,(k+1)/segments),(0,(k+1)/segments)]
            vs=[]
            for u,v in coords:
                vert=bm.verts.new(point(u,v))
                bright=.58+.41*v+.38*arch*math.sin(math.pi*v)
                vert[light]=(*(np.array([1.,.87,.75])*f*bright),1)
                vs.append(vert)
            for loop,(u,v) in zip(bm.faces.new(vs).loops,coords):
                loop[uv].uv=((cell%4+.01+.98*u)/4,1-(cell//4+.99-.98*v)/4)
    def broad(x,y,z,size,shade,angle=0,arching=False):
        turn=Matrix.Rotation(angle,3,'Y')
        # Several large paddle leaves above a lower fan of arching leaves.
        for j,(dx,dy,dz,stem,arch,w) in enumerate([
                (.29,3.21,.12,1.61,.119,.806),(-1.31,2.43,.15,1.48,.19,.65),
                (1.28,2.22,-.31,1.29,.26,.657),(-1.33,1.99,-.26,1.22,.216,.65),
                (1.16,1.31,.29,1.06,.329,.72),(-1.13,1.21,.5,.93,.287,.674),
                (-.71,.78,.65,.59,.31,.49),(.85,.665,.64,.56,.372,.562),
                (.36,1.48,-.92,.98,.276,.546),(-.73,1.69,-.74,1.17,.31,.66)]):
            if arching:
                # More exposed blade on the front plant, with lower tips
                # and a staggered fan of petioles below the crown.
                if j==0:
                    dx,dy,stem,arch=.57,3.12,1.53,.165
                else:
                    dx*=1.18 if j<4 else 1.25
                    dy-=.19 if j%2 else .23
                    stem*=.77
                    arch=arch*1.3+.102
                    w*=.84
            foot=V((x,y-.032,z))
            a=foot+turn@V((.18*dx,stem,.21*dz))*size
            b=foot+turn@V((dx,dy,dz))*size
            mid=foot.lerp(a,.62)+turn@V((-.049*dx,.028,-.043*dz))*size
            stems.append(tube([foot,mid,a,a.lerp(b,.09)+V((0,.319*arch*size,0))],
                              [size*k for k in (.022,.019,.014,.011)],'#566038',6))
            perp=(b-a).cross(turn@V((.13,.53,1))).normalized()*w*size
            blade(a,b,perp,arch*size,j%4,shade*r.uniform(.78,1.11),6)
    def grow(x,y,z,height,spread,count,width,factor):
        for j in range(count):
            theta=j*2.4+1.23
            reach=(j+.8)/count
            direction=V((math.cos(theta),0,math.sin(theta)))
            root=V((x,y,z))
            end=root+direction*spread*reach**.67+V((0,height*(1-.89*reach**1.18)*r.uniform(.85,1.16),0))
            start=root+direction*reach*.088
            perp=(end-start).cross(V((math.sin(theta)*.47,.8,1))).normalized()*width*r.uniform(.76,1.18)
            blade(start,end,perp,reach*.31*height,r.randrange(4,16),factor*r.uniform(.68,1.07),3)
    def bush(x,y,z,size,shade):
        # Clusters of opposite leaf pairs at multiple heights.
        grow(x,y,z,.58*size,.52*size,16,.33*size,shade)
        for i in range(9):
            a=2.4*i
            radial=V((math.cos(a),0,math.sin(a)))
            origin=V((x,y,z))+radial*.09*size
            tip=V((x,y,z))+radial*(.12+.036*i)*size+V((0,.64-.044*i,0))*size
            stems.append(tube([origin,tip],size*.013,'#635f35',4))
            for k in range(6):
                angle=a+math.pi*k+.53*(k//2)
                tangent=V((math.cos(angle),0,math.sin(angle)))
                start=origin.lerp(tip,.41+k*.114)
                end=start+(tangent*r.uniform(.18,.34)+V((0,r.uniform(.045,.174),0)))*size
                perp=V((tangent.z,.42,-tangent.x)).normalized()*.25*size
                blade(start,end,perp,.066*size,r.randrange(4,16),shade*r.uniform(.63,1.22),2)
    def pot(x,z,h,col):
        def lathe(heights,radii,c):
            pots.append(tube([(x,h*y,z) for y in heights],[a*h for a in radii],c,16))
        lathe([0,.06,.85,.96],[.38,.41,.52,.49],col)
        lathe([.83,.87,.98,1],[.52,.55,.55,.534],col)
        lathe([.998,1.007],[.47,.47],'#332724')
    pot(-9.7,-15.45,1.03,'#ab9076')
    broad(-9.7,1.03,-15.45,1,.54,arching=True)
    pot(-8.38,-15.58,.71,'#a85d3b')
    bush(-8.38,.71,-15.58,.93,.69)
    pot(-.41,-15.07,.84,'#c5774d')
    grow(-.41,.84,-15.07,1.41,.83,26,.14,.9)
    pot(-1.41,-15.01,.58,'#b77049')
    bush(-1.41,.58,-15.01,.71,.93)
    for y,w,h,length,c in [(.26,.94,.5,3.48,'#934c34'),(.51,1.03,.12,3.61,'#b76741'),(.56,.89,.05,3.43,'#412f28')]:
        pots.append(box((-10.76,y,-10.7),(w,h,length),c,.02))
    for i in range(7):
        grow(-10.76,.56,-12.17+i*.49,r.uniform(.35,.61),.51,13,.25,.7)
    for x,z,h,c,k in [(8.6,-15.42,1.02,'#b9714a','broad'),
                      (9.97,-15.51,.69,'#ab8769','bush'),(12.76,-9.31,.86,'#a85d46','bush'),
                      (12.49,3.01,1.1,'#9a7059','broad'),(12.74,4.54,.74,'#ab603b','bush'),
                      (7.77,19.29,1.,'#ab7858','broad'),(6.93,18.62,.57,'#b16845','bush'),
                      (-.57,19.5,.83,'#a76246','bush'),(-9.57,19.16,.94,'#937864','broad'),
                      (-10.18,4.31,.79,'#a45a3d','bush')]:
        pot(x,z,h,c)
        if k=='broad':
            broad(x,h,z,h*.78,.57,-1.31 if x>12 else 0)
        else:
            bush(x,h,z,h*1.25,.63)
    o=join(pots,'planters')
    o['dens']=.88
    hard.append(o)
    soft.append(join(stems,'stems'))
    o=obj('leaf',bm)
    o.data.materials.append(leaf_material())
    return o
