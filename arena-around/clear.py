"""How close does the camera's box (x -12.5..12.5, y 7..10, z -5.8..18.5) come to each packed mesh? python3 clear.py BEST_DIR"""
import sys, pathlib, numpy as np
root = pathlib.Path(sys.argv[1]); sys.path.insert(0, str(root/('blender' if (root/'blender').exists() else 'code')))
import packed
h, mesh, idx, _ = packed.load(root, '.png'); lo, hi = np.array([-12.5, 7, -5.8]), np.array([12.5, 10, 18.5])
for k, v, i in zip(packed.NAMES, mesh, idx):
    t = v[i, :3].reshape(-1, 3, 3)
    if k == 'soft': t = t[~((abs(t[..., 0]) < 5.1) & (abs(t[..., 2]) < .5)).all(1)]
    if k == 'hard': t = t[~((abs(abs(t[..., 0])-5) < .5) & (abs(t[..., 2]) < .5)).all(1)]
    gap = np.maximum(np.maximum(lo-t.max(1), t.min(1)-hi), 0); d = np.linalg.norm(gap, axis=1); j = d.argmin()
    print(k, 'nearest %.2f ft' % d[j], t[j].mean(0).round(1))
