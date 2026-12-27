"""Supplement the sleeve report with a posed hem check and a diagnostic when poke finds no failures."""
from pathlib import Path
import os, runpy
root=Path(__file__).resolve().parent
os.chdir(root/'chars/blond/out')
test=root/'tools/poke.py'
# Reuse the supplied pose transforms, geometry and renderer without altering the test.
ctx=runpy.run_path(str(test))
import numpy as np,json
from scipy.spatial import cKDTree
B,W,mats,F,co,vp,pt,G=[ctx[n] for n in 'B W mats F co vp pt G'.split()]
y=G-co[:,1]*512
checks=[]
for side in (1,-1):
    leg=np.where((vp==6)&(y<648)&(co[:,0]*side>0))[0]
    hem=np.where((vp==5)&(y>601)&(co[:,0]*side>0))[0]
    checks.append((leg,hem))
lens=np.where((vp==2)&(y>349))[0]
shirt=np.where((vp==3)&(y>326)&(y<391)&(abs(co[:,0])<.13)&(co[:,2]>0))[0]
print('chest weight lens / shirt',W[lens,B.index('chest')].min(),W[shirt,B.index('chest')].min())
print('budget',ctx['H']['v'],len(F), 'height',min(y),max(y))
def posed(p):
    M=mats(p)
    A=np.array([np.c_[*M[k]] for k in B])
    return np.einsum('ijk,ik->ij',(W@A.reshape(len(B),12)).reshape(-1,3,4),np.c_[co,np.ones(len(co))])
def closest(v,sel,ref):
    return cKDTree(v[ref]).query(v[sel])[0].min()*512
# Check triangle intersections directly, including the closed caps and hems.
import bpy
from mathutils.bvhtree import BVHTree
def subset(mask):
    indices,faces=np.unique(F[mask].ravel(),return_inverse=True)
    return indices,faces.reshape(-1,3).tolist()
def tree(points,sub):
    sel,fs=sub
    return BVHTree.FromPolygons(points[sel].tolist(),fs,all_triangles=True)
pairs=[]
for sign in (1,-1):
    same=co[F,0].mean(axis=1)*sign>0
    pairs.append((subset((pt==6)&same&(y[F].min(axis=1)<665)),subset((pt==5)&same)))
glasses=subset((pt==2)&(y[F].min(axis=1)>305))
bosom=subset((pt==3)&(y[F].min(axis=1)<410)&(np.abs(co[F,0]).min(axis=1)<.16)&(co[F,2].max(axis=1)>0))
hits=np.zeros(3,int)
least=999
gaps=[]
for i,(kind,p) in enumerate(json.load(open(root/'tools/poses.json'))):
    v=posed(p)
    for j,(a,b) in enumerate(pairs+[(glasses,bosom)]):
        hits[j]+=bool(tree(v,a).overlap(tree(v,b)))
    score=min(closest(v,*q) for q in checks)
    gaps.append(closest(v,lens,shirt))
    if score<least:
        least=score;worst=score,v,kind,np.array([],int);idx=i
print('poses with intersecting triangles (left thigh, right thigh, frames):',hits)
print('closest thigh and hem vertices (px)',least,'pose',worst[2],idx,'closest lens and shirt vertices range',min(gaps),max(gaps))
if ctx['worst'][1] is None:
    ctx['worst']=worst
    src=test.read_text()
    exec(src[src.index('if worst[1] is not None:'):],ctx)
