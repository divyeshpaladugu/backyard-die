"""Weathered lookout above the dry sand and a low fishing pier."""
import math, random
import numpy as np
import bpy
from kit import box, tube, lin, join, V

def tower(hard,soft):
    r=random.Random(16)
    base=V((-18.19,0,-27.16))
    carpentry=[]
    details=[]
    def wood(tint):
        c=lin(tint)*r.uniform(.95,1.045)
        return lambda p,n:(*c,.46)
    def board(c,s,tint,rotation=(0,0,0),bevel=.009):
        carpentry.append(box(base+V(c),s,wood(tint),bevel,rotation))
    def beam(a,b,w,d,tint):
        a,b=V(a),V(b)
        t=b-a
        if abs(t.z)<.001:
            board((a+b)*.5,(t.length,w,d),tint,(0,0,math.atan2(t.y,t.x)))
        else:
            board((a+b)*.5,(d,w,t.length),tint,(-math.atan2(t.y,t.z),0,0))
    silver='#c8bdaf'
    white='#fff9ee'
    ivory='#fcf7f0'
    # Splayed timber frame. Offset each diagonal so they lap at the crossing.
    for sx in [-1,1]:
        for sz in [-1,1]:
            board((sx*2.55,1.14,sz*1.89),(.185,2.42,.19),silver,(-.105*sz,0,.072*sx))
            board((sx*2.63,.065,sz*2.01),(.49,.15,.47),'#96877c')
        x=sx*2.58
        for i in [-1,1]:
            beam((x+.102*i,.12,-1.92*i),(x+.102*i,2.31,1.92*i),.16,.096,'#d7c9ba')
        z=1.91*sx
        for i in [-1,1]:
            beam((-2.65*i,.15,z+.1*i),(2.58*i,2.27,z+.1*i),.151,.094,'#c5b6a8')
            for px,py in [(2.54*i,2.18),(-2.54*i,.23)]:
                details.append(tube([base+V((px,py,z)),base+V((px,py,z+.22*sx))],.039,'#4a423c',6))
        board((0,2.30,1.97*sx),(5.78,.21,.13),'#e8ded2')
        board((2.67*sx,2.29,0),(.14,.19,4.25),'#eee6d8')
    for k in range(12):
        board((0,2.475,(k-5.5)*.36),(5.82,.139,.353),ivory)
    # Cedar cladding, a service door on the deck and inset window frames.
    board((-.6,3.97,0),(3.85,2.85,3.55),'#bfad98')
    for side in [-1,1]:
        for k in range(17):
            board((-.6+(k-8)*.23,3.98,1.80*side),(.222,2.91,.086),r.choice([ivory,'#efe9df','#fcfaf3']))
        for k in range(16):
            board((-.60+side*1.965,3.34,(k-7.5)*.225),(.075,1.57,.216),ivory)
        for x in [-2.56,1.37]:
            board((x,4.,side*1.83),(.109,2.86,.11),white)
        board((-.73,4.82,1.853*side),(2.48,.76,.058),'#736766')
        for i in [-1,1]:
            board((-.73+i*1.23,4.82,1.895*side),(.066,.86,.069),white)
            board((-.73,4.82+.4*i,1.905*side),(2.56,.071,.075),white)
        for i in range(3):
            board((-1.55+.82*i,4.82,1.886*side),(.77,.66,.034),'#969499' if i!=1 else '#7c7e83',bevel=0)
        board((-.6,5.47,1.84*side),(4.29,.18,.11),silver)
    board((1.42,4.,1.18),(.09,2.83,1.),'#ad9784')
    for j in range(4):
        board((1.474,3.97,.85+j*.22),(.051,2.69,.208),'#dfd8d1')
    details.append(tube([base+V((1.5,3.78,.87)),base+V((1.59,3.78,.87))],.047,'#605048',7))
    board((1.52,4.73,-.52),(.081,1.52,2.19),'#a6a3a6',(0,0,-.16))
    for z in [.59,-1.63,-.54]:
        board((1.58,4.73,z),(.1,1.58,.091),ivory,(0,0,-.16))
    for y in [4.02,5.38]:
        board((1.59+(y-4.73)*.16,y,-.52),(.13,.11,2.37),white)
    board((-.41,5.635,0),(4.75,.24,4.22),'#e4d8c6')
    board((-.41,5.795,0),(4.99,.118,4.46),white)
    board((-.41,5.877,0),(5.06,.06,4.52),'#dad1c6')
    # Walkway and rail. The ladder opens onto the back of the deck.
    for k in range(5):
        board((2.81,3.225,1.03*(k-2)),(.106,1.54,.119),ivory)
    for y in [3.16,3.901]:
        board((2.81,y,0),(.157,.104,4.38),white)
        board((2.08,y,2.06),(1.48,.106,.147),white)
    board((1.51,3.24,2.06),(.107,1.41,.12),ivory)
    for x in [1.64,2.58]:
        beam((x,.04,-3.58),(x,2.68,-2.03),.14,.097,silver)
    for j in range(6):
        board((2.11,.35+j*.395,-3.32+j*.229),(1.14,.068,.299),ivory)
    o=join(carpentry,'lookout')
    o['dens']=.84
    hard.append(o)
    soft.append(join(details,'hardware'))

def pier(far):
    """Low pilings and rails fading into the rose light offshore."""
    import bmesh
    from kit import obj
    bm=bmesh.new()
    albedo=bm.verts.layers.float_color.new('alb')
    r=random.Random(301)
    from ocean import PIER_X,PIER_Z,PIER_SLOPE,BAY,BAYS
    along=V((1,0,PIER_SLOPE)).normalized()
    across=V((-along.z,0,along.x))
    up=V((0,1,0))
    start=V((PIER_X,0,PIER_Z))
    mist=lin('#edc6bb')
    def timber(x,y,z,w,h,d,color,grade=0):
        c=start+x*along+float(z)*across+y*up
        b=lin(color)*r.uniform(.86,1.1)
        # Shared corners carry a painted top light, the piling foot goes dark at the water.
        points=[]
        for k in range(8):
            u,v,t=2*(k&1)-1,2*((k>>1)&1)-1,2*(k>>2)-1
            p=c+along*(w*.5*u)+up*(h*.5*v+grade*w*.5*u)+across*(d*.5*t)
            vert=bm.verts.new(p)
            fog=.095+.162*max(0,1-x/70)
            col=b*(1+.31*v-.12*u-.17*t)
            vert[albedo]=(*((1-fog)*col+fog*mist),1.)
            points.append(vert)
        for face in [(0,4,6,2),(1,3,7,5),(0,1,5,4),(2,6,7,3),(0,2,3,1),(4,5,7,6)]:
            bm.faces.new([points[k] for k in face])
    length=BAYS*BAY
    for side in (-1,1):
        timber(length/2,1.42,1.08*side,length,.22,.21,'#664f42')
        for y in (1.81,2.09):
            timber(length/2,y,side*1.23,length,.059,.065,'#92755a')
    timber(length/2,1.57,0,length,.128,2.68,'#ad8667')
    for j in range(BAYS+1):
        x=j*BAY
        timber(x,1.31,0,.21,.16,2.8,'#826550')
        for side in [-1,1]:
            z=1.085*side
            timber(x,.465,z,.141,1.74,.157,'#5c4a43')
            timber(x,.045,z,.154,.46,.169,'#332d32')
            if j%3==0 and j<BAYS:
                timber(x+.5*BAY,.98,z+.086,.95*BAY,.075,.056,'#806350',.71)
                timber(x+.5*BAY,.98,z-.086,.95*BAY,.075,.056,'#806350',-.71)
            timber(x,1.85,1.21*side,.064,.53,.076,'#735848')

        if j%4==0:
            timber(x,2.28,-.92,.073,1.57,.075,'#715746')
            timber(x+.103,3.09,-.92,.258,.056,.087,'#5b4744')
            timber(x+.21,3.044,-.92,.124,.053,.121,'#f5c38d')
    # Ramp and handrails at the inland end.
    for j in range(19):
        x=(j+.5)*.28
        y=1.57-.293*x
        timber(length+x,y,0,.275,.107,2.65,'#bb916e',-.293)
        if j%3==0:
            for side in [-1,1]:
                timber(length+x,.5*y-.08,side*1.08,.15,y+.22,.15,'#705647')
                timber(length+x,y+.28,side*1.21,.063,.53,.068,'#96775f')
    for side in [-1,1]:
        timber(length+2.66,1.31,side*1.21,5.32,.065,.075,'#977d69',-.293)
    for z in np.linspace(-1.1,1.1,6):
        timber(0,1.85,z,.06,.51,.073,'#976f55')
    timber(0,2.09,0,.073,.073,2.53,'#8c6851')
    o=obj('pier',bm)
    m=bpy.data.materials.new('pier haze')
    m.use_nodes=True
    nt=m.node_tree
    a=nt.nodes.new('ShaderNodeVertexColor')
    a.layer_name='alb'
    em=nt.nodes.new('ShaderNodeEmission')
    nt.links.new(a.outputs[0],em.inputs[0])
    nt.links.new(em.outputs[0],nt.nodes['Material Output'].inputs[0])
    o.data.materials.append(m)
    o.visible_shadow=False
    o.visible_diffuse=False
    far.append(o)
