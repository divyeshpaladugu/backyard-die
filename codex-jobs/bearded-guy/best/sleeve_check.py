import bpy
"""Inspect the highest elbow and look up the same sleeve at two angles.
Run from the output directory after the standard tests.
"""
import runpy,json
import numpy as np
from PIL import Image
from mathutils.bvhtree import BVHTree
from mathutils import Vector

data=runpy.run_path('../../../tools/poke.py')
co,W,B,F,pt,mats=[data[k] for k in ('co','W','B','F','pt','mats')]
poses=json.load(open('../../../tools/poses.json'))
def height(pair):
    q,t=mats(pair[1])['upperarm.L']
    return (q@data['U'][0])[1]
kind,p=max(poses,key=height)
print('Raised elbow inspection',kind,height((kind,p)))
M=mats(p)
v=sum(W[:,i,None]*(co@M[k][0].T+M[k][1]) for i,k in enumerate(B))
q,t=M['upperarm.L']
a=q@data['A'][0]+t
u=q@data['U'][0]
center=a+.74*u
print('upper arm',u)
def unit(x):return x/np.linalg.norm(x)
def shot(axis,ctr,size,clip=False):
    axis=unit(axis)
    right=unit(np.cross([0,1,0],axis))
    down=np.cross(right,axis)
    # Cut away the forearm past the cuff for the end-on inspection.
    keep=((v[F].mean(1)-a)@unit(u)<.88*np.linalg.norm(u)) if clip else np.ones(len(F),bool)
    b=BVHTree.FromPolygons(v.tolist(),F[keep].tolist(),all_triangles=True)
    pal=np.array([[245,245,245],[219,147,106],[95,92,62],[202,69,60],[242,173,128],[165,148,95],[230,166,122],[82,66,50]])
    colors=pal[pt[keep]]
    n=360
    im=np.full((n,n,3),245,'u1')
    start=ctr+axis*3-(right+down)*size/2
    dx=Vector(right*size/n)
    direction=Vector(-axis)
    for y in range(n):
        r=Vector(start+down*y*size/n)
        for x in range(n):
            _,normal,i,_=b.ray_cast(r,direction)
            if i is not None: im[y,x]=colors[i]*(.5+.48*abs(normal.dot(direction)))
            r+=dx
    return im
imgs=[shot([0,0,1],a+.25*u,1.05),shot(u,center,.32,True),shot(unit(u)+[0,0,.54],center,.39,True)]
Image.fromarray(np.hstack(imgs)).save('sleeve.jpg',quality=94)
