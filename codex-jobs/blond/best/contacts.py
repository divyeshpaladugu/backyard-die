from pathlib import Path
import numpy as np
import bpy
from mathutils.bvhtree import BVHTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
d=np.load('chars/blond/out/mesh.npz')
p=d['co'];f=d['F'];pt=d['pt']
g=coo_matrix((np.ones(len(f)),(f[:,0],f[:,1])),shape=(len(p),len(p)))
g+=coo_matrix((np.ones(len(f)),(f[:,1],f[:,2])),shape=g.shape)
n,group=connected_components(g,directed=False)
def build(mask):
 idx,t=np.unique(f[mask].ravel(),return_inverse=True)
 return BVHTree.FromPolygons(p[idx].tolist(),t.reshape(-1,3).tolist(),all_triangles=True)
trees=[build(group[f[:,0]]==i) for i in range(n)]
for i,t in enumerate(trees):
 m=group[f[:,0]]==i
 if m.sum()<10:continue
 print(i,pt[m][0],len(f[m]),np.round(p[group==i].mean(axis=0)),[j for j,b in enumerate(trees) if j!=i and b.overlap(t)])
