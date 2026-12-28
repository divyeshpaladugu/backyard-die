from kit import *
from cards import scene,wd,cup,flame
I={}
def reg(f):I[f.__name__]=f;return f
def tk(c):
    W,H=1.3,.72;p=[(-W,-H),(W,-H)]
    for i in range(9):a=-math.pi/2-i/8*math.pi;p.append((W+.27*math.cos(a),.27*math.sin(a)))
    p+=[(W,H),(-W,H)]
    for i in range(9):a=math.pi/2-i/8*math.pi;p.append((-W+.27*math.cos(a),.27*math.sin(a)))
    w=mat('#fff6e0',.6);o=[ext(p,.12,mat(c,.5),.03,(0,0,0))];o.append(cyl(w,(0,0,.06),.3,.03,.01));[o.append(cube(w,(s*.78,0,.06),(.06,1.0,.02),.005)) for s in(-1,1)];grp(o,r=(1.05,0,.32),s=1.2)
@reg
def blue_ticket():tk('#1f5bff')
@reg
def blue_lid():
    b=mat('#1f5bff',.35,coat=.4);w=mat('#fffaf0',.4);grp([cyl(b,(0,0,0),1,.2,.05),tor(w,(0,0,.08),.98,.13),tor(mat('#1746cc',.4),(0,0,.11),.6,.05),cyl(mat('#0e2f94',.6),(.35,.1,.105),.09,.02,0)],r=(1.05,0,0),s=1.3)
@reg
def mint_sticker():
    st=[(math.sin(i*math.pi/5)*(.62 if i%2==0 else .27),math.cos(i*math.pi/5)*(.62 if i%2==0 else .27)) for i in range(10)];grp([cyl(mat('#2fd694',.5),(0,0,0),1.05,.09,.03),ext(st,.05,mat('#14201b',.6),.01,(0,0,0),(0,0,.06))],r=(1.1,0,-.15),s=1.35)
@reg
def gold_die():die(mat('#ffc814',.25,coat=.6),mat('#6b3a00',.45),s=1.65)
def tex(kind):
    m=mat('#ffffff',.45,coat=.3);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');c=nt.nodes.new('ShaderNodeTexCoord');r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    def ramp(L,k='CONSTANT'):
        r.color_ramp.interpolation=k;e[0].color=hexc(L[0][1]);e[0].position=L[0][0];e[1].position=L[1][0];e[1].color=hexc(L[1][1])
        for p,q in L[2:]:x=e.new(p);x.color=hexc(q)
    if kind=='wood':t=nt.nodes.new('ShaderNodeTexWave');t.inputs['Scale'].default_value=1.6;t.inputs['Distortion'].default_value=4;t.inputs['Detail Scale'].default_value=.6;ramp([(0,'#8a4f22'),(1,'#d89a55')],'LINEAR')
    if kind=='camo':t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.6;t.inputs['Detail'].default_value=1;ramp([(0,'#3f4a2a'),(.43,'#7d8450'),(.52,'#6a4a2c'),(.6,'#b9ae80')])
    if kind=='disco':
        t=nt.nodes.new('ShaderNodeTexVoronoi');t.distance='CHEBYCHEV';t.inputs['Scale'].default_value=7;t.inputs['Randomness'].default_value=0;nt.links.new(c.outputs['Object'],t.inputs['Vector']);s=nt.nodes.new('ShaderNodeSeparateColor');nt.links.new(t.outputs['Color'],s.inputs[0]);nt.links.new(s.outputs[0],r.inputs[0]);ramp([(0,'#ffffff'),(.25,'#9fb4cc'),(.45,'#ff8ac4'),(.6,'#7be0ff'),(.75,'#ffe27a'),(.88,'#5d7190')]);b.inputs['Metallic'].default_value=.35;b.inputs['Roughness'].default_value=.12
    else:nt.links.new(c.outputs['Object'],t.inputs['Vector']);nt.links.new(t.outputs['Fac'],r.inputs[0])
    nt.links.new(r.outputs[0],b.inputs['Base Color']);return m
K=lambda:mat('#1d1512',.4)
I['die-white']=lambda:die(mat('#fffaf0',.3,coat=.5),K(),s=1.65);I['die-red']=lambda:die(mat('#e02a1a',.3,coat=.5),mat('#fffaf0',.4),s=1.65)
I['die-wood']=lambda:die(tex('wood'),mat('#2b1608',.5),s=1.65);I['die-camo']=lambda:die(tex('camo'),mat('#fffaf0',.5),s=1.65);I['die-disco']=lambda:die(tex('disco'),K(),s=1.65)
@reg
def melon():
    e=die(mat('#ff4358',.35,coat=.4),K(),s=1.65,bev=.13);b=[c for c in e.children if c.modifiers.get('b')][0];b.data.materials.append(mat('#2f9e44',.4,coat=.4));b.modifiers['b'].material=1
I['die-melon']=I.pop('melon')
@reg
def c_hands():
    s=scene('#2f86e8','#58b04a',z=-1.6,cam=(0,-9,.9),look=(0,0,.35),lens=60);r=mat('#f0a878',.5,coat=.2);w=mat('#ffffff',.6)
    for i in range(7):
        x=-2.1+i*.7;ext([(-.31,-1.7),(.31,-1.7),(.31,.0),(0,.32),(-.31,.0)],.14,w,.03,(math.pi/2,0,0),(x,0,-.55+.03*((i*5)%3)))
    L=[ball(r,(0,0,0),1,(.66,.36,.68))]
    for a,l,q in[(.42,.6,.2),(.13,.82,.22),(-.15,.84,.22),(-.43,.68,.2)]:
        px,pz=math.sin(a)*.5,math.cos(a)*.5
        for i in range(30):t=i/29*l;L.append(ball(r,(px+math.sin(a)*t*.9,-.75*t*t,pz+math.cos(a)*t),q))
    for i in range(26):t=i/25*.62;L.append(ball(r,(-(.42+t*.8),-.1-.6*t,-.18+t*.65),.22))
    L.append(cyl(r,(0,.12,-1.1),.42,1.6,.05,r2=.36));L.append(cyl(mat('#e02a1a',.7),(0,.15,-1.5),.6,.8,.08,r2=.56));grp(L,(.15,1.5,.3),(-.05,.12,.12),1.75)
    wd((.0,-.1,1.05),(.4,.35,.6),1.15);return s
@reg
def c_pots():
    s=scene('#ffb52e','#d99a55',z=-1.2,cam=(0,-7.6,.5),look=(0,0,.45),lens=52);st=mat('#93b4d0',.3,coat=.6);k=mat('#22262b',.4);bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=1.0
    bpy.ops.mesh.primitive_circle_add(vertices=64,radius=2.5,fill_type='NGON',location=(0,6.5,1.4),rotation=(math.pi/2,0,0));fin(mat('#fff2b8',emit=.8),0,False)
    lathe([(0,-1.2),(1.25,-1.2),(1.36,-1.08),(1.36,.75),(1.46,.8),(1.46,.9),(1.3,.9),(1.28,-1)],st);cyl(mat('#49bfe8',.08,coat=1),(0,0,.7),1.28,.05,0);tor(mat('#e02a1a',.4),(0,0,-.35),1.365,.045);tor(mat('#e02a1a',.4),(0,0,-.55),1.365,.045)
    for x in(-1,1):o=tor(k,(x*1.5,0,.35),.27,.09,(math.pi/2,0,0));o.scale=(1,1.2,1)
    wd((.05,-.1,1.75),(.5,.5,.5),.9)
    for a in range(9):
        t=a/9*6.28;ball(mat('#8fe0fa',.08,coat=1),(math.cos(t)*(.75+.1*(a%2)),math.sin(t)*.6,1.05+.24*(a%3)),.1+.04*(a%2),(1,1,1.5))
    cup((-1.75,.6,-1.2),.42);cup((1.8,.6,-1.2),.42);return s
if __name__=='__main__':
    for k in(sys.argv[1:] or I):
        if k[:2]=='c_':s=I[k]()
        else:s=reset();I[k]()
        shot(k,s);print('did',k,flush=True)
