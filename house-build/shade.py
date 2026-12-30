# the shadow each seat throws on the furniture behind it: the same light, everything plain gray, with and without a body there
# python house.py living|movie|yard 40 48 shade
import json
s.render.use_border=False;s.cycles.use_denoising=True;s.view_settings.view_transform='Raw';s.view_settings.exposure=-1.6;s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16'
gray=mat('#bdbdbd',.95);PPL=json.load(open('/tmp/h/people.json'));PX_=39.0;K_=25/39
for o in s.collection.objects:
    if o.type=='LIGHT':
        if o.data.type=='POINT':o.data.energy*=.35
        continue
    if o.type in('MESH','CURVE'):o.data.materials.clear();o.data.materials.append(gray)
def body(pose,x,sy,y,z=None):
    p=PPL[pose];v=np.array(p["p"]).reshape(-1,3)*K_/255
    if z is None:z=(sy/PX_-SH-y*SN)/C
    d=bpy.data.meshes.new('b');d.from_pydata([(a[0]+x/PX_,-a[2]+y,a[1]+z) for a in v.tolist()],[],np.array(p['i']).reshape(-1,3).tolist());o=bpy.data.objects.new('b',d);s.collection.objects.link(o);d.materials.append(gray);o.visible_camera=False;o.visible_diffuse=True;return o
def go(n):
    s.render.filepath=f'/tmp/h/shade/{n}.png';bpy.ops.render.render(write_still=True)
import os;os.makedirs('/tmp/h/shade',exist_ok=True)
go(NAME+'-0')
if NAME=='yard':S_=[('sit',-140,218,5.25),('sit',-60,152,3.15),('sitphone',0,152,3.15),('sitphone',60,152,3.15),('sitphone',140,218,5.25),('toss',-124,60,-2.5),('ready',124,60,-2.5),('ready',-162,82,-.6),('stand',162,82,-.6)]
else:S_=[('sit',-143,24,.15),('sit',-71,46,1.95),('sitphone',0,46,1.95),('sitphone',71,46,1.95),('sitphone',143,24,.15)]
for i,(p,x,sy,y) in enumerate(S_):
    if len(sys.argv)>5 and str(i+1) not in sys.argv[5]:continue
    b=body(p,x,sy,y);go(f'{NAME}-{i+1}');bpy.data.objects.remove(b)
