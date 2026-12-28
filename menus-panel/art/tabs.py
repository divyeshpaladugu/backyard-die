from kit import *
from cards import cup
T={}
def reg(f):T[f.__name__]=f;return f
@reg
def t_stall():
    r=mat('#e02a1a',.4,coat=.3);w=mat('#fffaf0',.5);y=mat('#ffc814',.5);k=mat('#d99a4e',.7);L=[]
    for i in range(6):
        x=-1.25+i*.5;m=r if i%2==0 else w
        for j in range(5):
            a=j/4*1.15;b=(j+1)/4*1.15
        L.append(ext([(-.0,.0),(-.55,-.12),(-1.0,-.5),(-1.0,-.62),(-.5,-.24),(0,-.12)],.5,m,.01,(math.pi/2,0,math.pi/2),(x,-.0,1.15)))
        L.append(cyl(m,(x,-1.0,.55),.25,.12,.03,(math.pi/2,0,0)))
    L.append(cube(k,(0,-.45,-.62),(2.6,.7,.95),.06));L.append(cube(w,(0,-.5,-.1),(2.85,.95,.16),.05))
    for x in(-1.25,1.25):L.append(cube(w,(x,-.1,.4),(.12,.12,1.4),.03))
    L.append(cube(mat('#17603f',.6),(0,.05,.3),(2.4,.08,1.3),.02));e=cup((-.55,-.6,-.02),.34);L.append(e);e=die(mat('#ffc814',.3),mat('#7a4300'),(.4,-.6,.24),(.1,0,.5),.5);L.append(e);grp(L,(0,0,-.05),(0,0,.3),.98)
@reg
def t_bag():
    r=mat('#ffc814',.6);L=[ext([(-.95,-1.2),(.95,-1.2),(1.1,.75),(-1.1,.75)],.75,r,.06)]
    L.append(cube(mat('#e9a800',.6),(0,-.0,.72),(2.1,.6,.1),.03))
    for y in(-.28,.28):
        o=tor(mat('#e02a1a',.5),(0,y,.75),.48,.075,(math.pi/2,0,0));o.scale=(1,1.35,1);L.append(o)
    L.append(ext([(math.sin(i*math.pi/5)*(.55 if i%2==0 else .24),math.cos(i*math.pi/5)*(.55 if i%2==0 else .24)) for i in range(10)],.06,mat('#fffaf0',.5),.01,(math.pi/2,0,0),(0,-.4,-.25)));grp(L,(0,0,-.1),(0,0,.35),1.05)
@reg
def t_tag():
    L=[ext([(-.75,-1.25),(.75,-1.25),(.75,.65),(.3,1.2),(-.3,1.2),(-.75,.65)],.16,mat('#fffaf0',.5),.05),cyl(mat('#e02a1a',.4),(0,-.09,.75),.22,.06,.01,(math.pi/2,0,0)),cyl(mat('#2a1a12',.6),(0,-.13,.75),.12,.02,0,(math.pi/2,0,0))]
    for x,z in[(-.3,-.1),(.3,-.1),(0,-.42),(-.3,-.75),(.3,-.75)]:L.append(ball(mat('#e02a1a',.4),(x,-.08,z),1,(.13,.03,.13)))
    L.append(tor(mat('#ffc814',.6),(.1,-.05,1.25),.5,.045,(math.pi/2,0,.0)));grp(L,(0,0,-.1),(0,.45,.3),1.02)
@reg
def t_die():die(mat('#fffaf0',.3,coat=.5),mat('#1d1512',.4),s=1.65)
@reg
def t_cupdie():
    e=cup((0,0,-1.45),1.12);die(mat('#fffaf0',.3,coat=.5),mat('#1d1512',.4),(.05,0,.85),(.4,.3,.6),.95)
@reg
def t_shirt():
    p=[(-.62,-1.1),(.62,-1.1),(.62,.1),(.95,-.12),(1.32,.42),(.72,.98),(.34,1.08),(.18,.92),(0,.87),(-.18,.92),(-.34,1.08),(-.72,.98),(-1.32,.42),(-.95,-.12),(-.62,.1)]
    L=[ext(p,.34,mat('#1fa7b8',.8),.09)];w=mat('#fffaf0',.8);y=mat('#ffc814',.8)
    for x,z in[(-.32,.35),(.35,.15),(-.2,-.45),(.32,-.75),(-1.0,.35),(1.0,.38)]:
        for i in range(5):a=i*1.257;L.append(ball(w,(x+.13*math.cos(a),-.165,z+.13*math.sin(a)),1,(.1,.03,.1)))
        L.append(ball(y,(x,-.19,z),1,(.075,.03,.075)))
    grp(L,(0,0,0),(0,.0,.3),1.18)
@reg
def t_cap():
    c=mat('#e02a1a',.75);w=mat('#fffaf0',.7);L=[]
    o=ball(c,(0,0,0),1,(1,1.05,.86));L.append(o)
    b=[];n=20
    p=[(math.cos(math.pi+i/n*math.pi)*1.0,math.sin(math.pi+i/n*math.pi)*1.75) for i in range(n+1)]+[(math.cos(-i/n*math.pi)*.95,math.sin(-i/n*math.pi)*.75) for i in range(1,n)]
    L.append(ext(p,.09,w,.03,(.1,0,0),(0,-.1,-.05)));L.append(ball(w,(0,0,.86),.11));h=cube(mat('#0'+'00000'),(0,0,-1),(4,4,2),0);h.hide_render=True;m=o.modifiers.new('k','BOOLEAN');m.object=h;m.operation='DIFFERENCE'
    for i,(x,z) in enumerate([(-.2,.62),(.2,.62),(0,.45),(-.2,.28),(.2,.28)]):L.append(ball(w,(x,-math.sqrt(max(0,1-x*x-(z/.86)**2))*1.05,z),.09))
    grp(L,(0,.3,-.25),(-.05,0,.6),1.12)
@reg
def pile_s():
    pass
if __name__=='__main__':
    for k in(sys.argv[1:] or [x for x in T if x!='pile_s']):s=reset();T[k]();shot(k,s);print('did',k,flush=True)
