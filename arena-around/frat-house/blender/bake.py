# Bake the light into the yard and pack it for the game. python bake.py hard|soft|ground|tile , then python bake.py pack
import sys, os, json, struct, shutil
MODE = sys.argv[1]
import numpy as np
from PIL import Image
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../cache/'); GAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../yard/')
srgb = lambda x: np.where(x <= .0031308, x*12.92, 1.055*np.power(np.clip(x, 1e-9, None), 1/2.4)-.055)
if MODE == 'tile':
    import turf
    turf.tile()
    sys.exit()
if MODE != 'pack':
    sys.argv = ['look.py', *sys.argv[2:]]
    from look import *
    sc.cycles.use_denoising = False; bk = sc.render.bake; bk.margin = 5; bk.margin_type = 'EXTEND'; bk.use_clear = True
    def bake(o, n, **k):
        sc.cycles.samples = n; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type=k.pop('type', 'COMBINED'), **k)
    def node_image(img, m):
        n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = img; m.node_tree.nodes.active = n
    pix = lambda i: np.array(i.pixels[:], 'f').reshape(i.size[1], i.size[0], 4)[::-1, :, :3]
def corners(o):                                       # split triangles into unique vertices
    me = o.data; me.calc_loop_triangles(); T = np.empty(len(me.loop_triangles)*3, 'i'); me.loop_triangles.foreach_get('loops', T)
    lv = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', lv); P = np.empty(len(me.vertices)*3, 'f'); me.vertices.foreach_get('co', P); return T, lv, P.reshape(-1, 3)
if MODE == 'hard':
    gp = ground_preview(); bpy.data.objects['ground'].hide_render = True; objs = of('HARD'); S = 2048
    # Blender's Generated coordinates follow the bounds of the joined
    # mesh. Preserve the concrete's own frame across the atlas join.
    walk=bpy.data.objects['walk']
    pts=np.array([v.co[:] for v in walk.data.vertices],dtype='f')
    frame=walk.data.attributes.new('walk_frame','FLOAT_VECTOR','POINT')
    frame.data.foreach_set('vector',((pts-pts.min(0))/np.maximum(np.ptp(pts,axis=0),1e-6)).ravel())
    nt=walk.data.materials[0].node_tree
    coords=nt.nodes.new('ShaderNodeAttribute')
    coords.attribute_name='walk_frame'
    for link in list(nt.links):
        if link.from_node.type=='TEX_COORD' and link.from_socket.name=='Generated':
            nt.links.new(coords.outputs['Vector'],link.to_socket)
    for o in objs:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
        o.data.uv_layers.new(name='uv'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.1, island_margin=0, scale_to_bounds=False, correct_aspect=False); bpy.ops.object.mode_set(mode='OBJECT')
        me = o.data; uv = np.empty(len(me.loops)*2, 'f'); me.uv_layers[0].data.foreach_get('uv', uv); q = uv.reshape(-1, 2)
        a3 = sum(p.area for p in me.polygons); a2 = 0
        for p in me.polygons: v = q[list(p.loop_indices)]; a2 += abs(np.dot(v[:, 0], np.roll(v[:, 1], 1))-np.dot(v[:, 1], np.roll(v[:, 0], 1)))/2
        me.uv_layers[0].data.foreach_set('uv', (q*np.sqrt(a3/a2)*o['dens']*.01).ravel())
    o = join(objs, 'hard'); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, scale=True, margin_method='FRACTION', margin=.0012, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
    img = bpy.data.images.new('hard', S, S, float_buffer=True); 
    for m in o.data.materials: node_image(img, m)
    bake(o, 160); Image.fromarray((np.clip(srgb(pix(img)), 0, 1)*255+.5).astype('u1')).save(OUT+'hard.png')
    T, lv, P = corners(o); uv = np.empty(len(lv)*2, 'f'); o.data.uv_layers[0].data.foreach_get('uv', uv); np.savez(OUT+'hard.npz', p=P[lv[T]], uv=uv.reshape(-1, 2)[T])
if MODE == 'soft':
    # Each leaf card has four independent vertices. Preserve its painted light and UVs.
    cards, = of('LEAF')
    T, lv, P = corners(cards)
    uv = np.zeros((len(P),2),'f')
    uv[lv] = np.array([l.uv[:] for l in cards.data.uv_layers['uv'].data])
    light = np.empty((len(P),4),'f')
    cards.data.color_attributes['light'].data.foreach_get('color', light.ravel())
    np.savez(OUT+'leaf.npz',p=P,c=light[:,:3],uv=uv,i=lv[T])
    ground_preview(); bpy.data.objects['ground'].hide_render = True; bk.target = 'VERTEX_COLORS'
    for k in ('SOFT', 'FAR', 'TUFT'):
        parts = of(k)
        o = join(parts,k) if len(parts)>1 else parts[0]
        a = o.data.color_attributes.new('bk','FLOAT_COLOR','POINT')
        o.data.color_attributes.active_color = a
        bake(o, 256, target='VERTEX_COLORS')
        c = np.empty((len(a.data),4),'f')
        o.data.color_attributes['bk'].data.foreach_get('color',c.ravel())
        albedo = np.empty_like(c)
        o.data.color_attributes['alb'].data.foreach_get('color',albedo.ravel())
        # Vertices buried inside the collar, flower heads and branch forks
        # sample no sky. Keep that zero from interpolating onto exposed faces.
        rgb = np.maximum(c[:,:3],albedo[:,:3]*np.array([.075,.067,.055]))
        # Trim on the neighbors' houses has long faces with buried ends. Hold those at open shade.
        Q = np.array([v.co[:] for v in o.data.vertices]); out = (abs(Q[:,0])>27)|(Q[:,2]>42)
        rgb[out] = np.maximum(rgb[out],albedo[out,:3]*np.array([.20,.25,.30]))
        if k=='TUFT':
            # A blade has two faces. Remove outliers from grazing rays.
            rgb = np.minimum(rgb,albedo[:,:3]*np.array([1.34,1.11,.90]))
        T, lv, P = corners(o)
        np.savez(OUT+k+'.npz',p=P,c=rgb,i=lv[T])
        print(k,len(P),len(T)//3,'unlit',sum(rgb.max(1)==0))
if MODE == 'ground':
    g = bpy.data.objects['ground']; me = g.data; uv = me.uv_layers.new(name='uv')
    for l in me.loops: v = me.vertices[l.vertex_index].co; uv.data[l.index].uv = ((v.x-(X0-.5))/(X1-X0+1), (v.z-(Z0-.5))/(Z1-Z0+1))
    m = bpy.data.materials.new('white'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.3, .3, .3, 1); b.inputs['Specular IOR Level'].default_value = 0; me.materials.clear(); me.materials.append(m)
    S = 1024; img = bpy.data.images.new('g', S, S, float_buffer=True); node_image(img, m); world = sc.world.node_tree.nodes['Background'].inputs[1]
    for o in bpy.data.objects:
        if o.get('kind') == 'TUFT': o.visible_shadow = True
    world.default_value = 0; bake(g, 64, type='DIFFUSE', pass_filter={'DIRECT'}); a = pix(img)[::-1]
    world.default_value = SKY; sun.hide_render = True; stand_ins(); bake(g, 160, type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); w = pix(img)[::-1]
    sv = a[..., 0]/np.percentile(a[..., 0], 97); top = np.percentile(w, 99, axis=(0, 1)); av = w.mean(-1)/top.mean()
    D = np.array(Image.open(OUT+'wear.png'))/255
    Image.fromarray((np.clip(np.stack([sv, av, D], -1), 0, 1)*255).astype('u1')).save(OUT+'ground.png')
    json.dump({'sun': [SUNCOL[i]*SUNPOW for i in range(3)], 'dir': list(SUN), 'sky': top.tolist(), 'direct': np.percentile(a, 97, axis=(0, 1)).tolist(), 'grass': list(GRASS), 'dirt': lin(DIRT).tolist(), 'box': [X0-.5, Z0-.5, X1-X0+1, Z1-Z0+1]}, open(OUT+'light.json', 'w')); print(open(OUT+'light.json').read())
if MODE == 'pack':
    os.makedirs(GAME, exist_ok=True); H = json.load(open(OUT+'light.json')); blob = []; off = 0
    from turf import GRASS
    H['grass']=list(GRASS)
    def put(a):
        global off
        b = a.tobytes(); b += b'\0'*(-len(b) % 4); blob.append(b); o = off; off += len(b); return o
    # Drop every solid face that no camera position in the game can see. The camera stays inside
    # x -12.5 to 12.5, y 7 to 10, z -5.8 to 18.5; the box here is wider. Baking still used the full shapes.
    import itertools
    EYES = np.array(list(itertools.product((-14,14),(4,13),(-8,20.5))),'f')
    def seen(t):
        n = np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
        return np.einsum('ij,ikj->ik',n,EYES[None]-t[:,:1]).max(1) > 0
    q16 = lambda p: np.round(np.clip(p, -127.9, 127.9)*256).astype('<i2')
    h = np.load(OUT+'hard.npz'); a = np.concatenate([q16(h['p']).view('<u2'), np.round(np.stack([h['uv'][:, 0], h['uv'][:, 1]], -1)*65535).astype('<u2')], 1); u, inv = np.unique(a, axis=0, return_inverse=True); inv = inv.ravel()
    inv = inv.reshape(-1,3)[seen(h['p'].reshape(-1,3,3))].ravel()
    used, inv = np.unique(inv,return_inverse=True); inv = inv.ravel(); u = u[used]
    H['hard'] = {'n': len(u), 'i': len(inv), 'p': put(np.ascontiguousarray(u[:, :3])), 'u': put(np.ascontiguousarray(u[:, 3:])), 'x': put(inv.astype('<u2' if len(u) < 65536 else '<u4')), 'w': len(u) >= 65536}
    E = np.array(H['direct'])+np.array(H['sky']); P, C, I, n = [], [], [], 0
    for k in ('FAR', 'SOFT'):
        d = np.load(OUT+k+'.npz'); p, c = d['p'], d['c'].astype('f8')
        if k == 'FAR':
            # Keep bark and the inner tree line dark beneath the leaf cards.
            t = np.clip((np.hypot(p[:,0],p[:,2]+8)-20)/460,0,.065)[:,None]
            c = c*(1-t)+np.array([.132,.157,.106])*t
        if k == 'SOFT':
            # Large verge faces touch the pavement at their corners. Avoid
            # extending its deep contact shadows across the distant lawns.
            verge=(abs(p[:,1]+.017)<.0001)&(abs(p[:,0])>17)
            c[verge]=np.maximum(c[verge],[.125,.157,.059])
        i = d['i'].reshape(-1,3); i = i[seen(p[i])].ravel()
        used, i = np.unique(i,return_inverse=True); p, c, i = p[used], c[used], i.ravel()
        P.append(p); C.append(c); I.append(i+n); n += len(p)
    enc = lambda c: np.concatenate([np.round(np.clip(srgb(c), 0, 1)*255), np.zeros((len(c), 1))], 1).astype('u1')
    def mesh(P, C, I): return {'n': len(P), 'i': len(I), 'p': put(q16(P)), 'c': put(enc(C)), 'x': put(I.astype('<u2' if len(P) < 65536 else '<u4')), 'w': len(P) >= 65536}
    H['soft'] = mesh(np.concatenate(P), np.concatenate(C), np.concatenate(I))
    # Both windings of a blade have the same upward normal in the game.
    # Share their vertices and average the two sides' irradiance.
    d = np.load(OUT+'TUFT.npz')
    tips, reverse = np.unique(d['p'],axis=0,return_inverse=True)
    reverse = reverse.ravel()
    colors = np.zeros_like(tips)
    np.add.at(colors,reverse,d['c'])
    colors /= np.bincount(reverse)[:,None]
    H['tuft'] = mesh(tips,colors/E,reverse[d['i']])
    d = np.load(OUT+'leaf.npz')
    # Leaf cards that hang within 1.3 ft of the camera's own space are left out.
    t = d['p'][d['i'].reshape(-1,3)]
    gap = np.maximum(np.maximum([-12.5,7,-5.8]-t.max(1),t.min(1)-[12.5,10,18.5]),0)
    near = (np.linalg.norm(gap,axis=1)<1.3).reshape(-1,2).any(1).repeat(2); print('leaf faces cut near the camera',near.sum())
    used, i = np.unique(d['i'].reshape(-1,3)[~near],return_inverse=True)
    d = {'p': d['p'][used], 'c': d['c'][used], 'uv': d['uv'][used], 'i': i.ravel()}
    H['leaf'] = mesh(d['p'],d['c'],d['i'])
    H['leaf']['u'] = put(np.round(d['uv']*65535).astype('<u2'))
    Image.open(OUT+'leaf.png').save(GAME+'leaf.webp',quality=88,method=6,exact=True)
    j = json.dumps(H).encode(); j += b' '*(-(len(j)+4) % 4); open(GAME+'yard.bin', 'wb').write(struct.pack('<I', len(j))+j+b''.join(blob))
    from finish import finish_hard
    finish_hard(h,OUT)
    Image.open(OUT+'things.png').save(GAME+'things.webp',quality=88,method=6)
    # Keep independent data channels exact. Chroma subsampling smears the grass.
    for name in ('ground','tile'):
        Image.open(OUT+name+'.png').save(GAME+name+'.webp',lossless=True,quality=92,method=5)
    for name in ('things','ground','tile','leaf'):
        shutil.copyfile(OUT+name+'.png',GAME+name+'.png')
    for f in sorted(os.listdir(GAME)): print(f,os.path.getsize(GAME+f),'bytes')
    size = sum(os.path.getsize(GAME+f) for f in ['yard.bin','things.webp','leaf.webp','ground.webp','tile.webp'])
    print('Phone payload',size,'bytes')
    if size>6000000: raise ValueError('Phone payload exceeds budget')
    count = {k: H[k]['i']//3 for k in ('hard', 'soft', 'tuft', 'leaf')}; print(count, sum(count.values())+2)
    assert sum(count.values())+2 <= 105000
