"""Distant blocks are prelit vertex colors, exported with the soft mesh."""
import random, math
import bpy, bmesh
import numpy as np
from kit import V,obj,lin

def night(o):
    m=bpy.data.materials.get('Night colors')
    if m is None:
        m=bpy.data.materials.new('Night colors')
        m.use_nodes=True
        m.cycles.emission_sampling='NONE'
        n=m.node_tree
        a=n.nodes.new('ShaderNodeVertexColor')
        a.layer_name='alb'
        em=n.nodes.new('ShaderNodeEmission')
        n.links.new(a.outputs[0],em.inputs[0])
        n.links.new(em.outputs[0],n.nodes['Material Output'].inputs[0])
    o.data.materials.clear()
    o.data.materials.append(m)
    o.visible_shadow=False
    o.visible_diffuse=False
    return o

class Blocks:
    def __init__(self):
        self.bm=bmesh.new()
        self.tint=self.bm.verts.layers.float_color.new('alb')
    def quad(self,a,b,c,d,color,top=None):
        high=color if top is None else top
        vertices=[]
        for p,col in zip((a,b,c,d),(color,color,high,high)):
            v=self.bm.verts.new(p)
            v[self.tint]=(*col,1)
            vertices.append(v)
        self.bm.faces.new(vertices)
    def face(self,x,y,z,w,h,c,top=None):
        a=self.n*z+self.t*x+V((0,y,0))
        u=self.t*w
        v=V((0,h,0))
        self.quad(a,a+u,a+u+v,a+v,c,top)
    def block(self,x,y,z,w,h,d,c,hi=None):
        self.face(x,y,z,w,h,c,hi)
        a=self.t*x+self.n*z+V((0,y,0))
        u=self.t*w
        b=a+u
        r=-self.n*d
        v=V((0,h,0))
        self.quad(a+r,a,a+v,a+r+v,c*.68)
        self.quad(b,b+r,b+r+v,b+v,c*.8)
        self.quad(a+v,b+v,b+v+r,a+v+r,c*1.13)
    def end(self,name):
        return night(obj(name,self.bm))

def escape(b,x,top,z,pitch,ink):
    """Stacked landings, railings and alternating stair flights."""
    def diagonal(x1,y1,x2,y2,d,width):
        a=b.t*x1+b.n*d+V((0,y1,0))
        c=b.t*x2+b.n*d+V((0,y2,0))
        v=V((0,width,0))
        b.quad(a,c,c+v,a+v,ink)
    for row in range(min(3,int((top-.1)/pitch))):
        h=top-(row+1)*pitch
        b.block(x,h,z+.42,1.79,.078,.43,ink,ink*1.36)
        b.face(x,h+.391,z+.44,1.79,.035,ink)
        for j in range(10):
            b.face(x+j*.195,h+.07,z+.438,.023,.336,ink)
        a=1 if row%2 else -1
        y=h+.05
        for d in [0,.26]:
            diagonal(x+.92-.71*a,y-pitch+d,x+.92+.71*a,y+d,z+.36,.038)
        for j in range(9):
            b.face(x+.765+a*(j-4)*.155,y-pitch+(j+.5)*pitch/9,z+.34,.292,.028,ink)

def skyline(far):
    r=random.Random(871)
    b=Blocks()
    foundations=Blocks()
    # Four inward-facing streets. A continuous lower range closes all sight lines.
    for side,n in enumerate([(0,0,1),(-1,0,0),(0,0,-1),(1,0,0)]):
        b.n=V(n)
        b.t=V((n[2],0,-n[0]))
        # Each house touches its neighbor. Only the setback changes, never
        # the extent across the street. Facades continue below the sightline.
        for layer,(depth,count) in enumerate([(31,12),(56,17),(99,21)]):
            step=depth*2.08/count
            edges=[(i-count*.5)*step+r.uniform(-.115,.115)*step for i in range(count+1)]
            if layer==0 and side==0:
                edges[3:7]=[-15.87,-11.39,-6.59,-1.22]
            for i in range(count):
                x=edges[i]
                z=-depth+r.uniform(-1,1)*[.83,2.47,5.8][layer]
                # The western wall is closer to the court. Bring its street
                # forward so the downward kick view never sees the lower plane.
                if side==3 and layer==0:
                    z=-24.27+(z+depth)*.24
                if side==1 and layer==0:
                    z=-25.15+(z+depth)*.62
                w=edges[i+1]-x+.015
                y=r.uniform(*[(3.05,6.4),(4.6,7.82),(6.7,12.8)][layer])
                if side==0 and layer==0:
                    y=[3.7,5.3,3.7,5.37,2.71,4.01,5.6,3.53,4.92,6.06,3.65,5.67][i]
                if layer==1:
                    if side==0: y=min(y,6.27)
                    w*=.98
                if layer==2:
                    w*=r.uniform(.61,.93)
                    if r.random()<.31: y*=.67
                    if side==0:
                        y=[7,8,4,6,5,7.7,4,10.4,5.6,7.66,4,9.7,5,6,8.2,10,5,9,6,4,9][i]
                        if i in [5,7,9,11]:
                            x,z,w={5:(-48,-99,5.05),7:(-36.1,-99,5.66),
                                   9:(-23.4,-104,4.49),11:(-12.9,-98,5.69)}[i]
                base=lin(r.choice([['#3c2d2e','#362a2b','#372b2b','#332729','#413130','#433131'],
                                   ['#293044','#353542','#353543','#303544'],
                                   ['#25334a','#233146','#2b374d','#293850']][layer]))
                b.block(x,-.44,z,w,y+.44,step*.64,base*.81,base*1.04)
                if layer==0:
                    # Low extensions between the neighboring facades and the
                    # parapet. Higher cameras can otherwise see the sky-colored
                    # plane before their sightlines intersect a building.
                    outer=-[19.1,16.1,23.84,13.45][side]
                    foot=base*.79+lin('#131522')
                    height=.14+.042*(i%4)+side*.008
                    foundations.n,foundations.t=b.n,b.t
                    foundations.block(x,-.42,outer,w,.42+height,outer-z+.12,foot)
                    foundations.face(x,height-.067,outer+.013,w,.062,foot*1.37)
                cornice=base*(.64 if layer==0 else .72)
                b.block(x-.1,y-.17,z+.13,w+.2,.29,step*.74,cornice,cornice*1.39)
                if layer==0:
                    b.face(x,y-.53,z+.035,w,.23,base*.48)
                    for k in range(round(w/.51)):
                        b.face(x+.12+k*.51,y-.5,z+.055,.18,.25,base*.8)
                    for row in range(round(y/.16)):
                        b.face(x,row*.16,z+.012,w,.014,base*.76)
                if r.random()<.81:
                    h=r.uniform(.32,1.27)
                    b.block(x+.26*w,y,z-1.2,w*r.uniform(.19,.46),h,1.77,base*.79)
                if r.random()<.45:
                    b.block(x+.77*w,y,z-.34,.4,1.31,.55,cornice)
                if layer==0:
                    for k in (x+.033,x+w-.173):
                        b.face(k,-.2,z+.03,.14,y-.21,base*.76)
                        b.face(k,-.2,z+.039,.037,y-.21,base*1.13)
                    # Brick side chimneys with a stepped coping.
                    if i%3:
                        b.block(x+.88*w,y-.63,z+.01,.47,1.32,.64,base*.81)
                        b.block(x+.88*w-.055,y+.62,z+.08,.58,.13,.77,base*1.22)
                columns=r.randint(*[(4,5),(6,8),(8,10)][layer])
                spacing=w/(columns+.18)
                pitch=[1.49,.88,.603][layer]
                if layer==0 and (i+side*2)%3==0:
                    escape(b,x+.25*w,y-.09,z,pitch,lin('#1a1b24'))
                if layer==2:
                    for j in range(0,columns,3):
                        b.face(x+j*spacing,.39,z+.027,.073,y-.55,base*.74)
                ww=spacing*[.46,.35,.39][layer]
                wh=pitch*[.57,.46,.37][layer]
                rate=r.uniform(.215,.463)
                for j in range(columns):
                    a=x+(.59+j)*spacing-.5*ww
                    for row in range(math.ceil(y/pitch)):
                        floor=y-pitch*(1+row)+.07
                        if floor+wh<(.22,1.44,3.1)[layer]:continue
                        on=r.random()<rate
                        if layer==2 and not on and r.random()<.61:continue
                        c=base*r.uniform(.44,.82)
                        if on:
                            c=lin(r.choice(['#ffca8e','#ffd8a2','#ffe3bd','#f2b479','#eed4b1']))
                            c=c*r.uniform(.09,.49)*[.94,.69,.75][layer]+base*.46
                        if layer==0:
                            b.face(a-.085,floor-.07,z+.03,ww+.17,wh+.16,base*.38)
                            b.face(a-.105,floor-.099,z+.094,ww+.21,.074,base*1.34)
                            b.face(a-.1,floor+wh+.082,z+.07,ww+.2,.058,base*1.16)
                        b.face(a,floor,z+.053,ww,wh,c*.78,c)
                        if layer==0 and on:
                            b.face(a+.06,floor+.06,z+.059,ww-.12,wh*.5,c*.82,c*1.41)
                        if layer==0 and row==0 and j%3==1 and (i+side*2)%3:
                            for k in range(5):
                                b.face(a-.08+(ww+.16)*k/4,floor-.04,z+.14,.027,.39,base*.32)
                            b.face(a-.11,floor+.31,z+.15,ww+.22,.047,base*.39)
                        if layer==0:
                            b.face(a,floor+.58*wh,z+.065,ww,.028,base*.5)
                            b.face(a+ww*.5-.013,floor,z+.065,.026,wh,base*.53)
                            if r.random()<.33:
                                b.face(a,floor+.72*wh,z+.08,ww,.28*wh,base*.78+c*.14)
    far.extend([b.end('city'),foundations.end('street bases')])
