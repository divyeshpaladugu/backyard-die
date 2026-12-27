"""Closed eyewear surfaces in picture coordinates. The second texture
coordinate runs around each tube or from centre to rim on the lenses."""
import numpy as np
from scipy.interpolate import PchipInterpolator

def eyewear():
    verts=[];faces=[];attrs=[]
    def rings(v,params):
        n,m=v.shape[:2];base=len(verts)
        verts.extend(v.reshape(-1,3));attrs.extend(params.reshape(-1,3))
        f=[]
        for i in range(n-1):
            for j in range(m):
                a,b=base+i*m+j,base+i*m+(j+1)%m
                f.extend(((a,b,a+m),(a+m,b,b+m)))
        for j in range(1,m-1):
            a=base+(n-1)*m
            f.extend(((base,base+j+1,base+j),(a,a+j,a+j+1)))
        f=np.array(f)
        tri=np.array(verts)[f]
        if np.sum(tri[:,0]*np.cross(tri[:,1],tri[:,2]))<0:f=f[:,::-1]
        faces.extend(f)
    def tube(points,n,kind,m=8):
        s=np.linspace(0,len(points)-1,n)
        path=PchipInterpolator(np.arange(len(points)),points)(s)
        q=path[:,:3]
        unit=lambda x:x/np.linalg.norm(x,axis=-1,keepdims=True)
        t=unit(np.gradient(q,axis=0))
        u=unit(np.cross(t,[0,0,1] if kind!=2 else [0,1,0]))
        v=np.cross(t,u)
        a=np.arange(m)*2*np.pi/m
        delta=(u[:,None]*np.cos(a)[None,:,None]*path[:,3,None,None]+
               v[:,None]*np.sin(a)[None,:,None]*path[:,4,None,None])
        rings(q[:,None]+delta,np.stack(np.broadcast_arrays(kind,np.cos(a),s[:,None]),-1))
    # Curved lenses, with a raised lip and bevel around each opening.
    a=np.arange(32)*np.pi/16
    def bend(t):return np.sign(t)*np.abs(t)**.72
    for sign in (-1,1):
        v=[];p=[]
        for r,h in [(.08,1),(.55,.85),(.864,.3),(.901,1.5),(.96,1.7),(1,0),(.997,-3.3),(.93,-4.4),(.1,-4)]:
            y=bend(np.sin(a))*r
            x=29.5+bend(np.cos(a))*24.7*r*(1-.117*y)+.8*y
            z=85.9-.0031*x*x-2.8*y-2*r*r+h
            v.append(np.stack((x*sign,133+20.4*y,z),-1))
            p.append(np.stack(np.broadcast_arrays(1,r,y),-1))
        rings(np.array(v),np.array(p))
        tube([(sign*50,120,75,3.4,4.6),(sign*57,120,68,3.9,4),
              (sign*61,120,52,2,3),(sign*63,122,10,2.1,2.6),
              (sign*64,126,-13,2,2.5),(sign*63,144,-23,2,2)],16,2)
    tube([(-11,121,83,4.2,3),(-5,121,84,3.8,3),(0,120.5,84,3.5,4.5),
          (5,121,84,3.8,3),(11,121,83,4.2,3)],9,3)
    path=[(64,143,-23),(63,165,-27),(62.5,184,-32),(60,198,-38),
          (55,210,-48),(46,222,-59),(32,235,-69),(16,241,-75),(0,243,-77)]
    path+= [(-x,y,z) for x,y,z in path[-2::-1]]
    tube([(*q,2.48,2.48) for q in path],49,4)
    np.savez('m_specs.npz',v=np.array(verts),f=np.array(faces),params=np.array(attrs))
