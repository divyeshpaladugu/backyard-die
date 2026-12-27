import numpy as np
from skimage import measure
CX=486.
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def ell(P,c,r):
    q=[(P[i]-c[i])/r[i] for i in range(3)]
    k0=np.sqrt(sum(v*v for v in q));k1=np.sqrt(sum((v/r[i])**2 for i,v in enumerate(q)))
    return k0*(k0-1)/np.maximum(k1,1e-6)
def cap(P,a,b,ra,rb):
    a=np.array(a,float);b=np.array(b,float);d=b-a;L=(d*d).sum()
    t=np.clip(sum((P[i]-a[i])*d[i] for i in range(3))/L,0,1)
    return np.sqrt(sum((P[i]-a[i]-t*d[i])**2 for i in range(3)))-(ra+(rb-ra)*t)
def chain(P,pts,rs,k=8):
    d=None
    for i in range(len(pts)-1):
        c=cap(P,pts[i],pts[i+1],rs[i],rs[i+1]);d=c if d is None else smin(d,c,k)
    return d
def loft(P,rows,p=2.3,cx=0,capk=8):
    # rows: y, rx, zfront, zback (, cx)
    from scipy.interpolate import PchipInterpolator as I
    R=np.array([list(r)+[cx]*(5-len(r)) for r in rows],float);y=np.clip(P[1],R[0,0],R[-1,0])
    f=lambda c:I(R[:,0],R[:,c])(y).astype('f4')
    rx=f(1);zf=f(2);zb=f(3);c=f(4)
    dx=P[0]-c;dz=P[2]-(zf+zb)/2;rz=(zf-zb)/2
    n=(np.abs(dx/rx)**p+np.abs(dz/rz)**p)**(1/p)
    rho=np.sqrt(dx*dx+dz*dz)
    d=np.where(n>1e-3,rho*(1-1/np.maximum(n,1e-3)),-np.minimum(rx,rz))
    return smax(d,np.maximum(R[0,0]-P[1],P[1]-R[-1,0]),capk)
def grid(lo,hi,s):
    ax=[np.arange(lo[i],hi[i]+s,s,dtype='f4') for i in range(3)]
    return np.meshgrid(*ax,indexing='ij',sparse=False)
def mesh(F,lo,hi,s):
    P=grid(lo,hi,s);d=F(P).astype('f4')
    for i in range(3):   # close at box edge
        sl=[slice(None)]*3
        for e in(0,-1): sl[i]=e;d[tuple(sl)]=np.maximum(d[tuple(sl)],.5)
    v,f,_,_=measure.marching_cubes(d,0)
    return v*s+np.array(lo),f
