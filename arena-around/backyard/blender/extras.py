"""What stands to the left and behind: neighbors over the fence, more trees, a tool shed, a vegetable bed,
sunflowers and firewood. Added after everything else and lit without casting onto the yard, so the approved view keeps its light."""
from kit import *
import foliage
from houses import House, quads, group
from place import X0, Z1

def beyond(hard,soft,far,back):
    """Everything on the other side of the fence. None of it throws a shadow into the yard."""
    marks=[len(hard),len(soft),len(far)]
    white='#efe4cf'
    h=House(-46,9); w,H,D=26,16.5,20                      # left: sage boards, gable end towards the yard
    h.walls(w,H,D,'#b3b795','#969a78',.6,sides=(1,),gable='x',rise=7.5); h.roof_x(w,H,D,7.5,'#7d695c',white)
    for d in (-4,-10,-16): h.side_window(1,d,10.6,2.5,4.2,w/2,white)
    for d in (-4,-16): h.side_window(1,d,3.4,2.5,4.4,w/2,white)
    h.side_window(1,-10,18.2,2.2,2.8,w/2,white)
    for d in (-.25,-19.75): h.side(1,d-.25,d+.25,0,H,w/2+.06,white)
    h.block(6,H+7.2,-13,2.4,5,2.6,'#a5684f')
    h.finish(hard,soft,'sage',.3)
    h=House(-15,53,-1); w,H,D=28,16.5,20                  # behind: dusty blue, back porch
    h.walls(w,H,D,'#a9b4b6','#8b979a',.58,gable='x',rise=7.6); h.roof_x(w,H,D,7.6,'#75655c',white)
    for x in (-10.5,-3.5,3.5,10.5): h.window(x,10.6,2.8,4.1,white)
    for x in (-9.6,9.6): h.window(x,3.6,3.6,4.4,white)
    h.door(0,1.8,'#8a4636')
    h.front(-w/2,w/2,.9,1.3,.07,white)
    for s in (-1,1): h.front(s*w/2-.25,s*w/2+.25,1.5,H,.075,white)
    h.porch(17,7,1.8,8.6,4,white,'#83705f'); h.block(9,H+7.6,-9,2.4,5,2.6,'#a5684f')
    h.finish(hard,soft,'blue',.28)
    h=House(19,51,-1); w,H,D=22,15,20                     # behind right: warm cream, gable to the yard
    h.walls(w,H,D,'#e2cfa6','#c4ad82',.6,gable='z',rise=8); h.roof_z(w,H,D,8,'#8a5e4b',white)
    for x in (-6.6,0,6.6): h.window(x,9.8,2.7,3.9,white,'#6d7a5c')
    h.window(0,16.6,2.6,3.2,white)
    for x in (-6.8,6.8): h.window(x,3.2,3,4.6,white)
    h.door(0,1.4,'#5d7466'); h.front(-w/2,w/2,H-.5,H-.05,.07,white)
    for s in (-1,1): h.front(s*w/2-.25,s*w/2+.25,1.5,H,.075,white)
    h.finish(hard,soft,'cream',.28)
    # Poles and wires run behind the back row
    P=[]; tops=(-62,-30,3,40); 
    for x in tops: P+=[tube([(x,0,40),(x,24,40)],[.4,.28],'#8a735c',7),box((x,22.4,40),(.32,.36,6),'#8a735c',0)]
    for a,b in zip(tops,tops[1:]):
        for dz in (-2.6,2.6): P.append(tube([(a+(b-a)*t,22.6-6*t*(1-t),40+dz) for t in np.linspace(0,1,7)],.05,'#5a4a40',3))
    group(soft,P,'poles')
    for i,spec in enumerate(((-34,33,5.6,9.6),(35,43,6.2,10),(46,28,6,9.5))): back(*spec,i+41)
    # A full crown for the tree that leans over the left fence. Its lowest leaves stay above the pickets.
    for i,(x,y,z,r) in enumerate([(-22.2,12.6,-3.4,3.2),(-20.6,11.6,-1,2.4),(-22,11.7,-6.1,2.6),(-24.6,11.8,-2,2.8),(-21.6,14.7,-3.2,2.5)]):
        soft.append(foliage.crown((x,y,z),(r,r*.8,r),i+301))
    for o in hard[marks[0]:]+soft[marks[1]:]+far[marks[2]:]:
        if o.name.startswith(('blue','cream')): continue       # too far back to reach the lawn
        for slot in o.material_slots: slot.material=unshadowed(slot.material)

def unshadowed(m):
    """The same paint, but the sun passes through it. Set on the material because baking joins the objects."""
    name=m.name+' unshadowed'
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=m.copy(); m.name=name; nt=m.node_tree; out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
    mix=nt.nodes.new('ShaderNodeMixShader'); ray=nt.nodes.new('ShaderNodeLightPath')
    nt.links.new(ray.outputs['Is Shadow Ray'],mix.inputs[0]); nt.links.new(out.inputs[0].links[0].from_socket,mix.inputs[1])
    nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[2]); nt.links.new(mix.outputs[0],out.inputs[0])
    return m

def inside(hard,soft):
    """Along the fences, clear of the camera: x beyond 13.6 on the left, z beyond 19.7 behind you."""
    P=[]; old='#a08a6e'
    # Lean-to tool shed in the back left corner. Its front faces the table.
    x0,x1,z0,z1=-16.4,-9.4,20.3,22.8
    n=13
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n; P.append(box((x,3.55,z0),((x1-x0)/n-.035,6.9,.12),random.Random(i).choice(['#8fa08e','#97a794','#899a88']),.02))
    P.append(box((x1,3.4,(z0+z1)/2),(.12,6.8,z1-z0),'#8a9b89',0))
    for x in (x0,x1): P.append(box((x,3.5,z0-.08),(.34,7,.16),'#e9dfc9',.02))
    P.append(box(((x0+x1)/2,6.9,z0-.08),(x1-x0+.42,.36,.22),'#e9dfc9',.02))
    P.append(box(((x0+x1)/2,7.03,(z0+z1)/2-.05),(x1-x0+1,.2,z1-z0+.8),'#85705f',.03,(.16,0,0)))
    dx=-13.6
    P.append(box((dx,3.2,z0-.1),(2.9,6,.12),'#b9a789',.02))
    for y in (1.2,5.2): P.append(box((dx,y,z0-.19),(2.7,.34,.08),'#d9ccb0',.01))
    P.append(box((dx,3.2,z0-.19),(.3,3.9,.06),'#d9ccb0',.01,(0,0,-.5)))
    P.append(box((dx+1.15,3.3,z0-.24),(.1,.5,.14),'#4b4038',.02))
    o=join(P,'shed'); o['dens']=.75; hard.append(o)
    P=[]; wx,wy=-10.75,4.6                                # window, flower box, and a rake and shovel against the wall
    P+=[box((wx,wy,z0-.1),(1.7,1.7,.1),'#e9dfc9',.02),box((wx,wy,z0-.16),(1.36,1.36,.04),'#56605f',0),box((wx,wy,z0-.2),(.09,1.36,.06),'#e9dfc9',0),box((wx,wy,z0-.2),(1.36,.09,.04),'#e9dfc9',0)]
    P.append(tube([(-8.9,.1,20.6),(-9.15,5.4,21.4)],.05,'#b99a6c',6)); P.append(box((-9.18,5.6,21.45),(.12,.12,1.3),'#7d5a45',.02))
    P.append(tube([(-8.5,.8,20.9),(-8.95,5,21.7)],.05,'#b99a6c',6)); P.append(box((-8.42,.45,20.8),(.12,.95,.7),'#6f7478',.04))
    wood=len(P)
    # Firewood stacked along the back fence
    r=random.Random(8)
    for row in range(5):
        for k in range(11-row%2):
            x=4.2+k*.62+.31*(row%2)+r.uniform(-.03,.03); y=.42+row*.54; q=r.uniform(.24,.31)
            P.append(tube([(x,y,20.7+r.uniform(-.12,.12)),(x,y,22.4)],q,lambda p,nn,c=lin(r.choice(['#8b6a4c','#7d5f47','#94765a'])),e=lin(r.choice(['#dcb988','#d2ab78','#e2c597'])):e if abs(nn[2])>.6 else c,6,'log',False))
    for x in (3.75,11.1): P.append(box((x,1.6,21.5),(.24,3.2,1.6),old,.03))
    P.append(box((7.4,3.35,21.5),(8,.14,2.3),'#8d7a66',.02,(.09,0,0)))
    o=join(P[wood:],'firewood'); del P[wood:]; o['dens']=.62; hard.append(o)
    # A pair of clay pots and a watering can beside the shed
    for x,z,s,c in ((-6.6,21.2,1,'#bd7650'),(-4.9,21.6,.8,'#b56c49'),(2,21.4,1.05,'#bd7650')):
        P.append(tube([(x,0,z),(x,1.1*s,z),(x,1.1*s,z),(x,1.35*s,z)],[.55*s,.8*s,.92*s,.92*s],c,12))
        soft.append(foliage.crown((x,1.95*s,z),(.95*s,.8*s,.95*s),int(x*10)+700,bush=True))
    soft.append(join(P,'back things'))
    # Raised vegetable bed and a row of sunflowers down the left fence
    P=[]; bx,bz,bw,bl=-15.05,12.4,2.3,6.6
    for z in (bz-bl/2,bz+bl/2): P.append(box((bx,.55,z),(bw+.2,1.1,.18),old,.03))
    for x in (bx-bw/2,bx+bw/2): P.append(box((x,.55,bz),(.18,1.1,bl),old,.03))
    P.append(box((bx,.9,bz),(bw-.1,.16,bl-.1),'#5e4433',0))
    o=join(P,'bed'); o['dens']=.8; hard.append(o); P=[]
    for i in range(3):
        z=bz-2.2+i*2.2
        for a in range(3):                                # bean poles tied at the top
            t=a*2.094+.4; P.append(tube([(bx+math.cos(t)*.75,.9,z+math.sin(t)*.75),(bx,5,z)],.045,'#b79a6b',5))
        for y,q in ((1.7,.85),(2.8,.66),(3.8,.42)): soft.append(foliage.crown((bx,y,z),(q,q*.85,q),i*7+int(y*10)+900,bush=True))
        for k in range(5):
            t=k*2.4+i; y=1.5+k*.45; q=.86-.13*k; P.append(ball((bx+math.cos(t)*q,y,z+math.sin(t)*q),(.15,.15,.15),'#c4553a' if i!=1 else '#e0a63c',1))
    q=random.Random(5)
    for i in range(9):
        z=-1.2+i*.78+q.uniform(-.15,.15)
        if 5.2<z<7.9: continue
        x=-16+q.uniform(-.25,.3); H=q.uniform(5.2,7.1); top=V((x+.35,H,z))
        P.append(tube([(x,0,z),(x+.05,H*.6,z+q.uniform(-.1,.1)),(x+.12,H,z)],[.075,.06,.05],'#6f8a45',5))
        face=V((.9,.12,.25)).normalized(); a=face.orthogonal().normalized(); b=face.cross(a)
        P.append(ball(top,(.16,.36,.36),'#5b3b24',1))
        bm=bmesh.new(); col=bm.verts.layers.float_color.new('alb')
        for k in range(14):
            t=k*math.tau/14; u=a*math.cos(t)+b*math.sin(t); v=face.cross(u)
            vs=[bm.verts.new(top+u*.25-v*.13),bm.verts.new(top+u*.62-v*.15+face*.05),bm.verts.new(top+u*.86),bm.verts.new(top+u*.62+v*.15+face*.05),bm.verts.new(top+u*.25+v*.13)]
            for w in vs: w[col]=(*lin('#efb93a' if k%2 else '#e6a62c'),0)
            f=bm.faces.new(vs); f.normal_update()
            if f.normal.dot(face)<0: f.normal_flip()
        s=obj('petals',bm); s.data.materials.append(material()); P.append(s)
        for k in range(5):
            t=k*2.4+i; y=H*(.2+.14*k); d=V((math.cos(t),0,math.sin(t))); s=V((-d.z,0,d.x)); p=V((x,y,z)); L=.95-.09*k
            bm=bmesh.new(); vs=[bm.verts.new(p),bm.verts.new(p+d*L*.45+s*.3+V((0,.16,0))),bm.verts.new(p+d*L+V((0,-.1,0))),bm.verts.new(p+d*L*.45-s*.3+V((0,.16,0)))]
            bm.faces.new(vs); bm.faces.new([bm.verts.new(v.co) for v in vs[::-1]]); P.append(obj('leaf',bm,'#7f9a4c'))
    soft.append(join(P,'garden'))
