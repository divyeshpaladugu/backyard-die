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
    T, lv, P = corners(o); uv = np.empty(len(lv)*2, 'f'); o.data.uv_layers[0].data.foreach_get('uv', uv); points=[P[lv[T]]]
    coords=[uv.reshape(-1,2)[T]]
    np.savez(OUT+'hard.npz',p=np.concatenate(points),uv=np.concatenate(coords))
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
        if not parts:
            np.savez(OUT+k+'.npz',p=np.empty((0,3),'f'),c=np.empty((0,3),'f'),i=np.empty(0,'i'))
            continue
        o = join(parts,k) if len(parts)>1 else parts[0]
        if k=='FAR':
            # Horizon objects already have atmospheric perspective painted in.
            T,lv,P=corners(o)
            c=np.empty((len(P),4),'f')
            o.data.color_attributes['alb'].data.foreach_get('color',c.ravel())
            np.savez(OUT+k+'.npz',p=P,c=c[:,:3],i=lv[T])
            continue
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
    # The table and players get the full exported sun. Measure a clean
    # 4 x 2 ft patch centered on the origin, before the table is added.
    # The upper tail across the full lawn includes secondary local light
    # at the perimeter, which must not brighten the whole play area.
    x=(np.arange(S)+.5)*(X1-X0+1)/S+X0-.5
    z=(np.arange(S)+.5)*(Z1-Z0+1)/S+Z0-.5
    direct=np.median(a[(abs(z[:,None])<1)&(abs(x)<2)],axis=0)
    top=np.percentile(w,99,axis=(0,1))
    sv=a[...,0]/direct[0]
    av=w.mean(-1)/top.mean()
    # The game has independent ground-map factors for direct and sky light.
    pool = np.asarray(Image.open(OUT+'pool.png'),dtype='f')/255
    sv *= pool[...,0]
    av *= pool[...,1]
    D = np.array(Image.open(OUT+'wear.png'))/255
    Image.fromarray((np.clip(np.stack([sv, av, D], -1), 0, 1)*255).astype('u1')).save(OUT+'ground.png')
    json.dump({'sun': [SUNCOL[i]*SUNPOW for i in range(3)], 'dir': list(SUN), 'sky': top.tolist(), 'direct': direct.tolist(), 'grass': list(GRASS), 'dirt': lin(DIRT).tolist(), 'box': [X0-.5, Z0-.5, X1-X0+1, Z1-Z0+1]}, open(OUT+'light.json', 'w')); print(open(OUT+'light.json').read())
if MODE == 'pack':
    os.makedirs(GAME, exist_ok=True); H = json.load(open(OUT+'light.json')); blob = []; off = 0
    from turf import GRASS
    H['grass']=list(GRASS)
    # Match the preview white ceiling after measuring the baked light. Apply
    # one scalar to the directional RGB so the hue and the blue shade stay put.
    d=np.asarray(H['direct'])
    white_ceiling=((.85+.055)/1.055)**2.4
    gain=min(1.,float(np.min((white_ceiling-np.asarray(H['sky']))/d)))
    assert 0<gain<=1
    H['direct']=(d*gain).tolist()
    print('Directional calibration',gain)
    def put(a):
        global off
        b = a.tobytes(); b += b'\0'*(-len(b) % 4); blob.append(b); o = off; off += len(b); return o
    q16 = lambda p: np.round(np.clip(p, -127.9, 127.9)*256).astype('<i2')
    h = np.load(OUT+'hard.npz'); a = np.concatenate([q16(h['p']).view('<u2'), np.round(np.stack([h['uv'][:, 0], h['uv'][:, 1]], -1)*65535).astype('<u2')], 1); u, inv = np.unique(a, axis=0, return_inverse=True); inv = inv.ravel()
    # At the two leather tips, adjacent surface vertices can round to
    # the same 1/256-foot position. Drop only zero-area index triples.
    tri = inv.reshape(-1,3)
    points = u[:,:3].copy().view('<i2').astype('i8')[tri]
    normal = np.cross(points[:,1]-points[:,0],points[:,2]-points[:,0])
    keep = np.any(normal != 0,axis=1)
    print('Omitted degenerate hard faces',int((~keep).sum()))
    inv=tri[keep].ravel()
    H['hard'] = {'n': len(u), 'i': len(inv), 'p': put(np.ascontiguousarray(u[:, :3])), 'u': put(np.ascontiguousarray(u[:, 3:])), 'x': put(inv.astype('<u2' if len(u) < 65536 else '<u4')), 'w': len(u) >= 65536}
    E = np.array(H['direct'])+np.array(H['sky']); P, C, I, n = [], [], [], 0
    for k in ('FAR', 'SOFT'):
        d = np.load(OUT+k+'.npz'); p, c = d['p'], d['c'].astype('f8')
        P.append(p); C.append(c); I.append(d['i']+n); n += len(p)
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
    print({k: H[k]['i']//3 for k in ('hard', 'soft', 'tuft', 'leaf')})
