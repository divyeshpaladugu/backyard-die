"""Draw the full circle seen from both ends of the table, from an arena's packed files: python around.py BEST_DIR OUT.jpg [height] [samples]"""
import sys, os, math, ctypes as ct, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw
root = Path(sys.argv[1]).resolve(); code = root/('blender' if (root/'blender').exists() else 'code'); sys.path.insert(0, str(code)); import packed
eyeh = float(sys.argv[3]) if len(sys.argv) > 3 else 8.; n = int(sys.argv[4]) if len(sys.argv) > 4 else 2
h, mesh, idx, maps = packed.load(root, '.png'); v, i = packed.table(h); mesh.append(v); idx.append(i); draw = packed.compile_renderer()
P = lambda a: (ct.c_void_p*len(a))(*(k.ctypes.data for k in a)); dims = np.array([len(m) for m in maps], 'i'); counts = np.array([len(k) for k in idx], 'i')
SKY = []
if (root/'light.json').exists():
    L = __import__('json').load(open(root/'light.json')); SKY = [packed.linear(np.array(list(bytes.fromhex(L[k][1:])))/255.) for k in ('horizon', 'low', 'middle', 'top')]
W, H = 348, 520; hf = 45; focal = W*n*.5/math.tan(math.radians(hf/2)); rows = []
for ez in (9., -9.):
    tiles = []
    for k in range(8):                                         # 0 looks at the house side, then clockwise
        a = math.radians(45*k-157.5); f = np.array([math.sin(a), -.10, -math.cos(a)]); f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
        par = np.array([(0, eyeh, ez), r, u, f, h['dir'], h['direct'], h['sky'], *([h['grass']] if 'grass' in h else []), *SKY], 'f'); px = np.empty((H*n, W*n, 3), 'f')
        draw(W*n, H*n, focal, par.ctypes.data, px.ctypes.data, P(maps), dims.ctypes.data, P(mesh), P(idx), counts.ctypes.data); tiles.append(packed.srgb(px.reshape(H, n, W, n, 3).mean((1, 3))))
    rows.append(np.concatenate(tiles, 1))
im = Image.fromarray(np.concatenate([rows[0], np.full((12, W*8, 3), 255, 'u1'), rows[1]])); d = ImageDraw.Draw(im)
for k, t in enumerate(('back left', 'left', 'left', 'front left', 'front right', 'right', 'right', 'back right')): d.text((k*W+8, 6), t, fill='white', stroke_width=2, stroke_fill='black')
im.save(sys.argv[2], quality=90); print(root.parent.name, im.size)
