"""Worn roll-arm sofa and a pair of old roadsters."""
from kit import *
from house import group

def plaid():
    m=material().copy()
    m.name='faded tartan'
    nt=m.node_tree
    node,link=nt.nodes.new,nt.links.new
    uv=node('ShaderNodeAttribute')
    uv.attribute_name='fabric'
    sep=node('ShaderNodeSeparateXYZ')
    link(uv.outputs[0],sep.inputs[0])
    # Perpendicular broad bands, narrow burgundy overcheck and light pinstripes
    color=next(n for n in nt.nodes if n.type=='VERTEX_COLOR').outputs[0]
    for i in (0,1):
        frac=node('ShaderNodeMath')
        frac.operation='FRACT'
        link(sep.outputs[i],frac.inputs[0])
        stripe=node('ShaderNodeValToRGB')
        link(frac.outputs[0],stripe.inputs[0])
        r=stripe.color_ramp
        colors=[(0,'#adaaa3'),(.047,'#aca8a2'),(.05,'#615e59'),(.105,'#777575'),
                (.11,'#e7ded6'),(.153,'#e7ded6'),(.16,'#85888b'),(.25,'#878889'),
                (.261,'#a7a6a0'),(.31,'#a7a69d'),(.32,'#e9d9c4'),(.47,'#f8eede'),
                (.48,'#ac7f74'),(.525,'#bd8d7b'),(.536,'#e5d7c7'),(.58,'#f0e5d7'),
                (.59,'#fffdf9'),(.664,'#fffdf9'),(.67,'#b9a797'),(.756,'#c6b19c'),
                (.76,'#f0eade'),(.86,'#faf3ea'),(.87,'#a9aba4'),(.927,'#adafa7'),
                (.93,'#f8f0e4'),(.974,'#faf2ec'),(.98,'#aba8a1')]
        for j,(p,c) in enumerate(colors):
            el=r.elements[j] if j<2 else r.elements.new(p)
            el.position=p
            el.color=(*lin(c),1)
        mix=node('ShaderNodeMixRGB')
        mix.blend_type='MULTIPLY'
        mix.inputs[0].default_value=.646
        link(color,mix.inputs[1])
        link(stripe.outputs[0],mix.inputs[2])
        color=mix.outputs[0]
    link(color,nt.nodes['Principled BSDF'].inputs['Base Color'])
    return m

def couch(hard,soft):
    rng=random.Random(211)
    parts=[]
    piping=[]
    def pad(c,size,b,rot=0,shade='#bfab93',side=False):
        o=box(c,size,shade,b,(rot,0,0),cuts=3,seg=3)
        uv=o.data.attributes.new('fabric','FLOAT_VECTOR','POINT')
        off=rng.uniform(.13,.48)
        for v in o.data.vertices:
            p=v.co
            p.y+=.011*noise.noise(p*2.56)+.009*math.sin(p.x*3+p.z+.52)
            # Cloth wraps around the cushion front and top, following the roll on the arms.
            uv.data[v.index].vector=((p.x+.77*p.z if side else p.x+.14*p.z)/.767+off,
                                     (p.y-.94*p.z+.018*math.cos(8*p.x))/.767,0)
        # Use the normal of the rounded box so fabric rolls smoothly into
        # the seams while the broad seat and back panels stay flat.
        frame=Matrix.Rotation(rot,3,'X')
        normals=[]
        half=V(size)*.5-V((b,b,b))
        for v in o.data.vertices:
            d=frame.transposed()@(v.co-V(c))
            inner=V(tuple(max(-r,min(r,t)) for t,r in zip(d,half)))
            normals.append((frame@(d-inner)).normalized())
        o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        o.data.normals_split_custom_set_from_vertices(normals)
        parts.append(o)
    def arm(x):
        # A continuous upholstered section. Rounded top, gently inset bottom,
        # and several inset rings rolling the fabric over the front and back.
        profile=[(-.289,.614),(.289,.614),(.311,.69),(.314,1.029),(.389,1.13)]
        for j in range(11):
            a=math.pi*j/10
            profile.append((.397*math.cos(a),1.226+.316*math.sin(a)))
        profile.extend([(-.389,1.13),(-.314,1.029),(-.311,.69)])
        bm=bmesh.new()
        rows=[]
        for z,s in [(-1.21,.75),(-1.18,.9),(-1.076,1),(-.47,1.01),(.23,1.015),
                    (.84,1.003),(1.22,1),(1.294,.951),(1.338,.862),(1.352,.73)]:
            ring=[bm.verts.new((x+s*u,1.07+s*(v-1.07)+.013*math.sin(z*3),z)) for u,v in profile]
            if rows:
                a=rows[-1]
                for i in range(len(ring)):
                    bm.faces.new([a[i-1],a[i],ring[i],ring[i-1]])
            rows.append(ring)
        bm.faces.new(rows[0][::-1])
        bm.faces.new(rows[-1])
        o=obj('roll',bm,'#d7ba96',True)
        uv=o.data.attributes.new('fabric','FLOAT_VECTOR','POINT')
        for v in o.data.vertices:
            p=v.co
            u=(p.x-x)*(1+.28*max(0,1.45-p.y))
            uv.data[v.index].vector=(u/.75+.24,(p.y-.93*p.z)/.75+.53,0)
        parts.append(o)
    pad((0,.399,0),(6.522,.673,2.606),.082,shade='#cfb392')
    pad((0,1.02,-1.06),(6.32,1.31,.49),.137,-.11)
    for side in (-1,1):
        x=side*2.946
        arm(x)
        for z in (-.95,1.083):
            piping.append(box((x,.085,z),(.271,.17,.244),'#544338',0))
    for i,x in enumerate([-1.73,0,1.73]):
        pad((x,.883,.312),(1.734,.38,2.056),.104,.016,shade='#d9bd99')
        pad((x,1.487,-.544),(1.728,1.184,.619),.142,-.228+.012*i,shade='#d1b597')
        for y in (.786,1.017):
            piping.append(tube([(x+t,y-.01*math.cos(t*3.91),1.336-.415*abs(t)**12) for t in np.linspace(-.84,.84,11)],.012,'#927c64',5))
    for o in [group(hard,parts,'sofa',2.81,plaid()),group(soft,piping,'welts')]:
        o.data.transform(Matrix.Translation((-10.61,.002,-11.79))@Matrix.Rotation(.798,4,'Y'))
        # Split long front panels so the diagonal placement can be checked
        # conservatively against both boundaries of the play area.
        bm=bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),
                              plane_co=(-9.03,0,0),plane_no=(1,0,0),dist=.00001)
        bm.to_mesh(o.data)
        bm.free()

def bike(soft,x,z,turn,color):
    parts=[]
    dark='#433a32'
    steel='#d9d5c8'
    def rod(a,b,r=.031,c=steel,n=6):
        parts.append(tube([a,b],r,c,n))
    def wheel(cx,cy,r,z,radius,col,segments=28,sides=5):
        # Closed torus with shared vertices at the seam
        bm=bmesh.new()
        rows=[]
        for i in range(segments):
            a=i*math.tau/segments
            d=V((math.cos(a),math.sin(a),0))
            row=[]
            for j in range(sides):
                t=j*math.tau/sides
                row.append(bm.verts.new(V((cx,cy,z+radius*math.sin(t)))+d*(r+radius*math.cos(t))))
            rows.append(row)
        for i,row in enumerate(rows):
            for j in range(sides):
                bm.faces.new([rows[i-1][j-1],row[j-1],row[j],rows[i-1][j]])
        parts.append(obj('rim',bm,col,True))
    for cx in (-1.28,1.28):
        wheel(cx,.913,.867,0,.051,'#35322f')
        wheel(cx,.913,.801,0,.027,steel,26,4)
        rod((cx,.913,-.109),(cx,.913,.109),.068,dark,7)
        for i in range(13):
            a=math.pi*i/13
            dx,dy=.81*math.cos(a),.81*math.sin(a)
            rod((cx-dx,.913-dy,0),(cx+dx,.913+dy,0),.011,steel,3)
    seat=(.63,2.19,0)
    crank=(.217,.826,0)
    head=(-.858,2.164,0)
    hub=(1.28,.913,0)
    for a,b in [(seat,crank),(head,seat),((-.98,1.84,0),crank),(head,(-1,1.77,0))]:
        rod(a,b,.047,color)
    for d in (-.088,.088):
        rear=(1.28,.913,d)
        rod(rear,seat,.031,color)
        rod(rear,crank,.032,color)
        parts.append(tube([(-.96,1.853,0),(-1.112,1.51,d),(-1.28,.913,d)],.033,color,5))
    rod(seat,(.731,2.482,0),.035)
    parts.append(ball((.661,2.495,0),(.386,.11,.169),'#533c2d',2,rot=(0,0,-.037)))
    parts.append(tube([head,(-.81,2.525,0),(-1.035,2.598,0)],.038,steel,6))
    for d in (-1,1):
        parts.append(tube([(-1.035,2.598,0),(-1.046,2.614,.347*d),(-.935,2.72,.627*d),(-.775,2.722,.722*d)],.03,steel,6))
        rod((-.775,2.722,.722*d),(-.503,2.696,.76*d),.047,dark)
        rod((.22,.826,d*.133),(.22+d*.244,.826+d*.19,d*.133),.023)
        parts.append(box((.22+d*.244,.826+d*.19,d*.212),(.167,.052,.175),dark,0))
        rod((.217,.826+d*.19,.104),(1.28,.913+d*.071,.104),.013,dark,4)
    wheel(.217,.826,.19,.106,.023,dark,16,4)
    parts.append(tube([(-.66,2.7,.67),(-1.09,2.46,.45),(-1.29,2.17,.133),(-1.18,1.958,.053),(-1,1.82,0)],.014,dark,4))
    o=group(soft,parts,'roadster')
    # Wheels on the lawn, bars and saddle canted into the rail.
    o.data.transform(Matrix.Translation((x,.002,z))@Matrix.Rotation(turn,4,'Y')@Matrix.Rotation(-.218,4,'X'))
