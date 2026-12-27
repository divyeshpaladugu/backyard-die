# Renders the model from the same four angles as the picture and scores how close it is. Writes compare.jpg, faces.jpg, scores.json.
# front, side and back were used to paint the model, so their colour scores flatter it. "three" (three-quarter) was never used: it is the honest test.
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
S={};rows=[];top=V.get('head_bottom',262)
for v in('front','three','side','back'):
    a=np.array(Image.open(v+'.png'));h,w=a.shape[:2]
    if v=='three':
        xs=np.where(a[...,3]>128)[1];best=None
        for yaw in V.get('three_yaws',[8,14,20,26,32]):
            for cx in V.get('three_cx',range(int((xs.min()+xs.max())/2)-24,int((xs.min()+xs.max())/2)+25,12)):
                sc.cycles.samples=1;b=shot(yaw,w,h,cx,'r_three.png');q=((a[...,3]>128)&(b[...,3]>128)).sum()/((a[...,3]>128)|(b[...,3]>128)).sum()
                if best is None or q>best[0]:best=(q,yaw,cx)
        sc.cycles.samples=4;b=shot(best[1],w,h,best[2],'r_three.png');print('three-quarter view matched at',best[1],'degrees')
    else:b=shot(dict(front=0,side=90,back=180)[v],w,h,dict(front=V['cx_front'],side=V['z0_side'],back=V['cx_back'])[v],f'r_{v}.png')
    S[v]=score(a,b,top);rows.append((a,b));print(v,S[v])
json.dump(S,open('scores.json','w'),indent=1)
def flat(q):p=Image.fromarray(q);z=Image.new('RGB',p.size,(205,208,212));z.paste(p,(0,0),p);return z
W=sum(a.shape[1] for a,_ in rows);hh=rows[0][0].shape[0];C=Image.new('RGB',(W,hh*2+10),'white');Fc=Image.new('RGB',(4*560,1130),'white');x=0
for i,(a,b) in enumerate(rows):
    for j,q in enumerate((a,b)):
        p=flat(q);C.paste(p,(x,j*(hh+10)));m=np.where(q[:top,:,3]>128)[1] if j==0 else m;c=int((m.min()+m.max())/2) if j==0 else c;Fc.paste(flat(np.pad(q,((0,0),(140,140),(0,0)))).crop((c,10,c+280,290)).resize((560,560),Image.LANCZOS),(i*560,j*570))
    x+=a.shape[1]
C.save('compare.jpg',quality=92);Fc.save('faces.jpg',quality=93)
