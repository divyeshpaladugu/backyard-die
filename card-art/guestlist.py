# "Guest List" banner: a velvet rope at the door. Modelled, not a picture. Focus sits in the right third, the name plate covers the rest.
import sys;sys.path.insert(0,'/tmp/m/r2')
from s3d import *
W,H=int(sys.argv[1]),int(sys.argv[1])*151//550
s=setup(W,H,int(sys.argv[2]));s.render.film_transparent=False
c=s.camera;c.data.ortho_scale=11;c.location=(0,-12,.9);c.rotation_euler=(math.radians(86),0,0)
for o in[o for o in bpy.data.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
def area(l,e,z,col=(1,1,1),t=(2,0,0)):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=z;d.color=col;o=bpy.data.objects.new('l',d);s.collection.objects.link(o);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
area((-3,-6,6),760,2,(1,.9,.78));area((8,-4,3),260,1.5,(1,.85,.9))
def velvet(col,sheen):
    m=mat(col,.75);b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Sheen Weight'].default_value=.45;b.inputs['Sheen Roughness'].default_value=.35;b.inputs['Sheen Tint'].default_value=hexc(sheen);return m
q=random.Random(3);P=[(q.uniform(.7,1.6),q.uniform(0,6.3),q.uniform(.5,1)) for _ in range(5)]
v=[];f=[];n=700;K=14
for j in range(K+1):
    z=-2.4+4.8*j/K
    for i in range(n+1):
        x=-6.5+13*i/n;y=sum(a*math.sin(x*w*2.6+p+.05*z*w) for w,p,a in P);y=.95*math.tanh(y*.9)-.25*abs(math.sin(x*1.7+.4+.03*z))
        v.append((x,1.7+y,z))
for j in range(K):
    for i in range(n):a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
mesh(v,f,velvet('#43106a','#8a45c4'),0,True)
g=mat('#f0b429',.16,1);r=velvet('#b80d18','#ff5a4a')
def post(x):
    cyl(g,(x,-.3,-1.3),.13,3,.01);lathe2([(0,-.08),(.3,-.08),(.34,-.02),(.34,.1),(.28,.16),(.17,.22),(.17,.34),(.22,.38),(.17,.42),(0,.42)],g,(x,-.3,.28));ball(g,(x,-.3,1.0),.36)
def rope(a,b,sag,N=60):
    A,B=Vector(a),Vector(b);C=[]
    for i in range(N+1):t=i/N;p=A.lerp(B,t);C.append(Vector((p.x,p.y,p.z-sag*(1-(2*t-1)**2))))
    for k in range(3): # three strands, twisted
        pts=[]
        for i,p in enumerate(C):
            d=(C[min(N,i+1)]-C[max(0,i-1)]).normalized();u=Vector((0,-1,0));w=d.cross(u);an=i/N*(B-A).length*1.55+k*math.tau/3;pts.append(p+(u*math.cos(an)+w*math.sin(an))*.125)
        tube(pts,.155,r,res=8)
    for e,o in((C[0],C[4]),(C[-1],C[-5])):
        d=(o-e).normalized();L=(o-e).length;cyl(g,e+d*.1,.3,.5,.05,d.to_track_quat('Z','Y').to_euler());
for x in(-2.6,3.95):post(x)
rope((-2.35,-.42,.42),(3.7,-.42,.42),1.25);rope((4.2,-.42,.42),(8.6,-.42,.42),1.15)
next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND').inputs[1].default_value=.22
s.render.filepath='/tmp/m/r2/s3d/guest.png';bpy.ops.render.render(write_still=True)
