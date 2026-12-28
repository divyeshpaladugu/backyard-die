"""Check city coverage just above the coping using the build or packed vertices."""
import sys,itertools
from pathlib import Path
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree
from packed import camera_specs,CAMERAS,load

def geometry(root):
    if root:
        _,mesh,idx,_=load(root,'.png')
        verts=mesh[1][:,:3].astype(float)
        tris=idx[1].reshape(-1,3)
        x,_,z=verts[tris].transpose(2,0,1)
        outside=(x.min(1)>14.6)|(x.max(1)<-12.1)|(z.min(1)>21.5)|(z.max(1)<-17.6)
        return verts,tris[outside]
    path=Path(__file__).resolve().parent.parent/'cache/yard.blend'
    bpy.ops.wm.open_mainfile(filepath=str(path))
    verts,tris=[],[]
    for name in ['city','street bases']:
        m=bpy.data.objects[name].data
        m.calc_loop_triangles()
        base=len(verts)
        tris.extend([tuple(base+i for i in t.vertices) for t in m.loop_triangles])
        verts.extend(v.co[:] for v in m.vertices)
    return np.array(verts),np.array(tris)

def views():
    angles=[]
    for k in CAMERAS:
        eye,target,fov=camera_specs()[k]
        aspect=756/1344 if k=='picture' else 900/640 if k in ('dog','house','rear') else 390/844
        v=np.subtract(target,eye)
        yaw=np.arctan2(v[0],-v[2])
        pitch=np.arctan2(v[1],np.hypot(v[0],v[2]))
        angles.append((k,np.array(eye),yaw,pitch,fov,aspect))
    yield from angles
    for a,b in itertools.combinations(angles,2):
        yaw=a[2]+np.angle(np.exp(1j*(b[2]-a[2])))/2
        yield (a[0]+'-'+b[0],(a[1]+b[1])/2,yaw,(a[3]+b[3])/2,
               (a[4]+b[4])/2,max(a[5],b[5]))

def check(root=None):
    verts,tris=geometry(root)
    # Avoid counting a culled face as cover. A plane faces the entire eye
    # position, so filter once for each camera before tracing its columns.
    a,b,c=verts[tris].transpose(1,0,2)
    normals=np.cross(b-a,c-a)
    count=0
    misses=[]
    exposed=[]
    for name,pos,yaw,pitch,fov,aspect in views():
        forward=np.array([np.sin(yaw)*np.cos(pitch),np.sin(pitch),-np.cos(yaw)*np.cos(pitch)])
        right=np.array([np.cos(yaw),0,np.sin(yaw)])
        up=np.cross(right,forward)
        sy=np.tan(np.radians(fov/2))
        cols=right-np.linspace(-aspect*sy,aspect*sy,1025)[:,None]*forward
        for lift in (0,1):
            eye=pos+[0,lift,0]
            front=np.einsum('ij,ij->i',normals,eye-a)>0
            tree=BVHTree.FromPolygons(verts.tolist(),tris[front].tolist(),all_triangles=True)
            for y in (3.615,3.74,4.02):
                for ax,wall,mn,mx in [(0,-11.34,-16.63,20.69),(0,13.79,-16.63,20.69),
                                      (2,-16.63,-11.34,13.79),(2,20.69,-11.34,13.79)]:
                    other=2-ax
                    d=np.empty_like(cols)
                    d[:,1],d[:,ax]=y-eye[1],wall-eye[ax]
                    with np.errstate(divide='ignore',invalid='ignore'):
                        d[:,other]=-(cols[:,1]*d[:,1]+cols[:,ax]*d[:,ax])/cols[:,other]
                        inframe=abs(d@up)<sy*(d@forward)
                    ok=inframe & (d[:,other]+eye[other]>=mn) & (d[:,other]+eye[other]<=mx)
                    if y==3.615:
                        # If the lowest ray over the cap clears the fixed lawn
                        # before descending to y=0, its outer edge is hidden.
                        floor=eye+d[ok]*(eye[1]/(eye[1]-y))
                        seen=(abs(floor[:,0])<17.5)&(abs(floor[:,2]-3)<20.5)
                        if np.any(seen): exposed.append((name,lift,wall,int(seen.sum())))
                    for ray in d[ok]:
                        count+=1
                        ray/=np.linalg.norm(ray)
                        distance=(-.12-eye[1])/ray[1]
                        hit=tree.ray_cast(eye,ray,distance)
                        if hit[0] is None: misses.append((name,lift,y,wall))
    print('Sightlines',count,'open to beyond',len(misses),sorted(set(misses))[:12])
    print('Exposed lawn boundaries',len(exposed),exposed[:8])
    assert count>0 and not misses and not exposed
if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
