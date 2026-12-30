"""Simple neighbor houses: flat surfaces for the baked picture, trim with vertex light."""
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

class House:
    """Local frame: x across, y up, d towards the street. turn=-1 faces the far side of the road."""
    def __init__(self,x,z,turn=1):
        self.o=(x,z); self.t=turn; self.big=[]; self.roof=[]; self.soft=[]; self.fine=[]
    def p(self,x,y,d): return (self.o[0]+x*self.t,y,self.o[1]+d*self.t)
    def quad(self,pts,col,to=None): (self.fine if to is None else to).append(([self.p(*q) for q in pts],col))
    def front(self,x0,x1,y0,y1,d,col,to=None): self.quad([(x0,y0,d),(x1,y0,d),(x1,y1,d),(x0,y1,d)],col,to)
    def side(self,s,d0,d1,y0,y1,x,col,to=None):
        q=[(x,y0,d1),(x,y0,d0),(x,y1,d0),(x,y1,d1)]
        self.quad(q if s>0 else q[::-1],col,to)
    def block(self,x,y,d,w,h,dep,col,rot=(0,0,0),to=None):
        (self.soft if to is None else to).append(box(self.p(x,y,d),(w,h,dep),col,0,(rot[0]*self.t,rot[1],rot[2]*self.t)))
    def walls(self,w,h,dep,col,line,step,sides=(-1,1),gable=None,rise=0):
        a=w/2
        self.front(-a,a,0,h,0,col,self.big)
        for s in sides: self.side(s,-dep,0,0,h,s*a,col,self.big)
        self.quad([(a,0,-dep),(-a,0,-dep),(-a,h,-dep),(a,h,-dep)],col,self.big)
        top=h+(rise if gable=='z' else 0)
        y=1.9
        while y<top-.3:                                  # one thin line per course of boards or bricks
            cut=0 if y<h else a*(y-h)/rise+.1
            if cut<a-.2: self.front(-a+cut,a-cut,y,y+.075,.025,line)
            if y<h-.2:
                for s in sides: self.side(s,-dep,0,y,y+.075,s*(a+.025),line)
            y+=step
        if gable=='z': self.quad([(-a,h,0),(a,h,0),(0,h+rise,0)],col,self.big)
        if gable=='x':
            for s in sides:
                q=[(s*a,h,0),(s*a,h,-dep),(s*a,h+rise,-dep/2)]
                self.quad(q if s>0 else q[::-1],col,self.big)
                y=h+.35
                while y<h+rise-.6:
                    c=dep/2*(y-h)/rise+.3; self.side(s,-dep+c,-c,y,y+.075,s*(a+.025),line); y+=step
        self.front(-a-.05,a+.05,0,1.5,.05,'#8d857a')
        for s in sides: self.side(s,-dep,.05,0,1.5,s*(a+.05),'#8d857a')
    def window(self,x,y,w,h,trim='#eeeae0',shutter=None,d=0,cross=True):
        self.front(x-w/2-.22,x+w/2+.22,y-.2,y+h+.26,d+.05,trim)
        q=[self.p(x-w/2,y,d+.09),self.p(x+w/2,y,d+.09),self.p(x+w/2,y+h,d+.09),self.p(x-w/2,y+h,d+.09)]
        self.fine.append((q,'#4d5a63'))
        # a pulled blind and the sash bars
        self.front(x-w/2,x+w/2,y+h*.66,y+h,d+.105,'#8fa0a8')
        self.front(x-w/2,x+w/2,y+h*.5-.06,y+h*.5+.06,d+.12,trim)
        if cross: self.front(x-.05,x+.05,y,y+h,d+.12,trim)
        self.block(x,y-.24,d+.14,w+.7,.16,.3,trim)
        if shutter:
            for s in (-1,1):
                c=x+s*(w/2+.68)
                self.front(c-.42,c+.42,y-.1,y+h+.1,d+.07,shutter)
    def side_window(self,s,dd,y,w,h,a,trim='#eeeae0'):
        for g,k,col,y0,y1 in ((.05,.22,trim,-.2,h+.26),(.09,0,'#46525b',0,h),(.105,0,'#8495a0',h*.66,h)):
            self.side(s,dd-w/2-k,dd+w/2+k,y+y0,y+y1,s*(a+g),col)
        self.side(s,dd-w/2,dd+w/2,y+h*.5-.06,y+h*.5+.06,s*(a+.12),trim)
    def door(self,x,y,col,w=2.6,h=6.7):
        self.front(x-w/2-.5,x+w/2+.5,y,y+h+1.3,.05,'#f0ece2')
        self.front(x-w/2,x+w/2,y+h+.2,y+h+1,.09,'#5e6d76')
        self.front(x-w/2,x+w/2,y,y+h,.09,col)
        dark=tuple(int(int(col[i:i+2],16)*.72) for i in (1,3,5)); dark='#%02x%02x%02x'%dark
        for s in (-1,1):
            for lo,hi in ((.5,2.7),(3.3,6.1)): self.front(x+s*.62-.42,x+s*.62+.42,y+lo,y+hi,.115,dark)
    def slab(self,x,y0,y1,d0,d1,w,col,thick=.34):        # a roof slope: (y0,d0) eave to (y1,d1) ridge, running along x
        l=math.hypot(y1-y0,d1-d0); a=math.atan2(y1-y0,abs(d1-d0))*(1 if d1<d0 else -1)
        self.block(x,(y0+y1)/2,(d0+d1)/2,w,thick,l,col,(a,0,0),self.roof)
    def roof_x(self,w,h,dep,rise,col,trim):
        k=1.3*rise/(dep/2)
        self.slab(0,h-k+.17,h+rise+.17,1.3,-dep/2,w+2.2,col); self.slab(0,h-k+.17,h+rise+.17,-dep-1.3,-dep/2,w+2.2,col)
        self.block(0,h-k-.12,1.18,w+2.1,.5,.2,trim)
        self.front(-w/2,w/2,h-1,h-.1,.06,trim)
        self.shingles(w+2.2,h-k+.36,h+rise+.36,1.3,-dep/2,col)
        for s in (-1,1):                                 # white boards up the gable edges
            for e in (-1,1):
                d0=-dep/2+e*(dep/2+1.3)
                a=math.atan2(rise+k,dep/2+1.3)*(1 if e>0 else -1)
                self.block(s*(w/2+1.12),h+(rise-k)/2,(d0-dep/2)/2,.16,.62,math.hypot(rise+k,dep/2+1.3),trim,(a,0,0))
    def shingles(self,w,y0,y1,d0,d1,col,n=9):
        dark='#%02x%02x%02x'%tuple(int(int(col[i:i+2],16)*.8) for i in (1,3,5))
        for i in range(1,n):
            f=i/n; g=f+.016
            y,d=y0+(y1-y0)*f,d0+(d1-d0)*f; Y,D=y0+(y1-y0)*g,d0+(d1-d0)*g
            self.quad([(-w/2,y+.05,d),(w/2,y+.05,d),(w/2,Y+.05,D),(-w/2,Y+.05,D)],dark)
    def roof_z(self,w,h,dep,rise,col,trim):               # ridge runs back from the street
        a=math.atan2(rise,w/2); over=1.2; l=math.hypot(rise,w/2)+over
        for s in (-1,1):
            x=s*(w/4+over*math.cos(a)/2); y=h+rise/2-over*math.sin(a)/2+.17
            self.block(x,y,-dep/2+.5,l,.34,dep+2.6,col,(0,0,-s*a),self.roof)
            self.block(x,y-.12,1.86,l,.62,.18,trim,(0,0,-s*a))
    def roof_hip(self,w,h,dep,rise,col,trim):
        a,b=w/2+1.3,1.3; e=-dep-1.3; r=w/2-dep/2; m=-dep/2; y=h+.35
        A,B,C,D=(-a,y,b),(a,y,b),(a,y,e),(-a,y,e); P,Q=(-r,y+rise,m),(r,y+rise,m)
        for q in ([A,B,Q,P],[B,C,Q],[C,D,P,Q],[D,A,P]): self.quad(q,col,self.big)
        self.block(0,h+.1,m,w+2.6,.5,dep+2.6,trim)
        self.front(-w/2,w/2,h-.9,h-.1,.06,trim)
        dark='#%02x%02x%02x'%tuple(int(int(col[i:i+2],16)*.8) for i in (1,3,5))
        for i in range(1,8):
            f=i/8; g=f+.018; X=lambda t:a+(r-a)*t; Y=lambda t:y+rise*t+.05; Z=lambda t:b+(m-b)*t
            self.quad([(-X(f),Y(f),Z(f)),(X(f),Y(f),Z(f)),(X(g),Y(g),Z(g)),(-X(g),Y(g),Z(g))],dark)
    def porch(self,w,dep,floor,top,n,trim,roof,rails=True,r=.32,x=0):
        self.block(x,floor-.15,dep/2,w,.3,dep,'#a59580')
        self.front(x-w/2+.2,x+w/2-.2,0,floor-.3,dep-.3,'#7c7468')
        for s in (-1,1): self.side(s,0,dep-.3,0,floor-.3,x+s*(w/2-.2),'#7c7468')
        self.block(x,top+.4,dep/2,w+.5,.8,dep+.3,trim)
        a=.24; self.block(x,top+1.25,dep/2+.1,w+1.2,.22,dep+1.1,roof,(a,0,0))
        gap=3.4; xs=[x+t*(w/2-.55) for t in np.linspace(-1,1,n)]
        for c in xs:
            self.soft.append(tube([self.p(c,floor,dep-.55),self.p(c,top,dep-.55)],[r,r*.86],trim,8))
            for y in (floor+.15,top-.12): self.block(c,y,dep-.55,r*2.7,.3,r*2.7,trim)
        if rails:
            for p,q in zip(xs,xs[1:]):
                if p<x+.01 and q>x-.01 and n%2==0: continue     # leave the steps open
                if q-p<1: continue
                for y in (floor+.5,floor+2.8): self.block((p+q)/2,y,dep-.55,q-p-.4,.17,.2,trim)
                m=int((q-p)/.62)
                for i in range(1,m):
                    c=p+(q-p)*i/m; self.front(c-.07,c+.07,floor+.5,floor+2.8,dep-.5,trim)
        self.steps(x,dep,floor)
    def steps(self,x,d,floor,w=4.6):
        n=max(2,round(floor/.62))
        for i in range(n): self.block(x,floor*(n-i-.5)/n-.02,d+.5+i,w,floor/n,1.02,'#bdb3a2')
        self.quad([(x-2,.03,d+n),(x-2,.03,d+30),(x+2,.03,d+30),(x+2,.03,d+n)],'#b5ad9e',self.path) if self.path is not None else None
    path=None
    def finish(self,hard,soft,name,dens):
        group(hard,[quads('w',self.big)],name+' walls',dens,WALL())
        group(hard,self.roof,name+' roof',dens*.55) if self.roof else None
        group(soft,self.soft+[quads('f',self.fine)],name+' trim')

def WALL():
    m=bpy.data.materials.get('street paint')
    return m or weather('street paint',(1.1,1.6,1.1),.27,'#c9bca9')

