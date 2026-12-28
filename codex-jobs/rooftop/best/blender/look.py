# Light, sky and a quick preview from the game's own camera: python look.py out.png [eye x y z  look x y z  fov  w h  samples]
import sys, bpy, math
ARGS = list(sys.argv)
import numpy as np
from mathutils import Vector as V, Matrix
import os
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, '../cache/yard.blend')
if '--build' in sys.argv or not os.path.exists(CACHE):      # model once, then every render and bake opens the saved scene
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import turf
    turf.prepare()
    import yard
    for k in ('HARD', 'SOFT', 'FAR', 'TUFT', 'LEAF', 'PAINT'):
        for o in getattr(yard, k): o['kind'] = k
    # Conservative face bounds include a margin for position quantization.
    for o in bpy.context.scene.objects:
        if o.name in ('ground','posts','cord'): continue
        if o.get('kind') == 'TUFT':
            assert max(v.co.y for v in o.data.vertices) < .248
            continue
        pts = [v.co[:] for v in o.data.vertices]
        for face in o.data.polygons:
            x,y,z = zip(*(pts[i] for i in face.vertices))
            assert max(x)<-9.002 or min(x)>9.002 or max(z)<-11.002 or min(z)>16.002, (o.name,x,z)
    print('Play area clear')
    total = sum(len(p.vertices)-2 for o in bpy.context.scene.objects for p in o.data.polygons)
    assert total-6 < 100000, f'{total} triangles including the Blender ground'
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    bpy.context.preferences.filepaths.file_preview_type = 'NONE'
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(CACHE))
    print('built', {k: sum(len(p.vertices)-2 for o in getattr(yard, k) for p in o.data.polygons) for k in ('HARD', 'SOFT', 'FAR', 'TUFT', 'LEAF', 'PAINT')})
    if '--build' in sys.argv: sys.exit()
else: bpy.ops.wm.open_mainfile(filepath=os.path.abspath(CACHE))
from kit import *
import kit
from place import *
kit.MATS['clay'] = bpy.data.materials['clay']
of = lambda k: [o for o in bpy.data.objects if o.get('kind') == k]
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.transparent_max_bounces = 24
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
    for d in p.devices: d.use = True
    sc.cycles.device = 'CPU' if '--cpu' in ARGS else 'GPU'
except Exception as e: print('no GPU', e)
from palette import AMBIENT, SUN_COLOR, POWER
SUNCOL, SUNPOW, SKY = SUN_COLOR, POWER, 1.0
L = bpy.data.lights.new('sun', 'SUN'); L.energy = SUNPOW*math.pi; L.color = SUNCOL; L.angle = .12
sun = bpy.data.objects.new('sun', L); sc.collection.objects.link(sun); b = V((SUN.x, -SUN.z, SUN.y)); sun.rotation_mode = 'QUATERNION'; sun.rotation_quaternion = b.to_track_quat('Z', 'Y')
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n = w.node_tree; bg = n.nodes['Background']
tc = n.nodes.new('ShaderNodeTexCoord'); sx = n.nodes.new('ShaderNodeSeparateXYZ'); cr = n.nodes.new('ShaderNodeValToRGB')
# Keep the pale horizon confined to the lowest few degrees. Supply a
# calibrated cool sky to diffuse rays, independent of the visible gradient.
n.links.new(tc.outputs['Generated'],sx.inputs[0])
n.links.new(sx.outputs[2],cr.inputs[0])
E = cr.color_ramp.elements
from palette import RAMP
for i,(p,c) in enumerate(RAMP):
    e=E[i] if i<2 else E.new(p)
    e.position=p
    e.color=(*lin('#'+c),1)
rays=n.nodes.new('ShaderNodeLightPath')
mix=n.nodes.new('ShaderNodeMixRGB')
mix.inputs[1].default_value=(*AMBIENT,1)
n.links.new(rays.outputs['Is Camera Ray'],mix.inputs[0])
n.links.new(cr.outputs[0],mix.inputs[2])
n.links.new(mix.outputs[0],bg.inputs[0])
bg.inputs[1].default_value=SKY
sc.view_settings.view_transform = 'Standard'
from turf import GRASS
DIRT = '#b08e6b'  # fixed secondary color of the lawn shader
def ground_preview():
    import turf
    g = bpy.data.objects['ground']
    o = bpy.data.objects.new('gp',g.data.copy())
    sc.collection.objects.link(o)
    o.matrix_world = g.matrix_world
    o.data.materials.clear()
    o.data.materials.append(turf.shader())
    return o
VIEWS = {'rear': ((1.3,6.2,4), (0,3.5,31), 48), 'picture': ((3.322, 8.3, 12.164), (-.16, 2.44, -1.2), 52.5), 'kick_left': ((3, 7.6, 12.5), (-6, 3.2, -4), 62), 'kick_right': ((-3, 7.6, 12.5), (6, 3.2, -4), 62), 'aim': ((3.32, 8.3, 12.16), (-.16, 2.44, -1.2), 62), 'aim2': ((-3.54, 8.31, 12.14), (.16, 2.45, -1.16), 62), 'def': ((2.45, 7.8, 14.24), (.66, 4.4, -.25), 64),
    'wide': ((0, 26, 34), (0, 0, -3), 60), 'dog': ((3, 5, -5), (7, 2, -14), 50), 'house': ((-9, 7, 6), (17, 4, 3), 60)}
def stand_ins():
    out = [box((x, 1.2, z), (.36, 2.4, .36), '#e6ddcb') for z in (-3.75, 3.75) for x in (-1.8, 1.8)]+[box((0, 2.2, 0), (4, .6, 8), '#e6ddcb')]
    return out
if __name__ == '__main__':                                 # python look.py outdir view view ...
    bpy.data.objects['ground'].hide_render = True; ground_preview(); stand_ins()
    # Same depth cutoff as the game's flat horizon-colored ground.
    from city import night
    under=night(tube([(0,-.14,0),(0,-.12,0)],390,'#'+RAMP[0][1],96,smooth=False))
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; c.sensor_fit = 'VERTICAL'
    # Preserve the texture guide when denoising. Concrete detail is in the
    # diffuse color, whereas most Monte Carlo noise is in the lighting.
    sc.cycles.samples = 24
    sc.cycles.use_denoising = True
    sc.cycles.denoising_prefilter = 'NONE'
    sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    sc.render.filter_size = 1.0
    for k in [a for a in sys.argv[2:] if a in VIEWS]:
        e, t = [V((p[0], -p[2], p[1])) for p in VIEWS[k][:2]]; c.angle = math.radians(VIEWS[k][2]); o.location = e; o.rotation_euler = (t-e).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (756, 1344) if k == 'picture' else (390, 844) if k in ('aim', 'aim2', 'def', 'kick_left', 'kick_right') else (900, 640); sc.render.filepath = f'{sys.argv[1]}/{k}.png'; bpy.ops.render.render(write_still=True)
