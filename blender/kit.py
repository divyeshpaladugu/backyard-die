# Small modelling helpers. Everything is modelled in game space: feet, y up, the far side is -z.
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector as V, Matrix, Euler, noise
TURN = Matrix.Rotation(math.pi/2, 4, 'X')          # game space to Blender space
lin = lambda h: np.array([(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in (1,3,5))])
MATS = {}
def material():                                      # one matte clay material, colored by the "alb" attribute
    if 'clay' in MATS: return MATS['clay']
    m = bpy.data.materials.new('clay'); m.use_nodes = True; n = m.node_tree; b = n.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0
    a = n.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'alb'; 
    # alpha marks upright boards and bark: carve soft grain along their height
    t = n.nodes.new('ShaderNodeTexCoord'); s = n.nodes.new('ShaderNodeMapping'); s.inputs['Scale'].default_value = (9, .55, 9); g = n.nodes.new('ShaderNodeTexNoise')
    g.inputs['Scale'].default_value = 1; g.inputs['Detail'].default_value = 3; g.inputs['Distortion'].default_value = 1.1
    r = n.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = .3; r.inputs[2].default_value = .72; r.inputs[3].default_value = .62; r.inputs[4].default_value = 1.22
    x = n.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; q = n.nodes.new('ShaderNodeCombineColor')
    n.links.new(t.outputs['Object'], s.inputs[0]); n.links.new(s.outputs[0], g.inputs['Vector']); n.links.new(g.outputs[0], r.inputs[0])
    for i in range(3): n.links.new(r.outputs[0], q.inputs[i])
    n.links.new(a.outputs[1], x.inputs[0]); n.links.new(a.outputs[0], x.inputs[6]); n.links.new(q.outputs[0], x.inputs[7]); n.links.new(x.outputs[2], b.inputs['Base Color'])
    MATS['clay'] = m; return m
def paint(o, fn):
    me = o.data; old = me.color_attributes.get('alb')
    if old: me.color_attributes.remove(old)
    at = me.color_attributes.new('alb', 'FLOAT_COLOR', 'POINT'); buf = np.zeros((len(me.vertices), 4), 'f')
    for i, v in enumerate(me.vertices): c = fn(v.co, v.normal); buf[i, :len(c)] = c   # a 4th value turns the grain on
    at.data.foreach_set('color', buf.ravel())
    if not me.materials: me.materials.append(material())
    return o
def obj(name, bm, col=None, smooth=False):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o); o.matrix_world = TURN
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    if col is not None: paint(o, col if callable(col) else (lambda p, n, c=lin(col): c))
    return o
def apply(o):
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear()
    old = o.data; o.data = me; bpy.data.meshes.remove(old); return o
def join(objs, name):
    objs = [o for o in objs if o]
    with bpy.context.temp_override(active_object=objs[0], selected_editable_objects=objs, selected_objects=objs): bpy.ops.object.join()
    objs[0].name = name; return objs[0]
def box(c, s, col, bev=.03, rot=(0,0,0), cuts=0, seg=1):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=s, verts=bm.verts)
    if cuts:
        ax = max(range(3), key=lambda i: s[i]); e = [e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co)[ax]) > s[ax]*.9]
        bmesh.ops.subdivide_edges(bm, edges=e, cuts=cuts)
    if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .5], offset=bev, segments=seg, affect='EDGES')
    bmesh.ops.transform(bm, matrix=Matrix.Translation(c) @ Euler(rot).to_matrix().to_4x4(), verts=bm.verts)
    return obj('box', bm, col)
def tube(pts, rad, col, n=8, name='tube', smooth=True):
    pts = [V(p) for p in pts]; rad = rad if hasattr(rad, '__len__') else [rad]*len(pts); bm = bmesh.new(); rings = []
    side = None
    for i, p in enumerate(pts):
        d = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized()
        if side is None: side = d.orthogonal().normalized()
        side = (side-d*side.dot(d)).normalized(); up = d.cross(side)
        rings.append([bm.verts.new(p+(side*math.cos(a)+up*math.sin(a))*rad[i]) for a in (2*math.pi*k/n for k in range(n))])
    for a, b in zip(rings, rings[1:]):
        for k in range(n): bm.faces.new((a[k], a[(k+1)%n], b[(k+1)%n], b[k]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return obj(name, bm, col, smooth)
def ball(c, r, col, sub=3, rot=(0,0,0)):
    r = r if hasattr(r, '__len__') else (r, r, r); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(c) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*r, 1)), verts=bm.verts)
    return obj('ball', bm, col, True)
def clay(parts, voxel, tris, col, lump=.0, size=1., smooth=4, name='clay'):   # melt parts into one lump of clay
    o = join(parts, name); m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel
    s = o.modifiers.new('s', 'SMOOTH'); s.iterations = smooth; s.factor = .5; apply(o); me = o.data
    if lump:
        for v in me.vertices:                         # thumb dents: broad, flat-bottomed
            q = v.co/size; f = noise.voronoi(q)[0]; v.co += v.normal*lump*((f[1]-f[0])*1.3-.5+noise.noise(q*.6)*.7)
    n = len(me.polygons)*2; d = o.modifiers.new('d', 'DECIMATE'); d.ratio = min(1, tris/n); apply(o)
    o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); o.data.materials.clear(); paint(o, col); return o
def nearest(items):                                  # color by the closest ball: items are (center, radius, color)
    L = [(V(c), r, lin(k)) for c, r, k in items]
    return lambda p, n: min(L, key=lambda q: (p-q[0]).length/q[1])[2]
