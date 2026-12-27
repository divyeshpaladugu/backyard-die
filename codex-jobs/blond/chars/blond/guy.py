import numpy as np,sys,time
from sdf import *
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mir=lambda P:[np.abs(P[0]),P[1],P[2]]
I=np.interp
# units: pixels of the picture. x sideways from the middle, y down, z toward the front.

def skull(P):
    x,y,z=Q=mir(P)
    # Straight bridge, small inset under the nose and a broad, level mental plane.
    rows=[(55,39,51,-36),(84,57,62,-50),(105,60,68,-56),
          (122,60,72,-58),(131,60,71,-56),(139,59,65,-55),
          (153,59,67,-49),(168,56,68,-38),(181,53,70,-30),
          (193,51,70,-24),(203,47,70,-15),(213,40,72,-2),
          (223,30,72,17),(230,22,69,35),(234,14,58,38)]
    d=loft(P,rows,2.02-.20*S(160,205,y),capk=5)
    d=smin(d,ell(Q,(21,127,61),(18,6,8)),5)
    d=smax(d,-ell(Q,(23,138,73),(16,10,11)),4)
    d=smin(d,ell(Q,(23,139,51),(12,10,11)),3)
    d=smin(d,ell(Q,(26,155,44),(16,16,14)),9)
    nose=loft(P,[(126,6,72,61),(137,6,73,58),(154,7,83,61),
                 (168,10,91,64),(173,10,90,66),(179,5,80,69)],2,capk=3)
    nose=smin(nose,ell(Q,(10,169,76),(7,6,8)),3)
    d=smin(d,nose,5)
    d=smin(d,ell(Q,(6,183,67),(13,9,7)),4)
    d=smin(d,ell(P,(0,191,69),(19,4,5)),2)
    d=smin(d,ell(P,(0,196,69),(18,4,5)),2)
    return d

def ears(P):
    x,y,z=P
    q=[x+.13*(y-149)+.12*(z+13),y,z]
    d=ell(q,(61,155,-15),(8.6,20,14.4))
    d=smin(d,ell(q,(60,170,-10),(6.6,9,9)),4)
    d=smax(d,-ell(q,(70.5,154,-14),(5.8,14,9.4)),2)
    return smin(d,ell(q,(66,158,-5),(3,6,3.5)),2)

def hair(P):
    x,y,z=P;ax=np.abs(x)
    # The upsweep rolls over the forehead and fans out above the temples.
    crown=loft(P,[(32,12,42,12,0),(38,34,60,-21,1),(50,51,69,-48),
                  (65,67,73,-66),(80,70,68,-76),(99,75,48,-81),
                  (127,72,34,-85),(151,70,20,-83),(173,63,-2,-70),
                  (190,61,-17,-70),(206,58,-24,-68),(219,49,-36,-61),
                  (228,35,-44,-57)],1.88-.17*S(105,174,y),capk=5)
    line=I(y,[80,92,106,132,153,168,184,210],[35,27,28,17,13,-9,-22,-27])
    cut=smax(line-z,82-y+3*np.sin(x*.075)+9*S(35,57,ax),5)
    crown=smax(crown,-cut,6)
    # Deep channels curve around the forelock, down the sides and along the back.
    top=(x+4*np.sin(z*.055)+.13*(y-60))*.34
    temple=(y-8*np.sin(z*.057)-.42*(38-z))*.35
    rear=(x+6*np.sin(y*.056)+.16*(y-140))*.29
    t=S(37,69,ax)*S(39,71,y)
    wave=(1-t)*np.cos(top)+t*np.cos(temple)
    wave+=S(-28,-68,z)*(np.cos(rear)-wave)
    d=crown+2.55*((wave+1)*.5)**3-.75
    # Staggered, turned-out ends along the nape.
    for path,rad in [
        ([(57,149,-27),(57,180,-26),(59,185,-26),(71,191,-35)],[10,9,7,1]),
        ([(51,167,-35),(55,193,-32),(60,201,-35),(70,206,-39)],[11,10,7,1]),
        ([(46,175,-27),(49,203,-25),(56,216,-30),(65,219,-36)],[11,12,8,2]),
        ([(34,183,-42),(39,209,-41),(47,222,-42),(56,231,-46)],[14,13,9,1]),
        ([(18,186,-57),(22,213,-59),(34,226,-62),(42,232,-67)],[15,13,7,2]),
        ([(4,191,-60),(7,216,-58),(9,228,-62),(7,234,-66)],[13,13,8,2]),
        ([(27,158,-66),(33,180,-63),(32,198,-65),(37,207,-78)],[12,10,8,1]),
        ([(9,169,-66),(10,195,-63),(15,211,-66),(21,217,-73)],[12,11,7,1])]:
        d=smin(d,chain([ax,y,z],path,rad,3),3)
    return d

def neck(P):
    return loft(P,[(174,36,30,-42),(205,39,31,-49),(233,40,32,-50),
                   (254,41,30,-52),(273,41,35,-54),(305,48,44,-57),
                   (321,55,37,-55)],2.1,capk=7)
def head(P):
    return smin(smin(skull(P),neck(P),8),hair(P),2.5)

ARM=[(105,301,-34),(124,377,-39),(140,409,-42),(150,438,-34),
     (158,461,-24),(171,500,-11),(176,524,-4)]
ARR=[25,23,24,25,22,15.7,15]
def arms(P):
    Q=mir(P);d=chain(Q,ARM,ARR,4)
    axis=np.array(J["upperarm"][1])-J["upperarm"][0]
    t=sum((p-a)*u for p,a,u in zip(Q,J["upperarm"][0],axis))/(axis@axis)
    radial=np.sqrt(sum((p-a-u*t)**2 for p,a,u in zip(Q,J["upperarm"][0],axis)))
    dome=(radial-29*S(.49,.66,t))*.6-90*S(.7,1.25,t)
    d=smax(smax(d,(.49-t)*120,1),dome,1.5)
    d=smin(d,ell(Q,(180,552,4),(16,29,31)),8)
    fg=None
    for z,y0,y1,r in ((29,566,618,7.6),(14,568,623,8),(-1,567,617,7.6),(-15,565,609,6.6)):
        c=chain(Q,[(187,y0-12,z-4),(193,y0,z),(187,591,z+2),(174,y1-r,z+4)],[r+1,r,r-.2,r-.6],3)
        fg=c if fg is None else smin(fg,c,1)
    d=smin(d,fg,4)
    return smin(d,chain(Q,[(170,532,13),(159,548,28),(157,565,35),(156,579,40)],[11,8,7.7,6.5],4),6)

TOR=[(239,44,18,-53),(248,64,22,-56),(258,89,28,-60),(268,110,34,-66),
     (285,114,39,-74),(305,104,46,-80),(335,94,57,-81),(370,90,61,-76),
     (423,85,63,-68),(480,88.2,67,-70),(503,90.5,67,-74),(542,97,66,-76)]
SLEEVE=[(98.8,300,-34),(123,376,-37)]
def shirt_s(P):
    x,y,z=P;Q=mir(P);d=loft(P,TOR,2.25,capk=7)
    cut=(Q[0]-123)*.365+(y-377)*.931
    sl=cap(Q,*SLEEVE,29,30.3)
    sl=smax(sl-1.25*np.exp(-((cut+10)/2.5)**2),cut,1.6)
    return smin(d,sl,7)+S(388,470,y)*1.25*np.sin(x*.06+z*.02)*np.sin(y*.085+z*.045)
def shirt(P):
    x,y,z=P;ax=np.abs(x);b=shirt_s(P)
    hem=530+8*S(-22,60,z)-2*S(60,96,ax)
    d=b-1.5*S(10,7,ax)*S(25,45,z)*S(342,334,y)-1.1*np.exp(-((y-hem+6)/2)**4)
    # the shoulder tops are nearly flat, so a thin shell tears open there; keep them thick
    d=smax(d,-(b+4+18*S(325,295,y)*S(46,62,ax)),1.3)
    d=smax(d,y-hem,1.5)
    v=np.minimum((1.03*(302-y)-ax)*.8,z+1)
    d=smax(d,v,2)
    stand=loft(P,[(225,42,29,-53),(241,45,34,-56),(258,48,38,-58),
                  (272,53,41,-61)],2.15,capk=3)
    stand=smax(np.abs(stand)-2,v,2)
    stand_top=I(z,[-55,-35,-15,0,22,39],[225,231,239,247,260,274])
    stand=smax(stand,stand_top-y,2)
    stand=smax(stand,np.minimum(z-22,y-255),2)
    return smin(d,stand,2)

def collar_mesh():
    # One curved ribbon, from the back of the neck over both shoulders
    # to the two points. Each row gives the fold and the free edge.
    from scipy.interpolate import PchipInterpolator
    rows=np.array([
        [0,225,-54, 0,243,-60],
        [23,226,-49, 27,244,-57],
        [37,231,-34, 45,245,-44],
        [42,237,-19, 49,249,-27],
        [44,244,-4, 54,254,-7],
        [43,253,12, 58,261,10],
        [39,261,26, 61,271,26],
        [34,268,41, 62,280,34]],float)
    s=np.linspace(-7,7,39)
    path=PchipInterpolator(np.arange(len(rows)),rows)(np.abs(s))
    path[:,[0,3]]*=np.sign(s[:,None])
    # Slightly eased edges, rounded over the fold, dark at the return.
    profile=np.array([(0,0),(.045,1.35),(.24,2.4),(.56,2.4),(.93,1.9),
                      (.99,1.3),(1,0),(.97,-1.5),(.55,-2),(.04,-1.6)])
    a,b=path[:,:3],path[:,3:]
    t,h=profile.T
    center=a[:,None,:]*(1-t[None,:,None])+b[:,None,:]*t[None,:,None]
    n=np.cross(b[:,None,:]-a[:,None,:],np.gradient(center,axis=0))
    n/=np.linalg.norm(n,axis=2,keepdims=True)
    xyz=center+n*h[None,:,None]
    # Keep the whole strip above the shirt through the shoulder turn.
    for _ in range(4):
        p=xyz.reshape(-1,3).T
        dist=shirt_s(p)
        grad=np.array([shirt_s(p+e[:,None])-shirt_s(p-e[:,None]) for e in np.eye(3)])
        grad/=np.maximum(np.linalg.norm(grad,axis=0),.01)
        lift=np.clip(3.5-dist.reshape(len(s),len(t))[:,6],0,5)
        xyz+=grad.T.reshape(xyz.shape)[:,6:7]*lift[:,None,None]*t[None,:,None]
    count=len(t)
    f=[]
    for i in range(len(s)-1):
        for j in range(count):
            u=i*count+j
            v=i*count+(j+1)%count
            f.extend([(u,v,v+count),(u,v+count,u+count)])
    for j in range(1,count-1):
        last=(len(s)-1)*count
        f.extend([(0,j+1,j),(last,last+j,last+j+1)])
    param=np.stack(np.broadcast_arrays(s[:,None],t,h),axis=-1)
    return xyz.reshape(-1,3),np.array(f),param.reshape(-1,3)
def shorts(P):
    Q=mir(P);x,y,z=P
    a=loft(P,[(517,85,40,-62),(530,89,52,-68),(537,91,59,-70),(555,94,57,-68),
              (575,96,53,-61),(586,89,47,-51),(591,64,30,-36)],2.35,capk=5)
    l=loft(Q,[(558,42,51,-60,51),(587,46,52,-56,51),
              (603,47,51,-55,52),(655,46,51,-55,55)],2.25,capk=3)
    b=smin(a,l,6)+.7*np.sin(x*.09+y*.08)*np.sin(z*.05+y*.06)
    hem=640-7*S(63,103,Q[0])
    d=b-1.1*np.exp(-((y-hem+5)/2)**4)
    return smax(smax(d,y-hem,1.5),np.minimum(-(l+4),y-599+0*x),2)

LEG=[(624,10,10,-20,54),(631,30,30,-39,54),(637,36.6,39,-45,54),(660,33.8,34,-43,54),
     (680,30.5,28,-40,54.5),(704,28.3,24,-41,56),(725,26,17,-49,60),
     (740,27,10,-55,61),(771,30.6,5,-62,62.5),(786,30.5,3,-62,62.5),
     (803,28,-1,-60,63.3),(828,22.5,-4,-55,65.1),(855,18,-4,-51,66),
     (875,17.6,-1,-51,66.5),(890,19,7,-52,67),(912,18,9,-51,67)]
def legs(P):
    Q=mir(P)
    return smin(loft(Q,LEG,2.05,capk=5),ell(Q,(55,696,15),(16,15,10)),6)

def sole_y(z):
    return 954-19*S(55,-41,z)-7*S(54,85,z)

def flips(P):
    x,y,z=mir(P)
    w=x-68-.18*(z+25)-.15*np.maximum(z-21,0)
    # Heel is slightly raised in the studio view. Preserve a level contact
    # patch across the forefoot, with a small rocker at the toe.
    base=sole_y(z)
    q=[w,z,y-base]
    rows=[(-65,6,-10,-28),(-60,16,-6,-42),(-45,21,-5,-49),
          (-20,22,-5,-47),(0,22,-5,-54),(17,20,-5,-58),
          (36,24,-5,-53),(64,25,-5,-44),(78,20,-5,-39),(85,6,-9,-31)]
    upper=loft(q,rows,3,capk=3)
    sole=loft(q,[(u,r+.8,0,-7.5) for u,r,_,_ in rows],6,capk=2)
    tongue=ell([w,y,z],(0,897,18),(11,15,14))
    return smin(sole,smin(upper,tongue,4),.8)

def shades():
    # Round tubes for the retainer, temples, bridge and the two curved lenses.
    verts=[];faces=[];params=[]
    def tube(path,r,material,n=8):
        a=np.asarray(path,float)
        t=np.gradient(a,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
        u=np.cross(t,[0,0,1]);u/=np.linalg.norm(u,axis=1)[:,None]
        v=np.cross(t,u)
        start=len(verts)
        for i,(p,h) in enumerate(zip(a,r)):
            for j in range(n):
                theta=2*np.pi*j/n
                point=p+np.cos(theta)*h*u[i]+np.sin(theta)*(1.55 if material==3 else h)*v[i]
                if material==3:
                    # Angle the glass back to the chest, with its top embedded in the rim.
                    point[2]+=2.15-.77*(point[1]-p[1])
                verts.append(point);params.append((material,i/(len(a)-1),np.cos(theta)))
                if i:
                    k=start+i*n+j;l=start+i*n+(j+1)%n
                    faces.extend([(k-n,l-n,l),(k-n,l,k)])
        end=start+(len(a)-1)*n
        for j in range(1,n-1):
            faces.extend([(start,start+j+1,start+j),(end,end+j,end+j+1)])
    for s in (-1,1):
        def half(path,r,m,n=8):tube(np.array(path)*[s,1,1],r,m,n)
        half([(37,229,-36),(40,235,-19),(40,243,-4),(41,250,9),(39,262,21),(32,271,37),(31,285,43),
              (32,297,48),(35,309,58)],[1.9]*9,1)
        half([(35,308,58),(36,320,63),(36,338,69),(35,354,76),(34,356,77)],
             [1.55,1.75,1.9,2.2,2.5],2)
        half([(0,361,69),(8,360.5,69),(19,359,71),(30,356,75),(35,355,77)],
             [1.6,1.6,1.6,1.8,2.2],2)
        half([(4,364,66),(7,365,64),(14,365,64),(23,363,66),(30,361,69),(34,358,73)],
             [1,3.9,5.5,6,5,1.5],3,12)
    return np.array(verts),np.array(faces),np.array(params)

PARTS=dict(ears=(ears,(46,125,-36),(76,186,9),.85),head=(head,(-83,26,-93),(83,329,99),1.55),
 glasses=None,shirt=(shirt,(-165,215,-90),(165,547,88),1.8),
 arms=(arms,(65,305,-80),(211,640,58),1.5),shorts=(shorts,(-112,505,-80),(112,647,68),1.9),
 legs=(legs,(8,603,-70),(105,921,52),1.7),flips=(flips,(30,867,-74),(137,960,97),1.15))
def one(n):
    if n=='glasses':
        v,f,params=shades()
        np.savez('m_glasses.npz',v=v,f=f,params=params)
        return n,len(v)
    if n=='shirt':
        vc,fc,params=collar_mesh()
        np.savez('m_flaps.npz',v=vc,f=fc,params=params)
    F,lo,hi,s=PARTS[n];v,f=mesh(F,lo,hi,s)
    if n=='head':
        # The neck, face and hair form one exterior surface. Discard the
        # closed air pockets trapped between the nape and side locks.
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import connected_components
        edges=np.vstack([f[:,[0,1]],f[:,[1,2]]])
        graph=coo_matrix((np.ones(len(edges)),edges.T),shape=(len(v),len(v)))
        _,labels=connected_components(graph,directed=False)
        keep=labels==np.bincount(labels).argmax()
        f=(np.cumsum(keep)-1)[f[keep[f[:,0]]]]
        v=v[keep]
    if n in('arms','legs','flips','ears'): v2=v*[-1,1,1];f2=f[:,::-1]+len(v);v=np.vstack([v,v2]);f=np.vstack([f,f2])
    np.savez(f'm_{n}.npz',v=v,f=f);return n,len(v)
# skeleton: start and end of each bone, in the same units. Left side only, mirrored for the right.
J=dict(root=[(0,552,-4),(0,536,-4)],hips=[(0,536,-4),(0,466,-4)],
       spine=[(0,466,-4),(0,402,-6)],chest=[(0,402,-6),(0,260,-13)],
       neck=[(0,260,-13),(0,215,-10)],head=[(0,215,-10),(0,32,0)],
       upperarm=[(101,300,-34),(145,414,-41)],forearm=[(145,414,-41),(176,521,-5)],
       hand=[(176,521,-5),(186,577,7)],thigh=[(49,553,-4),(56,702,-7)],
       shin=[(56,702,-7),(66,878,-27)],foot=[(66,878,-27),(91,936,48)])
if __name__=='__main__':
    from multiprocessing import Pool
    t=time.time();names=sys.argv[1:] or list(PARTS)
    with Pool(4) as p:
        for r in p.imap_unordered(one,names):print(*r,round(time.time()-t,1))
