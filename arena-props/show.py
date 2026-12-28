"""Draw the props in the finished Backyard from the game camera: python show.py YARD_CODE_DIR OUTDIR view..."""
import sys, os, math; here = os.path.dirname(os.path.abspath(__file__)); code, out, views = sys.argv[1], sys.argv[2], sys.argv[3:]
sys.path.insert(0, code); os.chdir(here); sys.argv = ['look.py', out, '--cpu']; sys.path.append(here)
from look import *                                             # the yard's own look.py: scene, sun and sky
import models, numpy as np
M = models.everything(); im = bpy.data.images.load(here+'/props.png'); mat = bpy.data.materials.new('props'); mat.use_nodes = True; t = mat.node_tree; t.nodes.clear()
i = t.nodes.new('ShaderNodeTexImage'); i.image = im; d = t.nodes.new('ShaderNodeBsdfDiffuse'); o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(i.outputs[0], d.inputs[0]); t.links.new(d.outputs[0], o.inputs[0])
def add(k, at, sx=1):
    m = M[k]; g = bpy.data.meshes.new(k); P = m['p']*(1, 1, 1)+np.array(at); g.from_pydata([(a, -c, b) for a, b, c in P.tolist()], [], m['i'].tolist()); g.normals_split_custom_set_from_vertices([(a, -c, b) for a, b, c in m['n'].tolist()]); u = g.uv_layers.new()
    u.data.foreach_set('uv', m['t'][m['i'].ravel()].ravel()); g.materials.append(mat); q = bpy.data.objects.new(k, g); sc.collection.objects.link(q); return q
bpy.data.objects['ground'].hide_render = True; ground_preview(); add('table', (0, 0, 0)); T = 2.5; far = []
for z in (-3.6, 3.6):
    for x in (-1.62, 1.62): a = [add('cup', (x, T, z)), add('cupwater', (x, T+.50, z))]; far += a if z < 0 else []
pots = {}
for n, p in ((1, (1.46, 3.46)), (8, (1.38, 3.38))): pots[n] = [add(f'{k}{n}', (x*p[0], T+y, -p[1])) for x in (-1, 1) for k, y in (('pot', 0), ('potwater', .60))]
VIEWS.update({'near': ((3.2, 5.0, 6.6), (.9, 2.6, 2.9), 42), 'farclose': ((1.2, 5.6, 1.2), (0, 2.8, -3.6), 48), 'corner': ((3.6, 3.7, 6.8), (1.3, 2.3, 3.6), 40)})
c = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', c); sc.collection.objects.link(cam); sc.camera = cam; c.sensor_fit = 'VERTICAL'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.render.use_persistent_data = True
for v in views:
    k, _, lv = v.partition(':'); lv = int(lv or 0)
    for q in far: q.hide_render = lv > 0
    for n in pots:
        for q in pots[n]: q.hide_render = lv != n
    e, tt = [V((p[0], -p[2], p[1])) for p in VIEWS[k][:2]]; c.angle = math.radians(VIEWS[k][2]); cam.location = e; cam.rotation_euler = (tt-e).to_track_quat('-Z', 'Y').to_euler()
    sc.render.resolution_x, sc.render.resolution_y = (756, 1344) if k == 'picture' else (900, 640); sc.render.filepath = f'{out}/{k}{lv or ""}.png'; bpy.ops.render.render(write_still=True)
