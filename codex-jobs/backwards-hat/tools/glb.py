import os
P=os.path.abspath
import bpy,numpy as np,json,struct
bpy.ops.wm.open_mainfile(filepath=P('guy.blend'));o=[q for q in bpy.data.objects if q.type=='MESH'][0]
b=open(P('model.bin'),'rb').read();n=struct.unpack('<I',b[:4])[0];H=json.loads(b[4:4+n]);W=np.load(P('rig.npz'))['W'];K=512.
co=np.empty(len(o.data.vertices)*3,'f4');o.data.vertices.foreach_get('co',co);o.data.vertices.foreach_set('co',co/K);o.data.update()
t=bpy.data.materials.new('guy');t.use_nodes=True;N=t.node_tree;p=N.nodes.get('Principled BSDF');p.inputs['Roughness'].default_value=.8;im=N.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(P('model-red.jpg'));N.links.new(im.outputs[0],p.inputs['Base Color']);o.data.materials.clear();o.data.materials.append(t);o.name='guy'
a=bpy.data.armatures.new('rig');r=bpy.data.objects.new('rig',a);bpy.context.scene.collection.objects.link(r);bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=r;r.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
par=dict(hips='root',spine='hips',chest='spine',neck='chest',head='neck');par.update({x+s:y+('' if y in('chest','hips') else s) for s in('.L','.R') for x,y in(('upperarm','chest'),('forearm','upperarm'),('hand','forearm'),('thigh','hips'),('shin','thigh'),('foot','shin'))})
for k in H['bones']:
    e=a.edit_bones.new(k);h,tl=H['rest'][k];e.head=(h[0],-h[2],h[1]);e.tail=(tl[0],-tl[2],tl[1])
    if k in par:e.parent=a.edit_bones[par[k]]
bpy.ops.object.mode_set(mode='OBJECT')
for i,k in enumerate(H['bones']):
    g=o.vertex_groups.new(name=k)
    for v in np.where(W[:,i]>.004)[0]:g.add([int(v)],float(W[v,i]),'REPLACE')
o.parent=r;m=o.modifiers.new('a','ARMATURE');m.object=r
bpy.ops.export_scene.gltf(filepath=P('model.glb'),export_format='GLB',export_image_format='JPEG',export_skins=True)
