import numpy as np,sys,time
from sdf import *
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mir=lambda P:[np.abs(P[0]),P[1],P[2]]
I=np.interp
# units: pixels of the picture. x sideways from the middle, y down, z toward the front.
# Cross sections measured at the chest, elbow, wrist and knuckles.
ARM=[(300,28,0,-68,117),(350,31,2,-73,130),(380,30.5,2,-72,134),
     (407,29,-6,-69,144),(424,30,-2,-70,149),(450,30,4,-61,152),
     (470,28,8,-52,155),(500,21,14,-36,161),(525,18,23,-24,164),
     (535,19,27,-19,163),(554,22,43,-20,160),(578,17,48,-16,166),(589,16,44,-11,165)]
def arms(P):
    Q=mir(P)
    d=loft(Q,ARM,2.1,capk=8)
    axis=np.subtract(*J['upperarm'][::-1])
    delta=[p-a for p,a in zip(Q,J['upperarm'][0])]
    t=sum(p*u for p,u in zip(delta,axis))/(axis@axis)
    radial=np.sqrt(sum((p-u*t)**2 for p,u in zip(delta,axis)))
    # Short, domed end concealed by the sleeve.
    d=smax(d,np.maximum(.7*(radial-41*S(.52,.70,t)-90*S(.71,.95,t)),(.52-t)*150),1)
    fingers=[]
    for z,y,r,off in [(40,625,7.3,0),(27,628,7.4,0),(14,624,7,2),(4,608,6,4)]:
        fingers.append(chain(Q,[(160,569,z-5),(170,582,z),(161,y-19,z+1),(141+off,y-3,z-3)],
                            [r+2,r+1,r,r-1],3))
    d=smin(d,np.minimum.reduce(fingers),5)
    thumb=chain(Q,[(154,542,21),(141,558,36),(135,577,42),(131,593,46)],[13,11,8,7],4)
    return smin(d,thumb,7)

# The thigh starts just inside the hem. Higher up it came through the shorts in a deep crouch.
LEG=[(611,12,18,-16,60.5),(619,36,44,-38,61),(627,42.5,53,-46,61.5),(643,43,55,-46,62),(675,37,47,-39,63),
     (693,34,42,-37,64),(709,32,37,-42,66),(734,31.5,26,-53,72),
     (760,34.5,20,-59,74.5),(777,34,16,-59,75),(802,30,9,-55,75.5),(827,23,6,-50,76)]
SOCK=[(799,32,12,-58,75.5),(808,30,11,-56,76.5),(838,24,8,-52,78),
      (862,21,7,-51,79.5),(882,22,10,-53,79),(907,20,6,-51,79)]
def legs(P):
    Q=mir(P);x,y,z=Q
    calf=loft(Q,LEG,2.06,capk=5)
    sock=loft(Q,SOCK,2.05,capk=1.3)
    return np.minimum(calf,sock-.65*np.exp(-((y-801)/1.6)**2))

# The shoes splay out slightly from the ankles.
def flips(P):
    x,y,z=mir(P)
    u=z+23
    w=x-80-.23*u-.005*np.maximum(-u,0)**2
    foot=[(-46,8,919,907),(-42,19,937,890),(-29,25,940,886),(3,26,942,890),
          (26,25,941,869),(53,27,941,883),(89,30,941,901),(110,30,941,907),
          (118,24,941,908),(124,9,939,916)]
    upper=loft([w,u,y],foot,2.55,capk=5)
    tongue=ell([w,u,y],(0,27,886),(19,18,19))
    upper=smin(upper,tongue,6)
    base=[(-46,9,945,935),(-44,18,947,930),(-32,25,948,929),(10,26,949,931),
          (45,28,951,934),(87,33,954,937),(109,33,954,937),(120,23,952,937),(125,8,948,938)]
    sole=loft([w,u,y],base,4,capk=2)
    return smin(sole,upper,1.5)

# Profile from the side. A broader front plane carries the brow and cheekbones.
def skull(P):
    Q=mir(P);x,y,z=Q
    d=loft(P,[(43,19,27,-31),(56,42,51,-50),(75,54,68,-61),
              (95,59,80,-69),(112,62,83,-71),(133,62,77,-72),
              (151,60,79,-58),(165,57,85,-49),(173,55,91,-42),
              (179,54,88,-38),(186,53,90,-30),
              (191,51,87,-23),(198,46,83,-8),(208,36,83,15),
              (218,24,81,37),(224,9,71,54)],2.02+.24*S(5,60,z)-.44*S(152,196,y)*S(26,56,z),capk=4)
    d=smin(d,ell(Q,(27,110,73),(19,7,6)),6)
    d=smin(d,ell(Q,(29,154,53),(23,19,13)),15)
    nose=chain(P,[(0,123,77),(0,141,81),(0,155,88)],[5,6.5,9.7],4)
    nose=smin(nose,ell(Q,(10,157,83),(6.5,6,9)),3)
    return smin(d,nose,5)

def ears(P):
    x,y,z=P
    q=[x+.13*(y-144)+.12*z,y,z]
    d=ell(q,(65,147,-4),(9,21.5,15))
    d=smin(d,ell(q,(63,159,2),(7,11,10)),3)
    d=smax(d,-ell(q,(74,144,-3),(6,15,10)),1.8)
    return smin(d,ell(q,(70,149,6),(3,5,4)),2)

def neck(P):
    return loft(P,[(166,37,34,-42),(196,43,46,-42),(220,43,42,-48),
        (241,47,36,-52),(258,50,46,-60),(286,58,61,-62),(308,59,55,-59)],2.08,capk=6)
def hatline(z):
    return I(z,[-80,-30,58,76,90],[136,124,98,94,93]).astype('f4')
HAT=[(32,15,17,-16),(35,25,34,-21),(40,38,46,-32),(50,50,61,-49),
     (64,58,72,-63),(80,63,77,-71),(96,65,81,-74),(120,66,81,-74),(141,66,79,-73)]
def crown(P):
    return loft(P,HAT,2.15,capk=3)
def head(P):
    x,y,z=P
    d=smin(skull(P),neck(P),9)
    return smax(d,np.minimum(crown(P)+5,hatline(z)-y+1),2)

def visor_y(x,z):
    return 134-.94*(z+74)+32*(x/60)**2+3*S(75,102,-z)-7*S(95,114,-z)
def hat(P):
    x,y,z=P
    b=crown(P)
    band=hatline(z)
    shell=smax(np.abs(b+1.85)-1.85,y-band,1.2)
    hole=np.maximum(np.hypot(x,np.minimum(y-79,0)*1.17)-30,42-z)
    shell=smax(shell,-hole,1)
    strap=smax(smax(np.abs(b+.5)-1.65,np.abs(y-85)-9,1),np.maximum(np.abs(x)-34,44-z),1)
    d=smin(shell,strap,.65)
    a=np.abs(x/61)
    outer=-z-113+31*a**2+4*a**6+28*a**20
    inside=z+70-40*a**2
    rim=np.maximum(np.maximum(outer/(1+5*a**10),inside),np.abs(x)-61)
    bill=smax(np.abs(y-visor_y(x,z))-3.25,rim,1.7)
    return np.minimum(smin(d,bill,1.7),ell(P,(0,33.5,-12),(6,1.9,6)))

TOR=[(222,48,18,-60),(230,66,29,-69),(240,94,37,-74),(253,119,47,-80),
     (272,125,59,-84),(298,117,67,-89),(328,106,77,-89),(356,102,78,-85),
     (414,97,82,-77),(460,99,83,-76),(493,102,83,-80),(535,108,83,-83),(544,108,82,-82)]
SL=[(250,6,-18,-46,109),(260,25,1,-64,108),(280,40,13,-75,106),
    (305,41,18,-79,112),(327,37,11,-78,120),(354,35,8,-78,130),(389,34,6,-77,137)]
def cuff(x,y,z):
    return y-382+.255*(np.abs(x)-100)+4*((z+36)/42)**2
def shirt_s(P):
    x,y,z=P;Q=mir(P)
    torso=loft(P,TOR,2.25,capk=7)
    arm=loft(Q,SL,2.12,capk=6)
    cut=cuff(x,y,z)
    arm=smax(arm-1.0*S(-13,-11,cut),cut,1.5)
    folds=1.4*np.sin(y*.115+np.sin(x*.06)+z*.03)*np.sin(x*.043+z*.05+.6)*S(390,495,y)
    return smin(torso,arm,7)+folds
def shirt(P):
    x,y,z=P;ax=np.abs(x)
    b=shirt_s(P)
    hem=535-8*(ax/108)**2-4*S(0,-65,z)
    b-=1.15*S(11,8,ax)*S(20,45,z)*S(334,322,y)
    b-=1.1*np.exp(-((y-hem+5)/3)**4)
    d=smax(b,-b-5-18*S(300,270,y)*S(46,62,ax),1)  # nearly flat on top, so a thin shell tears open
    d=smax(d,y-hem,1.5)
    # Leave the ends of the sleeves open.
    inner=loft(mir(P),[(337,29,2,-70,127),(395,29,2,-70,139)],2.1,capk=2)
    d=smax(d,np.minimum(-inner,cuff(x,y,z)+11),1)
    v=np.minimum(1.09*(278-y)-ax,z+6)
    return smax(d,v,2)

def collar_mesh():
    # One curved ribbon, from the back of the neck over both shoulders
    # to the two points. Each row gives the fold and the free edge.
    from scipy.interpolate import PchipInterpolator
    rows=np.array([
        [0,207,-48, 0,229,-69],
        [23,208,-43, 31,230,-61],
        [38,211,-29, 50,230,-44],
        [43,216,-12, 59,231,-21],
        [43,223,8, 67,235,9],
        [41,234,26, 66,246,31],
        [35,247,41, 63,260,47],
        [26,256,52, 59,269,55]],float)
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
    Q=mir(P);x,y,z=Q
    a=loft(P,[(504,98,68,-66),(530,104,78,-79),(557,107,75,-75),
              (578,109,71,-66),(594,106,68,-57)],2.27,capk=4)
    l=loft(Q,[(549,49,68,-69,57),(580,55,70,-66,55),(599,54,68,-60,57),
              (622,53,68,-56,60),(650,53,66,-55,62)],2.35,capk=3)
    b=smin(a,l,6)+.95*np.sin(x*.1+y*.065)*np.sin(z*.06+y*.04)
    hem=645-8*S(60,114,x)-4*S(15,-54,z)
    d=smax(b-1.1*np.exp(-((y-hem+5)/2.5)**4),y-hem,1.5)
    return smax(d,np.minimum(-l-5,608-y),1.5)

PARTS=dict(ears=(ears,(51,115,-24),(81,179,22),.8),head=(head,(-72,36,-86),(72,316,107),1.35),
    hat=(hat,(-74,25,-122),(74,190,88),1.0),shirt=(shirt,(-178,210,-98),(178,549,94),1.9),
    arms=(arms,(75,319,-90),(196,644,60),1.45),shorts=(shorts,(-124,499,-86),(124,655,89),1.9),
    legs=(legs,(9,590,-69),(125,916,69),1.5),flips=(flips,(32,860,-79),(155,962,112),1.3))
def one(n):
    if n=='shirt':
        vc,fc,params=collar_mesh()
        np.savez('m_flaps.npz',v=vc,f=fc,params=params)
    F,lo,hi,s=PARTS[n];v,f=mesh(F,lo,hi,s)
    if n in('arms','legs','flips','ears'): v2=v*[-1,1,1];f2=f[:,::-1]+len(v);v=np.vstack([v,v2]);f=np.vstack([f,f2])
    np.savez(f'm_{n}.npz',v=v,f=f);return n,len(v)
# skeleton: start and end of each bone, in the same units. Left side only, mirrored for the right.
J=dict(root=[(0,570,0),(0,544,0)],hips=[(0,544,0),(0,468,0)],
 spine=[(0,468,0),(0,380,0)],chest=[(0,380,0),(0,245,-12)],neck=[(0,245,-12),(0,201,-6)],head=[(0,201,-6),(0,32,0)],
 upperarm=[(113,285,-31),(148,417,-37)],forearm=[(148,417,-37),(164,526,0)],hand=[(164,526,0),(165,594,20)],
 thigh=[(57,570,0),(66,705,-3)],shin=[(66,705,-3),(79,879,-23)],foot=[(79,879,-23),(104,940,66)])
if __name__=='__main__':
    from accessories import eyewear
    eyewear()
    from multiprocessing import Pool
    t=time.time();names=sys.argv[1:] or list(PARTS)
    with Pool(4) as p:
        for r in p.imap_unordered(one,names):print(*r,round(time.time()-t,1))
