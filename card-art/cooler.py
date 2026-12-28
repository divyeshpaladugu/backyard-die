# The cooler your two stickers are stuck on. Same light and vinyl as the stickers.
import sys;sys.path.insert(0,'/tmp/m/r2')
from s3d import *
s=setup(1086,880,int(sys.argv[1]));c=s.camera;c.data.ortho_scale=6.1;c.location=(0,-9,1.3);c.rotation_euler=(math.radians(79.5),0,0)
B=vin('#12a39b',.4);W=vin('#d3d8e4',.45);K=mat('#1b1a26',.5);G=vin('#0c7f79',.45)
cube(B,(0,0,-.72),(5.3,2.5,3.42),.22);cube(G,(0,0,-2.4),(5.1,2.4,.2),.08)
cube(W,(0,0,1.18),(5.56,2.72,.5),.2);cube(W,(0,0,1.44),(4.7,2.0,.16),.07)
cube(W,(0,-1.42,.93),(.86,.16,.62),.07);cube(K,(0,-1.5,.78),(.5,.06,.1),.03)
for x in(-1,1):
    cyl(W,(x*2.74,0,.35),.26,.16,.04,(0,math.pi/2,0));tube([(x*2.84,-.0,.35),(x*2.9,-.25,.9),(x*2.86,-.2,1.6)],.075,G)
tube([(-2.86,-.2,1.6),(-2.6,-.2,1.78),(0,-.2,1.8),(2.6,-.2,1.78),(2.86,-.2,1.6)],.09,G)
s.render.filepath='/tmp/m/r2/s3d/cooler.png';bpy.ops.render.render(write_still=True)
