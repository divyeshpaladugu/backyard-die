"""The rest of the street: a house on each side, three across the road, parked cars and poles.
Big flat surfaces go in the baked picture, trim and cars carry vertex light. Nothing here is in front of the frat house."""
from kit import *
from house import quads, group, weather
from foliage import crown, sprays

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

def car(soft,x,z,col,turn):
    """A plain parked sedan. Length runs along x."""
    P=lambda u,y,v:(x+u*turn,y,z+v*turn)
    f=[]
    def shell(rows,cols):                                # rows of (y, half width, front u, back u)
        rings=[[P(b,y,w),P(b+.35,y,w*.0+w-.0),P(a-.3,y,w),P(a,y,w*.72),P(a,y,-w*.72),P(a-.3,y,-w),P(b+.3,y,-w),P(b,y,-w*.72)] for y,w,a,b in rows]
        for r in rings: r[0]=r[7][:2]+(0,) if False else r[0]
        for i,(p,q) in enumerate(zip(rings,rings[1:])):
            for k in range(8):
                j=(k+1)%8; f.append(([p[k],p[j],q[j],q[k]],cols[i]))
        f.append((rings[-1],cols[-1]))
    dark='#%02x%02x%02x'%tuple(int(int(col[i:i+2],16)*.7) for i in (1,3,5))
    shell([(.75,2.75,7.3,-7.3),(1.45,3.0,7.6,-7.5),(2.35,3.0,7.45,-7.45),(2.95,2.75,7.0,-7.2)],[dark,col,col,col])
    shell([(2.95,2.62,3.6,-5.3),(4.45,2.1,1.5,-3.6),(4.7,1.85,1.0,-3.1)],['#3d4850',col,col])
    for v,s in ((1,1),(-1,-1)):                          # posts, door lines and handles on the glass
        for u in (-.9,-3.7):
            q=[P(u-.13,2.98,v*2.65),P(u+.13,2.98,v*2.65),P(u+.05,4.46,v*2.13),P(u-.2,4.46,v*2.13)]
            f.append((q if s>0 else q[::-1],col))
        for u in (2.6,-.9,-4.2):
            q=[P(u-.03,1.2,v*3.02),P(u+.03,1.2,v*3.02),P(u+.03,2.85,v*2.86),P(u-.03,2.85,v*2.86)]
            f.append((q if s>0 else q[::-1],dark))
    for u,cc in ((7.63,'#e8e6da'),(-7.56,'#9c3128')):
        for v in (-1,1):
            a,b=v*1.55-.42,v*1.55+.42
            q=[P(u,1.75,b),P(u,1.75,a),P(u,2.2,a),P(u,2.2,b)]
            f.append((q if u>0 else q[::-1],cc))
    parts=[quads('body',f)]
    for u in (4.7,-4.6):
        for v in (-1,1):
            for r,w,cc,g in ((1.12,.36,'#26262a',0),(.62,.05,'#a5a7a6',.2)):
                bm=bmesh.new(); rr=[]
                for e in (-1,1): rr.append([bm.verts.new(P(u+math.cos(k*math.tau/12)*r,1.12+math.sin(k*math.tau/12)*r,v*(2.86+g)+e*w)) for k in range(12)])
                for k in range(12): bm.faces.new([rr[0][k],rr[0][(k+1)%12],rr[1][(k+1)%12],rr[1][k]])
                bm.faces.new(rr[1]); bm.faces.new(rr[0][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
                parts.append(obj('wheel',bm,cc))
    group(soft,parts,'car')

def tree(far,soft,x,z,h,r,seed):
    rng=random.Random(seed); root=V((x,0,z)); fork=V((x+.14,h*.48,z+.24))
    far.append(tube([root,root+V((-.14,1,0)),fork,V((x,h,z))],[.66,.48,.36,.135],'#75604f',7))
    for j in range(3):
        a=2.1*j+seed*.81; d=V((math.sin(a),0,math.cos(a)))
        soft.append(crown(root+V((0,h-r*rng.uniform(.1,.4),0))+d*r*.6,(r*.68,r*.62,r*.68),seed*13+j,True))
    soft.append(crown((x,h+.6,z),(r*.9,r*.76,r*.9),seed*13+4,True))

def row(hard,soft,far):
    paths=[]
    House.path=paths
    white='#efebe1'
    # Left: red brick with tall white columns
    h=House(-42.5,-9); w,H,D=26,18,20
    h.walls(w,H,D,'#9c6350','#b48876',.62,gable='x',rise=6.5)
    h.roof_x(w,H,D,6.5,'#6a6763',white)
    for x in (-10,-5.2,5.2,10):
        h.window(x,3.1,2.5,5,shutter='#2f3b38'); h.window(x,11.3,2.5,4.3,shutter='#2f3b38')
    h.window(0,11.3,2.5,4.3); h.door(0,1.9,'#2f3b38')
    for d in (-4,-10,-16):
        for y in (3.1,11.3): h.side_window(1,d,y,2.4,4.4,w/2)
    h.block(0,1.75,3.5,15,.3,7,'#b5aa98'); h.front(-7.4,7.4,0,1.6,6.8,'#8d5a48')
    for s in (-1,1): h.side(s,0,6.8,0,1.6,s*7.4,'#8d5a48')
    for x in (-6.7,-2.7,2.7,6.7):
        h.soft.append(tube([h.p(x,1.9,6.2),h.p(x,8,6.2),h.p(x,17.2,6.2)],[.62,.6,.5],white,10))
        for y,k in ((2.1,1.6),(17.3,1.5)): h.block(x,y,6.2,k,.4,k,white)
    h.block(0,18.1,3.5,15.2,1.3,7.4,white)
    h.quad([(-7.9,18.75,7.25),(7.9,18.75,7.25),(0,22.6,7.25)],white)
    for s in (-1,1): h.block(s*3.95,20.9,2.2,9,.32,11,'#6a6763',(0,0,-s*.452)); h.block(s*3.95,20.75,7.35,8.9,.5,.3,white,(0,0,-s*.452))
    for s in (-1,1): h.block(s*7.85,18.75,2,.3,.75,10.6,white)
    h.steps(0,7,1.9,6)
    for x in (-11.3,11.3): h.block(x,H+5.4,-10,2.2,8.5,2.8,'#97553f'); h.block(x,H+9.7,-10,2.6,.35,3.2,'#b8aa98')
    h.finish(hard,soft,'brick',.27)
    # Right: blue-grey boards, front gable, deep porch
    h=House(41,-9); w,H,D=22,15.5,22
    h.walls(w,H,D,'#8fa3ac','#73868f',.55,gable='z',rise=8.2)
    h.roof_z(w,H,D,8.2,'#5d5a5c',white)
    for x in (-6.8,0,6.8): h.window(x,10.6,2.7,3.9)
    for x in (-1.3,1.3): h.window(x,17.2,2,3)
    for x in (-6.8,6.8): h.window(x,4,3.6,4.2)
    h.door(0,2.4,'#a3402f')
    for d in (-4,-10,-16):
        for y in (4,10.6): h.side_window(-1,d,y,2.4,4,w/2)
    for y in (.9,H-.4): h.front(-w/2,w/2,y,y+.4,.07,white)
    for s in (-1,1): h.front(s*w/2-.25,s*w/2+.25,1.5,H,.075,white); h.side(s,-.5,0,1.5,H,s*(w/2+.06),white)
    h.porch(w,7,2.4,9,4,white,'#66625f')
    h.finish(hard,soft,'gable',.27)
    # Across the road, facing back
    h=House(-34,58,-1); w,H,D=26,17,18
    h.walls(w,H,D,'#dcc78f','#c1aa72',.6)
    h.roof_hip(w,H,D,6,'#6f5f55',white)
    for x in (-9,-3,3,9): h.window(x,11,2.6,4.2,shutter='#46594b')
    for x in (-8.8,8.8): h.window(x,3.9,3,4.6,shutter='#46594b')
    h.door(0,2.2,'#46594b')
    for s in (-1,1):
        for d in (-5,-12):
            for y in (4,11): h.side_window(s,d,y,2.4,4.2,w/2)
    h.porch(w-2,7,2.2,9,6,white,'#7a6a5f')
    h.block(7,H+6,-9,2.2,5,2,'#96604c')
    h.finish(hard,soft,'yellow',.2)
    h=House(-1,57,-1); w,H,D=24,16.5,20
    h.walls(w,H,D,'#a86f58','#bd917e',.62,gable='x',rise=8.5)
    h.roof_x(w,H,D,8.5,'#57585c','#e6dfd0')
    # a tall front gable in cream with dark timbers
    cream,wood_='#e9dfc8','#5a4335'
    h.front(-11,-1,0,17,1.4,'#a86f58',h.big); 
    # Small panels between the timbers. Their corners stay out from under the beams, which would bake them dark.
    for x0,x1 in ((-10.55,-8.65),(-3.35,-1.45)):
        for y0,y1 in ((9.85,12.95),(13.45,16.75)): h.front(x0,x1,y0,y1,1.505,cream)
    h.front(-11,-1,9.6,17,1.45,cream)
    h.quad([(-11,17,1.45),(-1,17,1.45),(-6,24.6,1.45)],cream)
    h.quad([(-10.1,17.4,1.5),(-6.4,17.4,1.5),(-6.4,22.7,1.5)],cream); h.quad([(-5.6,17.4,1.5),(-1.9,17.4,1.5),(-5.6,22.7,1.5)],cream)
    for s,x in ((-1,-11),(1,-1)): h.side(s,-.1,1.4,0,17,x,'#a86f58',h.big)
    a=math.atan2(7.6,5)
    for s in (-1,1): h.block(-6+s*2.9,20.5,-3.6,10.4,.34,11,'#57585c',(0,0,-s*a),h.roof); h.block(-6+s*2.9,20.4,1.95,10.4,.6,.2,wood_,(0,0,-s*a))
    for y in (9.6,13.2,17): h.front(-11,-1,y-.2,y+.2,1.52,wood_)
    for x in (-10.8,-8.4,-3.6,-1.2): h.front(x-.2,x+.2,9.6,17,1.51,wood_)
    h.front(-6.2,-5.8,19.5,23.8,1.51,wood_)
    for x in (-7.15,-4.85): h.window(x,10.2,1.7,5.6,wood_,None,1.5)
    for x in (-8.3,-6,-3.7): h.window(x,3,1.75,5,'#e6dfd0',None,1.4)
    for x in (4,9): h.window(x,10.4,2.6,4.2,'#e6dfd0')
    h.window(9,3,3,4.8,'#e6dfd0'); h.door(3.4,1.6,'#4f3a2c'); h.steps(3.4,.1,1.6,4.4)
    h.block(10.4,H+7,-9,2.4,9,2.6,'#a15c45')
    h.finish(hard,soft,'timber',.2)
    h=House(33,58,-1); w,H,D=24,15.5,20
    h.walls(w,H,D,'#a9b79a','#8b9a7d',.58,gable='z',rise=7.4)
    h.roof_z(w,H,D,7.4,'#6b625c',white)
    for x in (-7.5,0,7.5): h.window(x,10.4,2.7,3.9)
    h.window(0,17.4,3,3)
    for x in (-7.8,7.8): h.window(x,3.9,3.4,4.4)
    h.door(0,2.2,'#7a3b2e')
    for s in (-1,1):
        for d in (-5,-13):
            for y in (4,10.4): h.side_window(s,d,y,2.4,4,w/2)
        h.front(s*w/2-.25,s*w/2+.25,1.5,H,.075,white)
    h.front(-w/2,w/2,H-.4,H,.07,white)
    h.porch(w,7,2.2,8.8,4,white,'#746a62')
    h.finish(hard,soft,'sage',.2)
    House.path=None
    # Front walks stop at the pavement. The far pavement runs along the far curb.
    clip=[]
    for q,c in paths:
        zs=[p[2] for p in q]; lim=21.6 if min(zs)<20 else 45.7
        clip.append(([(x,.03,min(z,lim) if lim<30 else max(z,lim)) for x,y,z in q],c))
    clip.append(([(-90,.05,42.2),(-90,.05,45.8),(90,.05,45.8),(90,.05,42.2)],'#b3aea0'))
    for x in np.arange(-88,90,4.): clip.append(([(x,.07,42.2),(x,.07,45.8),(x+.09,.07,45.8),(x+.09,.07,42.2)],'#8f8b80'))
    for x in np.arange(-84,86,9.): clip.append(([(x,.04,34.85),(x,.04,35.15),(x+4,.04,35.15),(x+4,.04,34.85)],'#c9b46a'))
    group(soft,[quads('walks',clip)],'far walks')
    for x,z,c,t in ((-21,39.4,'#8c3a30',1),(12.5,39.4,'#4e6a80',1),(47,39.4,'#a9a79d',-1)): car(soft,x,z,c,t)
    # Wooden poles and slack wires over the far pavement
    wood_='#7d6a57'; P=[]
    tops=[]
    for x in (-70,-20,16.5,66):
        P.append(tube([(x,0,47),(x,27,47)],[.42,.3],wood_,7)); P.append(box((x,24.8,47),(.35,.4,7),wood_,0)); tops.append(x)
    for a,b in zip(tops,tops[1:]):
        for dz in (-3,3): P.append(tube([(a+(b-a)*t,25-7*t*(1-t),47+dz) for t in np.linspace(0,1,7)],.055,'#3b3a3a',3))
    group(soft,P,'poles')
    P=[]
    for x,z in ((-28,26.8),(29.5,26.8)):
        P+=[box((x,1.7,z),(.35,3.4,.35),'#8a7762',0),box((x,3.75,z),(.85,.8,1.7),'#4b4f55',.12),box((x+.5,4.1,z-.2),(.06,.6,.2),'#a83b2e',0)]
    group(soft,P,'mailboxes')
    for i,(x,z,h,r) in enumerate([(-17.5,60,13,5.6),(16.5,62,13.5,5.9),(-56,44,12,5.6),(56,45,12.5,5.6),(-60,12,12.5,6),(62,14,12,5.8)]): tree(far,soft,x,z,h,r,i+71)
    for i,(x,z) in enumerate([(-51,-7),(-34,-7),(33,-0.5),(49,-0.5),(-43,49.2),(-25,49.2),(24.5,49.2),(41.5,49.2),(-11,54),(-6.5,54)]):
        soft.append(crown((x,1.05,z),(1.7,1.35,1.4),i+415,False,True))
