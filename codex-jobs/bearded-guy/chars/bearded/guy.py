import numpy as np,sys,time
from sdf import *
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mir=lambda P:[np.abs(P[0]),P[1],P[2]]
I=np.interp
# units: pixels of the picture. x sideways from the middle, y down, z toward the front.
def hatline(z): return I(z,[-90,-78,15,80,90],[152,149,112,88,86]).astype('f4')
def skull(P):
    Q=mir(P)
    d=loft(P,[(50,50,55,-60),(100,64,83,-72),(122,67,86,-74),
              (140,65,84,-71),(160,65,81,-66),(180,66,78,-57),
              (200,60,76,-45),(228,46,70,-20),(246,27,57,10)],1.95+1.12*S(-10,45,Q[2]),capk=12)
    # Brow ridge, recessed orbits, forward cheek planes.
    d=smin(d,ell(Q,(27,124,80),(25,8,10)),8)
    d=smax(d,-ell(Q,(29,140,92),(19,10,14)),6)
    d=smin(d,ell(Q,(28,140,67),(15,11,14)),3)
    d=smin(d,ell(Q,(35,160,63),(23,19,15)),12)
    nose=chain(P,[(0,132,76),(0,148,80),(0,166,90)],[5,8,12.5],6)
    nose=smin(nose,ell(Q,(11,167,85),(8,7,10)),5)
    d=smin(d,nose,6)
    d=smin(d,ell(Q,(6,175,76),(15,14,10)),7)
    return d

def ears(P):
    # A curved helix, inset bowl and rounded lobe. Both shells overlap
    # the head. They retain a separate paint region after simplification.
    x,y,z=P
    z=z+6
    q=[x+.11*(y-146)+.12*(z-3),y,z]
    d=ell(q,(71,152,4),(8.9,22,14.2))
    d=smin(d,ell(q,(70,167,7),(6.6,10.2,9)),4)
    d=smax(d,-ell(q,(80.5,152,5),(5.8,15,9.4)),2)
    return smin(d,ell(q,(76,155,13),(3,6,3.5)),2)
def beard(P):
    x,y,z=mir(P)
    # The leading edge recedes beneath the lower lip and rolls under the chin.
    core=[x,y,z+S(201,218,y)*S(44,76,z)*8]
    d=loft(core,[(171,47,72,15),(181,62,81,8),(195,68,79,1),(198,68,80,1),
              (205,68,87,0),(220,65,94,6),(234,58,97,16),
              (246,49,96,29),(255,36,91,45),(261,22,84,57),
              (263,10,76,66)],2.37,capk=5)
    # Broad sweeps on the side of the jaw and separate curved chin locks.
    side=loft(P,[(109,67,30,-8),(145,68,32,-6),(171,68,46,-5),
                 (188,69,54,-3),(204,68,56,0),(219,63,51,6),
                 (233,54,47,16),(242,41,44,28)],2.4,capk=6)
    d=smin(d,smax(side,20-x,3),7)
    # The core stops behind the locks, leaving broad channels between
    # them. Each clump narrows and sweeps inward independently.
    locks=[
        [(204,5,85,68,0),(216,14,93,65,0),(235,15,99,68,0),
         (248,12,96,68,0),(259,8,88,65,0),(264,3,79,69,0)],
        [(202,5,84,68,22),(216,12,91,65,24),(231,14,96,66,22),
         (245,14,94,66,18),(256,9,89,63,13),(260,3,80,66,9)],
        [(198,5,78,62,40),(213,12,86,58,43),(229,13,91,59,42),
         (242,14,89,54,36),(252,10,85,56,29),(258,3,75,62,22)],
        [(190,5,68,49,50),(207,10,74,43,52),(222,10,78,42,51),
         (235,10,77,39,47),(245,8,75,41,42),(252,3,64,51,36)],
        [(180,4,49,23,61),(197,8,56,19,61),(215,8,59,18,59),
         (229,8,58,24,55),(240,4,56,37,50)]]
    for rows in locks:
        d=smin(d,loft([x,y,z],rows,2.04,capk=4),3.2)
    # A pair of swept moustache lobes, broken at the centre.
    st=chain([x,y,z],[(4,185,84),(14,185,83),(25,194,72),(35,207,68)],[9.5,9,6,4],5)
    d=smin(d,st,4)
    return smin(d,ell(P,(0,201,79),(18,4.3,7.2)),1.5)

def hair(P):
    x,y,z=P
    d=loft(P,[(95,66,10,-78),(130,62,6,-82),(160,60,7,-78),(185,63,9,-81),(200,57,4,-77),(207,47,-34,-66)],1.39,capk=7)
    a=np.arctan2(x,-z+1e-3)
    d=np.maximum(d,np.where(y<hatline(z)+3,loft(P,HAT,2.25,capk=5)+5,-9))
    return d+S(148,185,y)*(2.8*np.sin(a*11+.05*y)*np.sin(y*.13+a*2.)+1.2*np.sin(a*23-y*.1))
def neck(P): return loft(P,[(185,48,30,-52),(215,51,34,-55),(240,56,42,-62),(262,66,45,-69),(290,95,62,-88),(340,100,84,-92),(360,90,80,-85)],2.2,capk=8)
def head(P):
    x,y,z=P
    # Tuck the cranium inside the cloth all the way around the crown.
    # the neck is its own piece, so the beard moves with the head and does not stretch down to the collar
    d=np.minimum(smin(skull(P),loft(P,[(170,44,26,-40),(196,47,28,-46),(214,34,18,-36)],2.2,capk=8),14),smin(beard(P),hair(P),4))
    lining=loft(P,HAT,1.8+1.1*S(-20,34,z),capk=4)+6
    return smax(d,np.minimum(lining,hatline(z)-y+2),2)
HAT=[(32,13,32,-20),(35,28,44,-28),(40,42,52,-38),(48,53,58,-52),
     (60,60,66,-66),(80,67,76,-80),(100,69,80,-86),(125,71,79,-89),(152,71,72,-82)]

def brim_y(x,z):
    a=(x/68)**2
    return 86+.098*(z-80)+30*(.25*a+.75*a**2.1)+3*a*np.exp(-((z-103)/19)**2)

def hat(P):
    x,y,z=P
    # Squared front panels and a more softly rounded back.
    b=loft(P,HAT,1.8+1.1*S(-20,34,z),capk=4)
    hl=hatline(z)
    seam=.8*np.exp(-(x/1.6)**2)*(z<10)+.7*np.exp(-((z+12)/1.6)**2)
    # The front band backs the visor, even where it curves down at the temples.
    band=hl+S(12,38,z)*np.maximum(0,brim_y(x,z)-hl)
    d=smax(b-seam,y-band,2)
    d=smax(d,-(b+4),1)
    hole=np.maximum(np.hypot(x,np.minimum(y-135,0)*1.25)-32,np.maximum(z+30,y-136))
    d=smax(d,-hole,2)
    # A rolled cord rises over the centre of the visor.
    rope=np.hypot(b-1,y-hl+7)-4.1
    d=smin(d,smax(rope,17-z,3),1)
    # Broad arc at the leading edge, narrowing to the two temples.
    a=np.abs(x/68)
    # Leading edge curves back around the sides. Its thin cross section
    # rounds over into a stiffer, thicker section at the base.
    rim=140-5*a**2-6*a**4-8*a**8-18*a**14
    outer=np.maximum(np.abs(x)-68,(z-rim)/np.hypot(1,(10*a+24*a**3+64*a**7+252*a**13)/68))
    inner=69-51*a**2-z
    thick=3.35-1.55*S(-14,0,outer)
    br=smax(smax(np.abs(y-brim_y(x,z))-thick,outer,1.8),inner,2)
    d=smin(d,br,2)
    return np.minimum(d,ell(P,(0,36,-20),(7.5,4,7.5)))
ARM=[(122,305,-38),(172,386,-42),(199,428,-40),(227,470,-26),(249,503,-12),(258,530,2)];ARR=[40,41,38,36.5,28,22]
def arms(P):
    Q=mir(P);d=chain(Q,ARM,ARR,10);d=smin(d,cap(Q,(250,512,-8),(262,538,8),23,22),10)
    # Close the upper arm inside the cuff, perpendicular to the humerus.
    axis=np.array(J["upperarm"][1])-J["upperarm"][0]
    t=sum((p-a)*u for p,a,u in zip(Q,J["upperarm"][0],axis))/(axis@axis)
    # Round the buried end into a dome with a small pole near mid-arm.
    radial=np.sqrt(sum((p-a-u*t)**2 for p,a,u in zip(Q,J["upperarm"][0],axis)))
    dome=(radial-42*S(.535,.71,t))*.6
    d=smax(d,(.535-t)*158,1)
    d=smax(d,dome,1.5)
    d=smin(d,ell(Q,(281,562,12),(20,33,41)),12)
    fg=None
    for z,y0,y1,r in((50,577,618,11.5),(30,580,625,12),(9,578,621,11.5),(-12,573,613,10.5)):
        c=chain(Q,[(286,y0-12,z*.9+1),(293,y0+18,z),(279,y1-2,z+1)],[r+1.5,r,r-1.5],5);fg=c if fg is None else smin(fg,c,1.5)
    d=smin(d,fg,6)
    return smin(d,chain(Q,[(264,532,18),(246,552,42),(243,572,54),(243,585,57)],[17,13.5,12.5,11],7),8)
TOR=[(236,60,30,-70),(250,101,42,-82),(265,128,52,-92),(290,136,68,-103),(320,123,84,-112),(350,123,94,-113),(400,124,111,-108),(450,126,130,-102),(480,128,135,-104),(510,128,135,-107),(550,131,130,-111),(600,131,128,-108)]
def shirt_s(P):
    Q=mir(P);d=loft(P,TOR,2.25,capk=10)
    d=smin(d,cap(Q,(50,272,-36),(119,310,-38),26,43),16)
    sl=chain(Q,[(117,307,-38),(179,398,-41)],[42,48],4)
    cut=(Q[0]-178)*.545+(Q[1]-400)*.838;sl=smax(sl,cut,2)
    x,y,z=P;w=1.5*np.sin(y*.06+1.4*np.sin(x*.035)+z*.02)*np.sin(x*.045+z*.03+.6)*S(380,470,y)
    return smin(d,sl,9)+w
def shirt(P):
    x,y,z=P;ax=np.abs(x);b=shirt_s(P)
    hem=548+40*np.sqrt(np.clip(1-(x/133)**2,0,1))
    cutarm=(ax-178)*.545+(y-400)*.838
    d=b-1.8*np.exp(-((ax-9)/2.2)**2)*0-2.0*S(13,10,ax)*(z>0)*S(330,345,y)-1.5*np.exp(-((y-hem+7)/3)**4)
    d=smax(d,-(b+5),1.5)
    d=smax(d,np.where(ax<150,y-hem,-9),2);d=np.where(cutarm>-14,smax(smax(d,-(chain([ax,y,z],[(122,304,-38),(200,427,-42)],[41,42],4)),1.5),-30,1),d)
    v=np.minimum((55*(336-y)/91-ax)*.8,z+2);d=smax(d,v,2)
    d=smax(d,np.minimum(238-y,60-ax*.8),3)
    # Stand under the fold joins the shoulders to the neck.
    stand=loft(P,[(216,55,32,-62),(231,60,39,-66),(248,69,44,-71),
                  (264,75,49,-73)],2.15,capk=3)
    stand=smax(np.abs(stand)-2.3,v,2)
    stand_top=I(z,[-65,-38,-18,0,20,40],[217,222,227,233,244,258]).astype('f4')
    stand=smax(stand,stand_top-y,2)
    return smin(d,stand,2)

def collar_mesh():
    # One curved ribbon, from the back of the neck over both shoulders
    # to the two points. Each row gives the fold and the free edge.
    from scipy.interpolate import PchipInterpolator
    rows=np.array([
        [0,213,-64, 0,235,-72],
        [29,214,-58, 34,236,-66],
        [49,217,-43, 55,237,-51],
        [58,222,-23, 68,240,-32],
        [60,228,-5, 74,244,-10],
        [59,237,19, 78,248,15],
        [58,249,41, 84,260,40],
        [57,262,59, 93,278,53]],float)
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
    a=loft(P,[(530,118,104,-92),(560,127,104,-99),(600,130,97,-93),(630,132,86,-78),(643,115,76,-66)],2.3,capk=8)
    l=loft(Q,[(605,58,84,-80,72),(640,65,81,-76,67),(665,64,78,-71,70),(700,62,75,-68,73)],2.35,capk=2)
    b=smin(a,l,9)+1.2*np.sin(x*.06+y*.05)*np.sin(z*.05+y*.03)
    hem=693-9*S(70,135,Q[0]);d=b-1.3*np.exp(-((y-hem+6)/3)**4);d=smax(d,y-hem,2)
    return smax(d,np.minimum(-(l+5),640-y+0*x),2)
# The thigh starts just inside the hem. Higher up it came through the shorts in a deep crouch.
LEG=[(660,12,22,-20,70),(668,38,50,-42,70),(676,46,60,-51,70),(700,46.5,62,-51,70.5),(725,43.5,51,-46,70.5),(750,39,43,-60,75.5),(785,43,23,-70,78.5),(803,42,18,-70,78.5),(825,36,13,-67,79.5),(850,28,8,-62,80.5),(875,24.5,5,-58,81),(905,27,9,-62,82),(930,26,6,-64,82)]
A=np.radians(13)
def fc(Q):
    x=Q[0]-81;z=Q[2]+58;return x*np.cos(A)-z*np.sin(A)*1.0,x*np.sin(A)+z*np.cos(A)
def footb(Q):
    w,u=fc(Q);d=loft([w,u,-Q[1]],[(-14,20,-900,-938),(5,26,-885,-943),(40,25,-871,-943),(65,26,-880,-943),(90,32,-892,-943),(115,36,-905,-943),(128,36,-912,-943)],2.3,capk=12)
    for i,(tw,tu,r) in enumerate(((-26,140,12.5),(-7,141,9.5),(9,137,8.8),(23,130,8.2),(34,121,7.6))): d=smin(d,cap([w,Q[1],u],(tw,932,tu-18),(tw,934,tu),r,r*.95),2.5)
    return d
def legs(P):
    Q=mir(P);d=loft(Q,LEG,2.1,capk=5);d=smin(d,ell(Q,(71,724,39),(26,22,14)),14);return smin(d,footb(Q),12)
def flips(P):
    Q=mir(P);w,u=fc(Q);y=Q[1]
    hw=I(u,[-22,-10,20,60,100,130,150,158],[14,27,29,33,39,41,35,20]).astype('f4')
    t=np.clip(u,8,118);r=np.sqrt(np.maximum(np.abs(w)-hw+18,0)**2+np.where(u<8,(u-8)*.62,np.maximum(u-118,0)*.45)**2)-18
    sole=smax(r,np.abs(y-947.5)-6.5,3)
    f=footb(Q);p0=(-16.5,126);ds=9e3
    for e,ey in((-31,44),(33,44)):
        ax,az=e-p0[0],ey-p0[1];t=np.clip(((w-p0[0])*ax+(u-p0[1])*az)/(ax*ax+az*az),0,1);k=np.sqrt((w-p0[0]-t*ax)**2+(u-p0[1]-t*az)**2)-(4.2+4*t);ds=np.minimum(ds,k)
    st=smax(smax(np.abs(f-1.5)-2.6,ds,2),y-940,2)
    return np.minimum(sole,st)
PARTS=dict(ears=(ears,(57,124,-27),(85,182,20),.8),neck=(neck,(-106,178,-98),(106,366,92),2.6),head=(head,(-90,28,-98),(90,366,112),1.6),hat=(hat,(-78,22,-98),(78,156,148),1.05),shirt=(shirt,(-236,200,-122),(236,596,146),2.0),
 arms=(arms,(20,250,-92),(312,656,80),1.8),shorts=(shorts,(-146,520,-108),(146,696,112),2.2),legs=(legs,(14,630,-84),(160,948,110),1.7),flips=(flips,(20,868,-90),(166,960,112),1.4))
def one(n):
    if n=='shirt':
        vc,fc,params=collar_mesh()
        np.savez('m_flaps.npz',v=vc,f=fc,params=params)
    F,lo,hi,s=PARTS[n];v,f=mesh(F,lo,hi,s)
    if n in('arms','legs','flips','ears'): v2=v*[-1,1,1];f2=f[:,::-1]+len(v);v=np.vstack([v,v2]);f=np.vstack([f,f2])
    np.savez(f'm_{n}.npz',v=v,f=f);return n,len(v)
# skeleton: start and end of each bone, in the same units. Left side only, mirrored for the right.
J=dict(root=[(0,600,0),(0,575,0)],hips=[(0,575,0),(0,500,0)],spine=[(0,500,0),(0,400,-5)],chest=[(0,400,-5),(0,262,-15)],neck=[(0,262,-15),(0,222,-8)],head=[(0,222,-8),(0,31,0)],
 upperarm=[(112,292,-38),(197,425,-41)],forearm=[(197,425,-41),(252,522,-2)],hand=[(252,522,-2),(287,590,14)],thigh=[(62,600,0),(74,735,3)],shin=[(74,735,3),(83,881,-28)],foot=[(83,881,-28),(108,940,45)])
if __name__=='__main__':
    from multiprocessing import Pool
    t=time.time();names=sys.argv[1:] or list(PARTS)
    with Pool(4) as p:
        for r in p.imap_unordered(one,names):print(*r,round(time.time()-t,1))
