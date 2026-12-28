"""Porch and clapboards in game coordinates. Densities set relative UV area."""
from kit import *

def quads(name, faces):
    bm=bmesh.new()
    color=bm.verts.layers.float_color.new('alb')
    for points, tone in faces:
        vs=[]
        for p in points:
            v=bm.verts.new(p)
            v[color]=(*lin(tone),0)
            vs.append(v)
        bm.faces.new(vs)
    o=obj(name,bm)
    o.data.materials.append(material())
    return o

def weather(name,scale,wear,fade):
    m=material().copy()
    m.name=name
    nt=m.node_tree
    new,link=nt.nodes.new, nt.links.new
    v=new('ShaderNodeVectorMath')
    v.operation='MULTIPLY'
    v.inputs[1].default_value=scale
    link(new('ShaderNodeTexCoord').outputs['Object'],v.inputs[0])
    grain=new('ShaderNodeTexNoise')
    grain.inputs['Scale'].default_value=1
    grain.inputs['Detail'].default_value=4.5
    grain.inputs['Roughness'].default_value=.68
    grain.inputs['Distortion'].default_value=.36
    link(v.outputs[0],grain.inputs[0])
    col=new('ShaderNodeValToRGB')
    ramp=col.color_ramp
    ramp.elements[0].position=wear
    ramp.elements[0].color=(*lin(fade),1)
    ramp.elements[1].position=.68
    middle=ramp.elements.new(wear+.035)
    middle.color=(.78,.75,.72,1)
    link(grain.outputs[0],col.inputs[0])
    x=new('ShaderNodeMixRGB')
    x.blend_type='MULTIPLY'
    x.inputs[0].default_value=1
    link(next(n for n in nt.nodes if n.type=='VERTEX_COLOR').outputs[0],x.inputs[1])
    link(col.outputs[0],x.inputs[2])
    link(x.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    if name in ('flaked paint','washed timber'):
        # A small warm bounce in the porch recess.
        b=nt.nodes['Principled BSDF']
        link(x.outputs[0],b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value=.103
    return m

def group(target,parts,name,density=1,mat=None):
    o=join(parts,name) if len(parts)>1 else parts[0]
    o.name=name
    if mat:
        o.data.materials.clear()
        o.data.materials.append(mat)
    o['dens']=density
    target.append(o)
    return o

def house(hard,soft):
    rng=random.Random(201)
    ivory='#e8e4d9'
    trim='#d9d5ca'
    grey='#b8b4aa'
    wall=-23.7
    center=-1.55
    pillars=[-14.95,-9.72,-4.53,1.22,6.62,12.02]
    left,right=-15.55,12.62
    width=right-left
    mid=(left+right)/2
    paintwood=weather('flaked paint',(1.6,13,7),.321,'#99846f')
    upright=weather('washed timber',(12,1.3,12),.304,'#958977')
    deck=weather('sawn boards',(18,5,1.3),.35,'#988065')
    def block(x,y,z,w,h,d,col=trim,b=0,rot=(0,0,0)):
        return box((x,y,z),(w,h,d),col,b,rot)
    # Return walls, roof and eaves above the second storey
    shell=[block(mid,8,wall-8.14,width,16,16,'#b3afa3'),
           block(mid,16.12,wall-8,width+1,.32,17,trim),
           block(mid,16.48,wall-8,width+1.3,.44,17.25,'#74675e')]
    for side in [left,right]:
        shell.append(block(side,8,wall,.22,16,.26,ivory))
    ridge=wall-8
    roof=[(mid+u,16.66,ridge+v) for u,v in [(-14.8,8.69),(14.8,8.69),(14.8,-8.69),(-14.8,-8.69)]]
    crest=[(mid+u,20.59,ridge) for u in [-7.4,7.4]]
    shell.append(quads('hip',[([roof[0],roof[1],crest[1],crest[0]],'#75685d'),
                  ([roof[1],roof[2],crest[1]],'#665a52'),([roof[3],roof[0],crest[0]],'#786d61'),
                  ([roof[2],roof[3],crest[0],crest[1]],'#655a54')]))
    shell.append(block(7.31,18.53,ridge+1,1.59,4.31,1.4,'#965f49'))
    shell.append(block(7.31,20.65,ridge+1,1.85,.246,1.68,'#b7a798'))
    group(hard,shell,'returns',.19)
    # Clapboards with a real projecting lip and shadow line at every course
    # Keep the narrow ambient shadows separate from the baked board faces.
    # They stay legible even when a mip level spans several inches.
    lines=[]
    chips=[]
    wear_rng=random.Random(54)
    lap_paint=weather('porch enamel',(2.2,5.5,5),.29,'#b39780')
    b=lap_paint.node_tree.nodes['Principled BSDF']
    lap_paint.node_tree.links.new(b.inputs['Base Color'].links[0].from_socket,b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value=.13
    for tier,(start,count) in enumerate([(1.62,22),(8.66,23)]):
        faces=[]
        for i in range(count):
            y=start+i*.32
            z=wall+rng.uniform(-.01,.01)
            a,b=(left,y,z+.075),(right,y,z+.075)
            if not tier:
                y1=y+.32
                y0=y1-wear_rng.uniform(.031,.039)
                lines.append(([(left,y0,z+.021),(right,y0,z+.021),(right,y1,z+.012),(left,y1,z+.012)],'#aaa296'))
                # Irregular exposed slivers on the projecting lower edges.
                for j in range(7):
                    x=wear_rng.uniform(left+.3,right-1.3)
                    l=wear_rng.uniform(.18,1.07)
                    t=wear_rng.uniform(.021,.057)
                    for k in range(5):
                        lo=x+k*l/5
                        hi=lo+l/5
                        h=t*wear_rng.uniform(.38,1.26)
                        if wear_rng.random()<.2: continue
                        chips.append(([(lo,y+.002,z+.085),(hi,y+.002,z+.085),
                                       (hi,y+h*.65,z+.083-h*.145),(lo,y+h,z+.083-h*.225)],
                                      wear_rng.choice(['#ad9681','#bcb1a2','#a79078'])))
            faces.extend([([a,b,(right,y+.321,z),(left,y+.321,z)],rng.choice(['#ede9de','#e6e2d9','#e0ded6','#eae6dd'])),
                          ([(left,y,wall-.03),(right,y,wall-.03),b,a],grey)])
        group(hard,[quads('lap',faces)],'siding'+str(tier),1.31 if not tier else .48,paintwood if tier else lap_paint)
    group(soft,[quads('lap shadows',lines),quads('flaking',chips)],'laps')
    # Sloped porch roof, shadows under the fascia, dentils
    trimwork=[]
    for y,h,z,d,col in [(8.28,.64,-19.02,.74,trim),(8.02,.09,-19.07,.88,ivory),
                (8.45,.07,-19.1,.95,grey),(8.68,.22,-19,1.32,ivory),
                (8.84,.13,-19,1.51,trim),(8.96,.14,-19,1.62,ivory),
                (8.38,.43,-21.62,4.47,'#beb5a5')]:
        trimwork.append(block(mid,y,z,width+1,h,d,col))
    trimwork.append(block(mid,9.37,-21.11,width+1.32,.16,5.92,'#73665a',0,(.126,0,0)))
    for j in range(6):
        trimwork.append(block(mid,9.07+.12*j,-18.65-.96*j,width+1.36,.055,.18,'#5e544d'))
    group(hard,trimwork,'entablature',.89,paintwood)
    group(soft,[block(x,8.54,-18.556,.106,.187,.18,ivory) for x in np.arange(left-.43,right+.45,.218)],'dentils')
    # Floor and front skirt
    boards=[]
    for a,b in zip(np.linspace(left,right,65)[:-1],np.linspace(left,right,65)[1:]):
        boards.append(block((a+b)/2,1.665,-21.14,b-a-.011,.12,5.3,rng.choice(['#bc9d7d','#c3ab91','#b39981','#baa188'])))
    group(hard,boards,'floorboards',.85,deck)
    group(hard,[block(mid,1.43,-18.9,width,.36,.68,trim),
                block(mid,1.55,-18.64,width+.04,.08,.32,ivory)],'apron',1.06,paintwood)
    # Porch columns. Turned neck and foot set between square abaci.
    colparts=[]
    bases=[]
    profile=[(1.84,.439),(1.92,.433),(1.99,.377),(2.03,.35),(3.5,.349),
             (7.44,.31),(7.465,.341),(7.51,.341),(7.522,.314),(7.59,.314),
             (7.68,.387),(7.74,.413),(7.79,.413)]
    for x in pillars:
        colparts.append(tube([(x,y,-19) for y,r in profile],[r for y,r in profile],ivory,16))
        for y,w,h in [(1.795,1.01,.14),(7.83,.94,.11),(7.93,1.04,.105)]:
            bases.append(block(x,y,-19,w,h,w,ivory,.014))
    group(hard,colparts,'columns',1.34,upright)
    group(hard,bases,'capitals',.84,paintwood)
    rails=[]
    spindles=[]
    for j,(a,b) in enumerate(zip(pillars,pillars[1:])):
        if j==2: continue
        for y,w,h in [(1.94,.15,.13),(3.365,.155,.135),(3.46,.23,.07)]:
            rails.append(block((a+b)/2,y,-19,b-a-.46,h,w,ivory))
        for x in np.linspace(a+.49,b-.49,14):
            spindles.append(block(x,2.65,-19,.092,1.32,.104,ivory))
    for x in (pillars[0],pillars[-1]):
        for y in (1.94,3.41): rails.append(block(x,y,-21.35,.18,.16,4.7))
        for z in np.arange(-23.43,-19.38,.32): spindles.append(block(x,2.65,z,.1,1.4,.1))
    group(hard,rails,'handrails',1.08,paintwood)
    group(hard,spindles,'balusters',.8,upright)
    # Lattice diamonds cut to fit the spaces between piers
    lattice=[]
    for j,(a,b) in enumerate(zip(pillars,pillars[1:])):
        if j==2: continue
        lattice.append(block((a+b)/2,.65,-19.28,b-a,1.3,.13,'#726857'))
        for side in (-1,1):
            for x in np.arange(a-1.3,b+1.3,.462):
                start=max(a+.3,x)
                end=min(b-.3,x+1.29)
                if end-start<.034: continue
                y=.645+side*((start+end)/2-x-.645)
                lattice.append(block((start+end)/2,y,-18.92+.042*side,(end-start)*1.414,.102,.063,'#c9beab',0,(0,0,side*.7854)))
    group(soft,lattice,'trellis')
    bricks=[]
    for j,x in enumerate(pillars):
        deep=2.66 if j in (2,3) else 1
        front=-16.84 if deep>1 else -18.46
        bricks.extend([block(x,.664,front-deep/2,1,1.328,deep,'#d0bcac'),
                       block(x,1.391,front-deep/2,1.14,.173,deep+.15,'#c0b4a4',.021)])
        for row in range(7):
            pts=[-.5,0,.5] if row%2 else [-.5,-.25,.25,.5]
            for a,b in zip(pts,pts[1:]):
                bricks.append(block(x+(a+b)/2,row*.187+.091,front,(b-a)-.019,.165,.052,rng.choice(['#a46c54','#976454','#b0785b','#986252','#b67f65'])))
    group(hard,bricks,'piers',.86)
    steps=[]
    for j in range(4):
        y=.428*(j+1)
        z=-16.04-j*.795
        steps.append(block(-1.655,y-.245,z-.48,4.78,.404,.85,'#eee9dc'))
        steps.append(block(-1.655,y-.056,z-.445,4.83,.113,.89,'#d3cbb9',.016))
        steps.append(block(-1.655,y-.132,z-.049,4.79,.038,.025,'#807565'))
    # Along the fronts, paint has worn through in small contiguous patches.
    bare=[]
    for j in range(4):
        y=.428*(j+1)
        z=-16.04-j*.795+.006
        for x,l in [(-3.98,.37),(-3.23,.61),(-2.36,.52),(-1.41,1.24),(.21,.43)]:
            x+=wear_rng.uniform(-.04,.145)
            for k in range(12):
                if wear_rng.random()<.29: continue
                a=x+l*k/12
                b=a+l/12
                top=y-wear_rng.uniform(.018,.049)
                bottom=y-wear_rng.uniform(.076,.106)
                bare.append(([(a,bottom,z),(b,bottom+.006,z),(b,top,z),(a,top-.009,z)],
                             wear_rng.choice(['#a58565','#c0a482','#a79279'])))
    group(soft,[quads('worn edges',bare)],'tread wear')
    group(hard,steps,'stair',1.8,weather('scuffed steps',(1.37,11,8),.358,'#9c8066'))
    # Sash windows, meeting rails and individual slanted shutter louvers
    for level in (0,1):
        case=[]
        details=[]
        for x in ([-9.15,5.79] if not level else [-9.15,-1.55,5.79]):
            y=5.4+level*6.96
            z=wall+.17
            case.append(block(x,y,z,2.26,4.2,.11,'#474841'))
            for s in (-1,1):
                case.append(block(x+s*1.118,y,z+.054,.155,4.31,.17,ivory))
                case.append(block(x,y+s*2.135,z+.069,2.55,.18,.27,ivory))
                case.append(block(x,y+s*2.25,z+.09,2.69,.067,.33,trim))
                for t in (-1,1):
                    case.append(block(x+s*.535,y+t*1.018,z+.054,.99,1.931,.034,'#56534c' if t==1 else '#666154'))
                case.append(block(x+s*.348,y,z+.123,.042,4.1,.05,trim))
                # Old green-black shutters, one dropped at the lower hinge
                rot=-.108 if not level and x<0 and s==1 else .014*s
                def panel(dx,dy,dz,w,h,d,col,angle=0):
                    pos=V((x+s*1.804,y-(.13 if rot<-.1 else 0),z))+Matrix.Rotation(rot,3,'Z')@V((dx,dy,dz))
                    details.append(box(pos,(w,h,d),col,0,(angle,0,rot)))
                panel(0,0,0,1.06,4.14,.117,'#2e3631')
                for t in (-1,1):
                    panel(.477*t,0,.084,.11,4.16,.085,'#40483f')
                for yy in (-2,0,2): panel(0,yy,.074,.9,.16,.079,'#434a42')
                for yy in np.arange(-1.84,1.91,.128):
                    if abs(yy)>.1: panel(0,yy,.078,.861,.112,.047,'#3e463f',-.44)
            for yy in (-1,0,1):
                case.append(block(x,y+yy,z+.13,2.138,.093 if not yy else .042,.071,trim))
        group(hard,case,'sashes'+str(level),1 if not level else .51)
        group(soft,details,'shutters'+str(level))
    entry=[]
    z=wall+.202
    def door(dx,y,dz,w,h,d,col,b=0):
        entry.append(block(center+dx,y,z+dz,w,h,d,col,b))
    door(0,4.53,0,4.38,5.63,.14,trim)
    door(0,4.16,.098,2.23,4.87,.12,'#373d38')
    door(0,6.99,.09,3.76,.67,.045,'#4a473d')
    for s in (-1,1):
        for dx in [1.183,2.036]: door(dx*s,4.55,.172,.157,5.67,.23,ivory)
        door(1.602*s,4.968,.144,.564,2.76,.054,'#524e42')
        for yy in (4.5,5.412): door(1.602*s,yy,.184,.595,.061,.042,ivory)
        door(1.602*s,2.66,.127,.556,1.376,.116,grey,.032)
        for y,h in [(2.68,1.35),(4.4,1.51),(5.79,.838)]:
            door(.485*s,y,.165,.806,h,.077,'#242b28',.034)
            door(.485*s,y,.209,.68,h-.14,.06,'#353b37',.027)
    for y,h,w in [(7.48,.24,4.54),(7.64,.085,4.81),(6.57,.13,4.16)]:
        door(0,y,.168,w,h,.35,ivory)
    door(.945,3.79,.188,.143,.52,.096,'#8c693e')
    entry.append(ball((center+.943,3.841,z+.297),.085,'#c99d5b',2))
    entry.append(block(center,1.745,wall+1.02,2.66,.045,1.356,'#896746'))
    group(hard,entry,'entry',1.28)
    x,z=-4.59,wall+.58
    iron='#39352c'
    lamp=[block(x,5.47,z-.338,.185,.7,.18,iron),
          tube([(x,y,z) for y in (4.97,5.1,5.16,5.64,5.7,5.896,5.96)],[.04,.06,.15,.249,.267,.087,.036],iron,6,smooth=False),
          tube([(x,5.186,z),(x,5.63,z)],[.17,.268],'#e1d1a4',6,smooth=False)]
    for j in range(6):
        a=j*math.pi/3
        lamp.append(tube([(x+r*math.cos(a),y,z+r*math.sin(a)) for r,y in ((.164,5.16),(.27,5.65))],.018,iron,5))
    group(soft,lamp,'lantern')
