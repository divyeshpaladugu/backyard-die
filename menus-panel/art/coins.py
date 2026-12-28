# Coins: one gold all over, a die face struck into the middle (raised square, five dimples). Yellow, never brown.
import sys;sys.path.insert(0,'/tmp/m/r2')
from kit import *
from PIL import Image,ImageFilter
import numpy as np,cv2
def gold():return glow('#ffc20e',.3,.3)
def pip():return glow('#ff9a00',.4,0)
def glow(c,r,m):
    q=mat(c,r,m,coat=.4);b=next(n for n in q.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs;b['Emission Color'].default_value=hexc(c);b['Emission Strength'].default_value=.16;return q
def coin(l,r=(0,0,0),s=1,face=True):
    g=gold();P=[(0,.17),(.80,.17),(.84,.185),(.86,.24),(.90,.265),(.97,.26),(1.0,.22),(1.0,.05),(.985,.0),(.0,0)]
    o=[lathe(P,g,n=128)]
    for i in range(36):
        a=i/36*math.tau;c=cube(g,(1.0*math.cos(a),1.0*math.sin(a),.125),(.05,.075,.17),.018);c.rotation_euler=(0,0,a);o.append(c)
    if face:
        q=cube(g,(0,0,.19),(1.0,1.0,.13),.05);q.rotation_euler=(0,0,.0)
        o.append(q)
        for x,y in F[4]:o.append(ball(pip(),(x*.29,y*.29,.255),1,(.125,.125,.022)))
    return grp(o,l,r,s)
def pics():
    def one():coin((0,0,-.1),(math.radians(62),0,math.radians(8)),1.62)
    def stack():
        L=[coin((.12+.05*((i*7)%3-1),.35,-1.05+i*.27),(0,0,i*1.7),1) for i in range(6)]
        L.append(coin((-.28,-1.02,-.22),(math.radians(66),math.radians(-4),math.radians(-9)),1.0));grp(L,(.06,0,.12),(.20,0,0),1.12)
    def pile():
        L=[]
        for x,y,n in((-1.18,.7,3),(1.0,.85,4),(-.12,-.55,2)):
            for i in range(n):L.append(coin((x+.05*((i*7)%3-1),y,-1+i*.27),(0,0,(x+i*1.3) if i<n-1 else .35+x*.2),1))
        L.append(coin((1.42,-1.42,-.35),(math.radians(58),math.radians(4),math.radians(14)),1));grp(L,(0,.25,.1),(.22,0,0),.80)
    return dict(coin_one=(one,360,360),coin_stack=(stack,360,360),coin_pile=(pile,460,360))
def edge(im,e):
    a=(np.asarray(im)[...,3]>110).astype(np.uint8);d=cv2.distanceTransform(1-a,cv2.DIST_L2,5);m=Image.fromarray((np.clip(e+.5-d,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6));b=Image.new('RGBA',im.size,(255,255,255,0));b.putalpha(m);b.alpha_composite(im);return b
n=sys.argv[-1]
f,w,h=pics()[n];s=reset();s.render.resolution_x=w*2;s.render.resolution_y=h*2;s.cycles.samples=40;f();s.render.filepath=f'/tmp/m/r2/coin/{n}.png'
from mathutils import Vector
s.camera.data.lens=78;bpy.ops.render.render(write_still=True)
