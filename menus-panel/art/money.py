from kit import *
Y='#ffc814';D='#9a5a00'
def flat(r=(1.05,0,.0)):return r
def coin(body,rim,face,name,shape=None):pass
I={}
def reg(f):I[f.__name__]=f;return f
def base(edge=True,c=Y,d='#d98a00'):
    o=[cyl(mat(c,.3,coat=.5),r=1,h=.24,bev=.05),tor(mat(c,.25,coat=.5),(0,0,.12),.86,.085)];return o
@reg
def coin_five():
    o=base();[o.append(ball(mat(D,.5),(x*.31,y*.31,.125),1,(.14,.14,.03))) for x,y in F[4]];grp(o,r=(1.05,.0,.3),s=1.35)
@reg
def coin_cup():
    o=base();o.append(ext([(-.24,-.42),(.24,-.42),(.36,.38),(-.36,.38)],.08,mat(D,.5),.03,(0,0,0),(0,0,.14)));o.append(cube(mat(D,.5),(0,.45,.14),(.84,.12,.09),.04));grp(o,r=(1.05,0,0),s=1.35)
@reg
def coin_stack():
    for j,(z,x) in enumerate([(-.7,.03),(-.38,-.06),(-.06,.05)]):
        grp(base(),(x,0,z),(.0,0,j),1.05)
    o=base();[o.append(ball(mat(D,.5),(x*.31,y*.31,.125),1,(.14,.14,.03))) for x,y in F[4]];grp(o,(0,0,.27),(.12,0,.3),1.05)
@reg
def coin_square():
    m=mat(Y,.3,coat=.5);o=[cube(m,s=(1.7,1.7,.26),bev=.12)]
    [o.append(ball(mat(D,.5),(x*.42,y*.42,.135),1,(.17,.17,.04))) for x,y in F[4]];grp(o,r=(1.05,0,.35),s=1.15)
def gemcut(c,n=8,glass=.0):
    v=[];R=1.05
    for r,z in[(.62,.42),(1.05,.12)]:
        for i in range(n):
            a=(i+(.5 if r<1 else 0))/n*math.tau;v.append((r*math.cos(a),r*math.sin(a),z))
    v.append((0,0,-1.05));f=[tuple(range(n))]
    for i in range(n):j=(i+1)%n;f+=[(i,j,n+j),(i,n+j,n+i),(n+i,n+j,2*n)]
    # facets alternate tint so that it reads when small
    o=mesh(v,f,mat(c[0],.08,coat=1));[o.data.materials.append(mat(x,.08,coat=1)) for x in c[1:]]
    for i,p in enumerate(o.data.polygons):p.material_index=0 if i==0 else 1+(i*7+i//3)%(len(c)-1)
    return o
@reg
def diamond():grp([gemcut(['#c8f6ff','#4fd0f5','#1ea4e6','#8fe6ff','#0f7fd0'])],(0,0,.25),(.25,0,.2),1.4)
@reg
def diamond_die():
    m=mat('#3cc4f2',.05,coat=1)
    # a die cut like a gem: big chamfers
    b=bpy.ops.mesh.primitive_cube_add(size=1);o=fin(mat('#35b8f0',.08,coat=1),.2,False,1)
    for x in['#8feaff','#1590dd']:o.data.materials.append(mat(x,.06,coat=1))
    o.modifiers['b'].material=1
    L=[o]
    for i,n in enumerate([0,5,1,4,2,3]):
        k=-1 if i%2 else 1;a=i>>1
        for u,w in F[n]:
            u*=.18;w*=.18;d=.5*k;p=(d,u,w) if a==0 else (u,d,w) if a==1 else (u,w,d);t=.078;q=(.03,t,t) if a==0 else (t,.03,t) if a==1 else (t,t,.03);L.append(ball(mat('#ffffff',.3),p,1,q))
    grp(L,r=(.12,0,.6),s=1.62)
@reg
def ice():
    m=mat('#a5e4fb',.12,glass=.75,ior=1.2,coat=1);die(m,mat('#1b6fae',.4),s=1.55,bev=.17)
@reg
def emerald():grp([gemcut(['#c9ffd9','#25c06a','#0c9350','#6fe89b','#067a45'],6)],(0,0,.25),(.25,0,.3),1.4)
@reg
def clover():
    g=mat('#2fae4a',.35,coat=.5);k=mat('#1f8637',.4);o=[]
    for i in range(4):
        a=i*math.pi/2+.35
        for s in(-1,1):o.append(ball(g,(math.cos(a+s*.36)*.72,math.sin(a+s*.36)*.72,0),.43,(1,1,.3)))
        o.append(ball(g,(math.cos(a)*.42,math.sin(a)*.42,0),.36,(1,1,.34)));b=cyl(k,(math.cos(a)*.5,math.sin(a)*.5,.125),.035,.75,0,(math.pi/2,0,a+math.pi/2));o.append(b)
    s=cyl(k,(.3,-1.15,-.03),.075,1.2,.02,(math.pi/2,0,.3));o.append(s);grp(o,(0,0,.2),(1.15,0,0),1.12)
@reg
def fireflies():
    gl=mat('#dff5ff',.03,glass=1,ior=1.08);o=[lathe([(0,-.98),(.72,-.98),(.85,-.86),(.85,.45),(.64,.72),(.64,.85)],gl)]
    o.append(cyl(mat('#6b3fd1',.35,coat=.4),(0,0,.98),.74,.3,.05));random.seed(4)
    for x,y,z,r in[(-.35,-.1,-.4,.2),(.3,-.3,.05,.22),(-.15,.1,.35,.17),(.38,.2,-.6,.16),(-.02,-.35,-.68,.15)]:o.append(ball(mat('#c8ff2e',emit=2.2),(x,y,z),r))
    o.append(cyl(mat('#3f7d2d',.8),(0,0,-.92),.74,.1,.02));grp(o,r=(0,0,0),s=1.3)
@reg
def marble():
    m=mat('#7a35e0',.05,coat=1);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');w=nt.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=.7;w.inputs['Distortion'].default_value=5;w.inputs['Detail'].default_value=0;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].color=hexc('#5b20c4');e[1].position=.45;e[1].color=hexc('#a04dff');x=e.new(.72);x.color=hexc('#ffffff');x=e.new(.84);x.color=hexc('#ff6fd0')
    c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],w.inputs['Vector']);nt.links.new(w.outputs['Fac'],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color']);o=ball(m,r=1.4);o.rotation_euler=(.5,.4,.3)
@reg
def ticket():
    p=[];W,H=1.25,.68
    p=[(-W,-H),(W,-H)]
    for i in range(9):a=-math.pi/2-i/8*math.pi;p.append((W+.28*math.cos(a),.28*math.sin(a)))
    p+=[(W,H),(-W,H)]
    for i in range(9):a=math.pi/2-i/8*math.pi;p.append((-W+.28*math.cos(a),.28*math.sin(a)))
    o=[ext(p,.1,mat('#ef3f77',.55),.02,(0,0,0))];w=mat('#fff3e0',.6)
    for x,y in F[4]:o.append(ball(w,(x*.27,y*.27,.05),1,(.12,.12,.02)))
    for s in(-1,1):
        for j in range(5):o.append(cube(w,(s*.72,-.5+j*.25,.05),(.04,.12,.02),.005))
    grp(o,r=(1.0,-.0,.35),s=1.22)
@reg
def bolt():
    grp([ext([(.15,1.3),(-.75,-.12),(-.08,-.12),(-.3,-1.3),(.75,.3),(.08,.3),(.5,1.3)],.42,mat('#b04cff',.2,coat=1),.07)],r=(0,.05,.45),s=1.12)
if __name__=='__main__':
    for k in(sys.argv[1:] or I):s=reset();I[k]();shot(k,s);print('did',k,flush=True)
