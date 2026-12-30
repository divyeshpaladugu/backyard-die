# python pano.py OUT.jpg [z] [x y z yaw pitch fov]: a quick full circle from either end of the table, straight from Blender
import sys
A=sys.argv[1:]; sys.argv=['look.py','--cpu']
from look import *
bpy.data.objects['ground'].hide_render=True; ground_preview(); stand_ins()
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o
sc.cycles.samples=24; sc.cycles.use_denoising=True
if len(A)<3:
    c.type='PANO'; c.panorama_type='EQUIRECTANGULAR'; c.latitude_min,c.latitude_max=-.5,.62
    o.location=(0,-float(A[1]),8); o.rotation_euler=(math.pi/2,0,0); sc.render.resolution_x,sc.render.resolution_y=2400,428
else:
    x,y,z,yaw,pit,f=map(float,A[1:7]); o.location=(x,-z,y); o.rotation_euler=(math.pi/2+math.radians(pit),0,-math.radians(yaw)); c.angle=math.radians(f); sc.render.resolution_x,sc.render.resolution_y=1100,700
sc.render.image_settings.file_format='JPEG'; sc.render.filepath=os.path.abspath(A[0]); bpy.ops.render.render(write_still=True)
