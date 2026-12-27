# Draws the model from six angles that no picture was taken from. Patches, doubled features and seams show up here first.
import bpy,numpy as np,json,math,cv2
from PIL import Image
V=json.load(open('../views.json'));bpy.ops.wm.open_mainfile(filepath=__import__('os').path.abspath('guy.blend'));sc=bpy.context.scene;o=[q for q in bpy.data.objects if q.type=='MESH'][0]
t=bpy.data.materials.new('t');t.use_nodes=True;N=t.node_tree;im=N.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(__import__('os').path.abspath('tex.png'));e=N.nodes.new('ShaderNodeEmission');N.links.new(im.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],[n for n in N.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs[0]);o.data.materials.clear();o.data.materials.append(t)
sc.view_settings.view_transform='Standard';sc.render.film_transparent=True;sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.use_denoising=False;sc.cycles.max_bounces=0
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.clip_end=9000;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
def shot(yaw,w,h,cx,name,pitch=0):
    # cx: the picture column where the middle of the body sits
    sc.render.resolution_x=w;sc.render.resolution_y=h;cam.ortho_scale=max(w,h);a=math.radians(yaw);u=w/2-cx;z=V['ground']-h/2
    co.location=(3000*math.sin(a)+u*math.cos(a),-3000*math.cos(a)+u*math.sin(a),z);co.rotation_euler=(math.pi/2,0,a);sc.render.filepath=__import__('os').path.abspath(name);bpy.ops.render.render(write_still=True);return np.array(Image.open(name))
def score(a,b,top):
    A=a[...,3]>128;B=b[...,3]>128;r={}
    for n,s in(('body',slice(None)),('head',slice(0,top))):
        x,y=A[s],B[s];both=x&y;la=cv2.cvtColor(cv2.GaussianBlur(a[s][...,:3],(0,0),1.5).astype('f4')/255,cv2.COLOR_RGB2LAB);lb=cv2.cvtColor(cv2.GaussianBlur(b[s][...,:3],(0,0),1.5).astype('f4')/255,cv2.COLOR_RGB2LAB)
        r[n+'_outline']=round(float(both.sum()/(x|y).sum()),3);r[n+'_colour_off']=round(float(np.linalg.norm(la-lb,axis=2)[both].mean()),1)
        # detail: do the lines and shapes fall in the same places?
        g=[cv2.GaussianBlur(q[s][...,:3],(0,0),1).astype('f4').mean(2) for q in(a,b)];m=[cv2.GaussianBlur(q,(0,0),5) for q in g];sg=[cv2.GaussianBlur(q*q,(0,0),5)-w*w for q,w in zip(g,m)];cv=cv2.GaussianBlur(g[0]*g[1],(0,0),5)-m[0]*m[1]
        r[n+'_detail']=round(float((((2*m[0]*m[1]+6.5)*(2*cv+58.5))/((m[0]**2+m[1]**2+6.5)*(sg[0]+sg[1]+58.5)))[both].mean()),3)
    return r
w,h=680,990;c=340;y0=20;H=Image.new('RGB',(2400,1500),(205,208,212))
for i,y in enumerate((-50,-26,13,26,45,65)):
    p=Image.fromarray(shot(y,w,h,c,'r_look.png'));q=p.crop((200,y0,480,y0+280)).resize((400,400),Image.LANCZOS);H.paste(q,(i*400,0),q);q=p.resize((720,1048),Image.LANCZOS).crop((160,0,560,1048));H.paste(q,(i*400,420),q)
H.save('angles.jpg',quality=92)
