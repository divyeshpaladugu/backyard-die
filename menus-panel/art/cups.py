# custom cups: only the outside of the red cup's picture changes. Writes the game texture, the web texture and a button picture
import sys;sys.path.insert(0,'/tmp/m/r2')
from kit import *
import struct,numpy as np
from PIL import Image
A=Image.open('/mnt/project-files/arenas/table-cups-pots/3d/props.png').convert('RGB');BOX=(1030,1282,2042,1466);C=np.asarray(A.crop(BOX)).astype(np.float32)
h,w=C.shape[:2];red=(C[...,0]-C[...,1]>90)&(C[...,1]<120);print('outer',np.argwhere(red.mean(0)>.7)[[0,-1]].ravel(),h);X1=506
def rgb(h_):return np.array([int(h_[i:i+2],16) for i in(1,3,5)],np.float32)
lum=C@np.array([.3,.59,.11],np.float32);sh=np.clip(lum/np.median(lum[:,:X1]),.55,1.5);y,x=np.mgrid[0:h,0:w];u=x/X1
P={'blue':lambda:np.zeros((h,w,3),np.float32)+rgb('#1f5fd6'),'green':lambda:np.zeros((h,w,3),np.float32)+rgb('#1f9448'),
'stripes':lambda:np.where((((u*12)%1)<.5)[...,None],rgb('#dc2a1c'),rgb('#fffaf0')),
'picnic':lambda:np.choose(((np.floor(u*24)%2)+(np.floor(y/(X1/24))%2)).astype(int)[...,None],[rgb('#fffaf0'),rgb('#ee8f82'),rgb('#d3301f')]),
'gold':lambda:np.zeros((h,w,3),np.float32)+rgb('#ffbe1c')}
b=open('/mnt/project-files/arenas/table-cups-pots/3d/props.bytes','rb').read()
d=open('/tmp/m/r2/site/items/cup.bin','rb').read();n,i=struct.unpack('<II',d[:8]);V=np.frombuffer(d,'<f4',n*3,8).reshape(-1,3);UV=np.frombuffer(d,'<f4',n*2,8+n*24).reshape(-1,2);I=np.frombuffer(d,'<u2',i,8+n*32).reshape(-1,3)
import os;os.makedirs('/mnt/project-files/menus/unity/pictures/cups',exist_ok=True)
for k in ['red']+list(P):
    out=C.copy()
    if k!='red':
        q=P[k]()*sh[...,None];m=np.zeros((h,w),bool);m[:,:X1+1]=True;m[int(h*.70):,int(w*.70):int(w*.83)]=True;s2=sh.copy();q[int(h*.70):,int(w*.70):]=({'blue':rgb('#1f5fd6'),'green':rgb('#1f9448'),'stripes':rgb('#fffaf0'),'picnic':rgb('#fffaf0'),'gold':rgb('#f2b41f')}[k])*.95;m&=(C[...,2]<120)|(x<=X1);m&=~((C[...,0]<175)&(C[...,1]>95)&(x>X1));out[m]=q[m]
    t=Image.fromarray(out.clip(0,255).astype(np.uint8));t.save(f'/mnt/project-files/menus/unity/pictures/cups/cup-{k}.png')
    if k!='red':t.resize((512,93)).save(f'/tmp/m/r2/site/items/cup-{k}.jpg',quality=90)
    t.save('/tmp/cupt.png');s=reset();s.render.resolution_x=s.render.resolution_y=360;s.cycles.samples=48
    e=bpy.data.meshes.new('c');e.from_pydata([(p[0],-p[2],p[1]) for p in V.tolist()],[],I.tolist());L=e.uv_layers.new();ix=np.empty(len(e.loops),int);e.loops.foreach_get('vertex_index',ix);L.data.foreach_set('uv',UV[ix].astype('f4').ravel());o=bpy.data.objects.new('c',e);s.collection.objects.link(o);[setattr(p,'use_smooth',True) for p in e.polygons];o.scale=(3.5,)*3;o.location=(0,0,-1.12)
    ma=mat('#ffffff',.25 if k=='gold' else .4,0,coat=.9 if k=='gold' else .3);tt=ma.node_tree.nodes.new('ShaderNodeTexImage');tt.image=bpy.data.images.load('/tmp/cupt.png',check_existing=False);ma.node_tree.links.new(tt.outputs[0],next(z for z in ma.node_tree.nodes if z.type=='BSDF_PRINCIPLED').inputs['Base Color']);e.materials.append(ma)
    shot('cup-'+k,s);a=Image.open(f'/tmp/m/r2/it/cup-{k}.png');a=a.crop(a.getchannel('A').point(lambda v:255*(v>12)).getbbox());a.thumbnail((240,240));a.save(f'/tmp/m/r2/site/it/cup-{k}.webp',quality=88)
