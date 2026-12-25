# Bake the light into the yard and pack it for the game. python bake.py hard|soft|ground|tile , then python bake.py pack
import sys, os, json, struct
MODE = sys.argv[1]
import numpy as np
from PIL import Image
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../cache/'); GAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../yard/')
srgb = lambda x: np.where(x <= .0031308, x*12.92, 1.055*np.power(np.clip(x, 1e-9, None), 1/2.4)-.055)
if MODE == 'tile':                                    # soft hand-worked surface: R grass, G dirt. Repeats every 6 feet
    N = 512; r = np.random.default_rng(3); yy, xx = np.mgrid[0:N, 0:N]; A = []
    def dabs(n, a, b, ang, amp):
        t = np.zeros((N, N))
        for _ in range(n):
            cx, cy = r.uniform(0, N, 2); th = r.uniform(*ang); w = r.uniform(.7, 1.3); dx = (xx-cx+N/2) % N-N/2; dy = (yy-cy+N/2) % N-N/2
            u, v = dx*np.cos(th)+dy*np.sin(th), -dx*np.sin(th)+dy*np.cos(th); q = (u/(a*w))**2+(v/(b*w))**2; t += amp*r.uniform(-1, 1)*np.exp(-q*1.3)*(1+.7*np.tanh(v/b))
        return t
    A.append(dabs(420, 17, 7, (.9, 2.2), .16)+dabs(60, 70, 50, (0, 3), .1)); A.append(dabs(170, 11, 8, (0, 3.1), .1)+dabs(60, 60, 26, (-.4, .4), .09)+dabs(90, 4.5, 3.8, (0, 3), .3))
    im = np.stack([np.clip(.5+a, 0, 1) for a in A]+[np.zeros((N, N))+.5], -1); Image.fromarray((im*255).astype('u1')).save(OUT+'tile.png'); sys.exit()
if MODE != 'pack':
    sys.argv = ['look.py', *sys.argv[2:]]
    from look import *
    sc.cycles.use_denoising = False; bk = sc.render.bake; bk.margin = 5; bk.use_clear = True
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
    gp.data.materials.clear(); g2 = bpy.data.materials['clay'].copy(); g2.node_tree.nodes.active = None; gp.data.materials.append(g2)
    bake(o, 160); Image.fromarray((np.clip(srgb(pix(img)), 0, 1)*255+.5).astype('u1')).save(OUT+'hard.png')
    T, lv, P = corners(o); uv = np.empty(len(lv)*2, 'f'); o.data.uv_layers[0].data.foreach_get('uv', uv); np.savez(OUT+'hard.npz', p=P[lv[T]], uv=uv.reshape(-1, 2)[T])
if MODE == 'soft':
    ground_preview(); bpy.data.objects['ground'].hide_render = True; bk.target = 'VERTEX_COLORS'
    for k in ('SOFT', 'FAR', 'TUFT'):
        o = join(of(k), k); a = o.data.color_attributes.new('bk', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = a
        bake(o, 200, target='VERTEX_COLORS'); c = np.empty(len(a.data)*4, 'f'); o.data.color_attributes['bk'].data.foreach_get('color', c); T, lv, P = corners(o); np.savez(OUT+k+'.npz', p=P, c=c.reshape(-1, 4)[:, :3], i=lv[T]); print(k, len(P), len(T)//3)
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
    D = np.array([[dirt(X0-.5+(i+.5)/S*(X1-X0+1), Z0-.5+(j+.5)/S*(Z1-Z0+1)) for i in range(S)] for j in range(S)])
    Image.fromarray((np.clip(np.stack([sv, av, D], -1), 0, 1)*255).astype('u1')).save(OUT+'ground.png')
    json.dump({'sun': [SUNCOL[i]*SUNPOW for i in range(3)], 'dir': list(SUN), 'sky': top.tolist(), 'direct': np.percentile(a, 97, axis=(0, 1)).tolist(), 'grass': lin(GRASS).tolist(), 'dirt': lin(DIRT).tolist(), 'box': [X0-.5, Z0-.5, X1-X0+1, Z1-Z0+1]}, open(OUT+'light.json', 'w')); print(open(OUT+'light.json').read())
if MODE == 'pack':
    os.makedirs(GAME, exist_ok=True); H = json.load(open(OUT+'light.json')); blob = []; off = 0
    def put(a):
        global off
        b = a.tobytes(); b += b'\0'*(-len(b) % 4); blob.append(b); o = off; off += len(b); return o
    q16 = lambda p: np.round(np.clip(p, -127.9, 127.9)*256).astype('<i2')
    h = np.load(OUT+'hard.npz'); a = np.concatenate([q16(h['p']).view('<u2'), np.round(np.stack([h['uv'][:, 0], h['uv'][:, 1]], -1)*65535).astype('<u2')], 1); u, inv = np.unique(a, axis=0, return_inverse=True); inv = inv.ravel()
    H['hard'] = {'n': len(u), 'i': len(inv), 'p': put(np.ascontiguousarray(u[:, :3])), 'u': put(np.ascontiguousarray(u[:, 3:])), 'x': put(inv.astype('<u2' if len(u) < 65536 else '<u4')), 'w': len(u) >= 65536}
    E = np.array(H['direct'])+np.array(H['sky']); P, C, I, n = [], [], [], 0
    for k in ('FAR', 'SOFT'):
        d = np.load(OUT+k+'.npz'); p, c = d['p'], d['c'].astype('f8')
        if k == 'FAR': t = np.clip((np.hypot(p[:, 0], p[:, 2]+8)-16)/75, 0, .5)[:, None]; c = c*(1-t)+np.array([.86, .72, .47])*t   # evening haze
        P.append(p); C.append(c); I.append(d['i']+n); n += len(p)
    enc = lambda c: np.concatenate([np.round(np.clip(srgb(c), 0, 1)*255), np.zeros((len(c), 1))], 1).astype('u1')
    def mesh(P, C, I): return {'n': len(P), 'i': len(I), 'p': put(q16(P)), 'c': put(enc(C)), 'x': put(I.astype('<u2' if len(P) < 65536 else '<u4')), 'w': len(P) >= 65536}
    H['soft'] = mesh(np.concatenate(P), np.concatenate(C), np.concatenate(I)); d = np.load(OUT+'TUFT.npz'); H['tuft'] = mesh(d['p'], d['c']/E, d['i'])
    j = json.dumps(H).encode(); j += b' '*(-(len(j)+4) % 4); open(GAME+'yard.bin', 'wb').write(struct.pack('<I', len(j))+j+b''.join(blob))
    Image.open(OUT+'hard.png').save(GAME+'things.webp', quality=88, method=6); Image.open(OUT+'ground.png').save(GAME+'ground.webp', quality=92, method=6); Image.open(OUT+'tile.png').save(GAME+'tile.webp', quality=90, method=6)
    for f in sorted(os.listdir(GAME)): print(f, os.path.getsize(GAME+f)//1024, 'KB')
    print({k: H[k]['i']//3 for k in ('hard', 'soft', 'tuft')})
