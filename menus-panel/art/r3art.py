from kit import *
from more import tex
import numpy as np
from PIL import Image,ImageDraw
Y='#ffc814'
def coin(z,x,y,rot,top=False,emb=None):
    m=mat(Y,.28,coat=.5);k=mat('#e2a200',.35,coat=.4);o=[cyl(m,r=1,h=.27,bev=.05,v=96),tor(m,(0,0,.12),.88,.075)]
    n=40  # milled edge
    for i in range(n):a=i/n*math.tau;o.append(cube(k,(math.cos(a)*.995,math.sin(a)*.995,0),(.03,.05,.15),0,(0,0,a)))
    if top:o.append(cyl(k,(0,0,.135),.8,.01,0,v=96));o.append(emb()) if emb else None
    return grp(o,(x,y,z),(0,0,rot),1)
def cupmark():
    m=mat(Y,.28,coat=.5);a=ext([(-.27,-.42),(.27,-.42),(.38,.34),(-.38,.34)],.09,m,.03,(0,0,0),(0,0,.17));b=cube(m,(0,.42,.17),(.9,.14,.1),.04);return grp([a,b],(0,0,0),(0,0,.0),1)
I={}
def st(n,emb=None):
    def f():
        off=[(.0,.0),(.09,.03),(-.07,-.02),(.05,.0),(-.02,.03)]
        gs=[coin(-.75+i*.285,off[i][0],off[i][1],i*1.3 if i<n-1 else .15,i==n-1,emb) for i in range(n)];grp(gs,(0,0,0),(.12,0,0),1.28)
    return f
I['coin_stack']=st(5,cupmark);I['coin_stack_plain']=st(5)
def pile():
    k=.72;L=[]
    for x,y,n in[(-.95,.35,4),(.95,.4,5),(0,-.45,3)]:
        for i in range(n):L.append(coin(-1+i*.285,x*1.18+.05*((i*7)%3-1),y*1.5,i,i==n-1,None))
    e=coin(-.93,1.35,-1.25,.4,True,None);e.rotation_euler=(.18,-.12,.4);L.append(e);grp(L,(0,.3,.05),(.1,0,0),.78)
I['coin_pile']=pile
# shirts on their own, so nobody's head is on five stickers
def cloth(k,S=512):
    im=Image.new('RGB',(S,S),'#fff6e4');d=ImageDraw.Draw(im)
    if k=='stripe':
        im.paste('#d5473c',(0,0,S,S))
        for y in range(20,S,62):d.rectangle((0,y,S,y+17),fill='#fbeede')
    if k=='red':im.paste('#d63a30',(0,0,S,S))
    if k=='picnic':
        c=[(216,50,31),(238,154,138),(255,246,228)];q=32
        for i in range(S//q):
            for j in range(S//q):d.rectangle((i*q,j*q,i*q+q,j*q+q),fill=c[(i%2)+(j%2)])
    if k=='rugby':
        for i,y in enumerate(range(0,S,74)):d.rectangle((0,y,S,y+74),fill=['#1c2f5e','#ffc533','#1c2f5e','#fff6e4'][i%4])
    if k=='luau':
        im.paste('#0f8f8a',(0,0,S,S));r=np.random.default_rng(2)
        for i in range(4):
            for j in range(4):
                x,y=i*128+50+(j%2)*50,j*128+56;c=['#fff1d6','#ff7d62'][(i+j)%2]
                for a in range(5):
                    t=a*1.2566+i;d.ellipse((x+27*math.cos(t)-21,y+27*math.sin(t)-21,x+27*math.cos(t)+21,y+27*math.sin(t)+21),fill=c)
                d.ellipse((x-12,y-12,x+12,y+12),fill='#ffb32e')
    if k=='tiedye':
        y,x=np.mgrid[0:S,0:S]-S/2;t=(np.arctan2(y,x)/6.2832+np.hypot(x,y)/330)%1;P=np.array([[238,54,72],[255,140,40],[255,221,60],[60,190,90],[40,130,230],[130,70,210]],float);f=t*6;i=f.astype(int)%6;w=np.clip((f%1-.5)*2.4,0,1)[...,None];im=Image.fromarray((P[i]*(1-w)+P[(i+1)%6]*w).astype(np.uint8))
    p=f'/tmp/m/r2/cl-{k}.png';im.save(p);return p
def shirt(k,collar):
    def f():
        m=mat('#ffffff',.85);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(cloth(k));c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Generated'],t.inputs['Vector']);nt.links.new(t.outputs[0],b.inputs['Base Color'])
        p=[(-.66,-1.15),(.66,-1.15),(.7,.12),(1.02,-.16),(1.42,.42),(.78,1.0),(.36,1.12),(.2,.96),(0,.9),(-.2,.96),(-.36,1.12),(-.78,1.0),(-1.42,.42),(-1.02,-.16),(-.7,.12)]
        L=[ext(p,.36,m,.1)];w=mat(collar,.8)
        for s in(-1,1):L.append(ext([(0,.72),(s*.13,.62),(s*.42,.98),(s*.36,1.14),(s*.17,1.0)],.1,w,.03,l=(0,-.2,0)))
        L.append(cube(w,(0,-.19,.56),(.13,.05,.42),.02))
        for z in(.64,.46):L.append(ball(mat('#2a2f45',.5),(0,-.225,z),.027))
        L.append(ball(mat('#151a2c',.9),(0,-.02,1.03),1,(.2,.12,.09)));grp(L,(0,0,0),(0,0,.24),1.14)
    return f
for k,c in[('stripe','#fff6e4'),('red','#fff6e4'),('picnic','#fff6e4'),('rugby','#fff6e4'),('luau','#0c7d79'),('tiedye','#fff6e4')]:I['sh-'+k]=shirt(k,c)
if __name__=='__main__':
    for k in(sys.argv[1:] or I):s=reset();I[k]();shot(k,s)
