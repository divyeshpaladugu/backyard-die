import numpy as np,sys,time
from sdf import *
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mir=lambda P:[np.abs(P[0]),P[1],P[2]]
I=np.interp
# x right, y down from the top of the picture, z towards the viewer.
# Profile through the cheeks, lips, jaw and the underside of the chin.
def skull(P):
    Q=mir(P)
    d=loft(P,[(66,46,55,-46),(90,61,70,-63),(110,63,74,-65),
      (126,62,76,-63),(144,60,72,-59),(160,60,74,-54),(177,58,73,-46),
      (193,56,76,-36),(205,52,74,-27),(216,46,77,-12),
      (224,38,76,11),(232,24,66,35),(236,12,57,45)],1.77+.05*S(10,55,Q[2])+.14*S(193,216,Q[1]),capk=6)
    d=smin(d,ell(Q,(23,130,62),(20,9,9)),6)
    d=smax(d,-ell(Q,(25,145,77),(18,10,13)),4)
    d=smin(d,ell(Q,(24,145,55),(14,10,10)),3)
    d=smin(d,ell(Q,(27,165,47),(17,19,12)),12)
    nose=chain(P,[(0,134,70),(0,152,75),(0,169,83)],[5,7,11.5],4)
    nose=smin(nose,ell(Q,(10,170,79),(8,7,9)),4)
    d=smin(d,nose,5)
    d=smin(d,ell(Q,(7,185,72),(17,10,7)),5)
    d=smin(d,ell(P,(0,193,75),(21,2.7,5)),1.5)
    d=smin(d,ell(P,(0,197,74),(18,3,5)),1.5)
    return smin(d,ell(P,(0,218,64),(26,14,15)),6)

def ears(P):
    x,y,z=P
    q=[x+.11*(y-153)+.13*(z+12),y,z]
    d=ell(q,(66.5,161,-12),(9.7,20,16.5))
    d=smin(d,ell(q,(65,176,-9),(7,9,10)),4)
    d=smax(d,-ell(q,(76,160,-11),(6,14,10.5)),2)
    return smin(d,ell(q,(72,163,-1),(3,6,4)),2)
def neck(P):
    return loft(P,[(174,42,23,-55),(216,46,44,-58),(229,46,49,-59),(236,47,47,-59),(243,48,36,-60),
      (251,49,32,-63),(271,57,44,-67),(302,76,60,-72),(340,81,68,-79)],2.15,capk=7)
def head(P):return smin(skull(P),neck(P),13)

# The visor slopes from the forehead to the short adjustment strap.
def band(P):
    x,y,z=P
    top=96-.42*z+3*S(42,75,z)+6*S(-66,-80,z)
    bottom=124-.38*z+12*S(12,68,z)+5*np.exp(-((z-29)/17)**2)+3*S(-64,-80,z)
    p=2-.26*S(0,26,z)
    r=(np.abs(x/69)**p+np.abs((z+5)/75)**p)**(1/p)*74-74
    return r,top,bottom

def hair(P):
    x,y,z=P
    a=np.arctan2(x,-z-8)
    # Wavy furrows travel around the crown and flow down the back.
    wave=2.7*np.sin(18*a+.078*y+1.1*np.sin(.145*y+3*a))+1.4*np.cos(33*a-.14*y)+1.6*np.sin(.18*y+7*a)
    crown=loft(P,[(37,11,26,-16),(40,25,40,-32),(47,44,57,-46),(64,62,68,-64),
      (82,73,67,-80),(99,75,66,-86),(113,72,57,-89),(128,68,44,-87),
      (141,67,27,-79),(156,65,15,-72),(172,55,9,-67)],2.1,capk=5)
    crown+=wave*S(35,57,y)
    # The upper locks are swept back off the temples.
    crown+=S(0,43,z)*S(0,44,np.abs(x))*10
    crown-=S(-10,-66,z)*S(13,60,np.abs(x))*7
    tail=loft(P,[(122,58,8,-70),(145,68,-7,-73),(162,78,-8,-76),
      (181,81,-8,-86),(194,81,-12,-94),(208,91,-12,-96),(224,90,-15,-97),
      (234,84,-20,-96),(245,66,-49,-94),(254,33,-72,-93),(257,15,-77,-87)],1.95,capk=5)
    tail+=S(10,65,np.abs(x))*S(-42,-85,z)*6+wave*1.12+1.6*np.cos(25*a+1.3*np.sin(.17*y+3*a))
    # Expose the ears and bring a narrow sideburn down in front.
    d=smin(crown,tail,7)
    d=smax(d,-ell(mir(P),(73,162,-11),(16,21,18)),3)
    d=smin(d,ell(mir(P),(60,138,12),(5,22,8)),3)
    r,t,b=band(P)
    d=smax(d,np.minimum(np.minimum(y-t+1,b-y+1),r+2),3)
    # Little hooks at the cowlick and escaping over the visor.
    for path,width in [
        ([(-15,47,8),(-24,39,7),(-25,34,7),(-18,33,6)],[5,3,1.7,1]),
        ([(0,45,0),(12,39,8),(16,34,12),(14,33,13)],[5,3,1.7,1]),
        ([(-10,56,59),(-6,62,70),(-5,72,75),(0,78,77)],[8,6,4,1.3]),
        ([(14,54,60),(17,63,67),(24,69,72),(26,77,72)],[8,6,4,1.1]),
        ([(-32,63,48),(-37,72,54),(-38,79,56)],[7,4,1.2])]:
        d=smin(d,chain(P,path,width,2),2)
    # Layered locks break up the contour around the ears and lower edge.
    for path,width in [
        ([(62,149,-33),(73,158,-37),(80,162,-37),(84,157,-36)],[8,7,4,1]),
        ([(66,162,-37),(72,174,-37),(78,182,-36),(85,180,-34)],[10,8,5,1]),
        ([(68,182,-40),(73,196,-37),(83,204,-41),(92,206,-42),(96,201,-41)],[10,9,8,4,1]),
        ([(71,199,-39),(79,214,-39),(87,225,-42),(90,221,-46)],[10,9,6,2]),
        ([(54,194,-33),(57,206,-25),(66,216,-25),(62,229,-32),(70,237,-37)],[9,9,8,7,2]),
        ([(40,199,-35),(50,216,-21),(47,226,-26),(52,234,-32)],[10,8,7,3]),
        ([(52,182,-71),(58,192,-83),(59,202,-80),(64,211,-83),(55,224,-81)],[7,8,7,9,4])]:
        d=smin(d,chain(mir(P),path,width,3),2)
    # A forward turn at the bottom frames the jaw in three-quarter view.
    curl=chain(mir(P),[(68,194,-36),(75,204,-18),(74,216,-13),(80,225,-19),(76,233,-23)],[10,8,8,7,3],3)
    return smin(d,curl,3)
def brim_y(x,z):
    a=(x/64)**2
    return 96+.205*(z-72)+a*(32+5*a)+4*S(90,115,z)*a
def hat(P):
    x,y,z=P
    r,t,b=band(P)
    d=smax(np.abs(r+1)-3.5,np.maximum(t-y,y-b),2)
    # Retaining loops on the strap.
    loop=smax(np.abs(x-35)-4,np.abs(y-(t+b)*.5)-11,2)
    loop=np.minimum(loop,smax(np.abs(x+38)-3,np.abs(y-(t+b)*.5)-11,2))
    d=np.minimum(d,smax(loop,np.maximum(np.abs(r-1)-4,z+50),1.5))
    a=np.abs(x/64)
    rim=124-18*a**2-14*a**4-26*a**8-20*a**14
    outer=np.maximum(np.abs(x)-64,(z-rim)/np.hypot(1,(36*a+56*a**3+208*a**7+280*a**13)/64))
    br=smax(smax(np.abs(y-brim_y(x,z))-(3.2-1.25*S(-9,0,outer)),outer,1.6),55-39*a*a-z,2)
    return smin(d,br,2)

# Measured outside and inside edges of the forearm, including its forward bend.
def arms(P):
    Q=mir(P)
    d=loft(Q,[(326,28,-10,-70,131),(380,33,-6,-74,148),(405,35,-9,-72,159),
      (426,34,-9,-74,168),(450,34,0,-66,175),(470,33,4,-58,180),(490,28,8,-47,187),
      (510,23,13,-39,194),(532,21,19,-28,198),(559,19,25,-24,201)],2,capk=6)
    axis=np.array(J["upperarm"][1])-J["upperarm"][0]
    t=sum((p-a)*u for p,a,u in zip(Q,J["upperarm"][0],axis))/(axis@axis)
    radial=np.sqrt(sum((p-a-u*t)**2 for p,a,u in zip(Q,J["upperarm"][0],axis)))
    d=smax(d,(.49-t)*143,1)
    d=smax(d,(radial-37*S(.49,.68,t))*.6,1.5)
    d=smin(d,ell(Q,(205,563,6),(20,34,34)),11)
    fg=None
    for i,(z,y0,y1,r) in enumerate(((31,574,620,9),(16,578,623,9.5),(1,576,619,9),(-14,573,610,8.5))):
        c=chain(Q,[(212,y0-11,z*.93),(218,y0+5,z),(209,y1-16,z+1),(189+i*3,y1,z+2)],[r+2,r,r-1,r-2],4)
        fg=c if fg is None else smin(fg,c,1.4)
    d=smin(d,fg,5)
    return smin(d,chain(Q,[(193,546,19),(180,562,32),(177,583,36),(174,593,37)],[15,10,8,7.5],6),7)

TOR=[(231,49,19,-59),(245,93,31,-75),(260,126,43,-82),(278,132,57,-91),(303,119,67,-99),(330,111,76,-101),(355,111,83,-101),(390,113,90,-98),(418,112,96,-95),(450,114,99,-92),(485,113,98,-94),(510,115,96,-98),(530,120,94,-100),(551,122,93,-100),(562,122,92,-99)]
SLEEVE=[(115,301,-40),(150,391,-42)]
def shirt_s(P):
    Q=mir(P);x,y,z=Q
    d=loft(P,TOR,1.6+.65*S(248,273,y)+.48*S(0,-35,z)*S(285,250,y),capk=10)
    d=smin(d,cap(Q,(58,268,-26),(115,300,-39),27,39),14)
    sl=cap(Q,*SLEEVE,41,39)
    cut=(x-150)*.338+(y-394)*.941
    sl=smax(sl,cut,2)
    w=1.4*np.sin(y*.06+1.4*np.sin(x*.035)+z*.02)*np.sin(x*.045+z*.03+.6)*S(380,470,y)
    return smin(d,sl,6)+w
def shirt(P):
    x,y,z=P;ax=np.abs(x);b=shirt_s(P)
    hem=554-9*(ax/123)**2
    cutarm=(ax-150)*.338+(y-394)*.941
    d=b-2*S(12,10,ax)*(z>0)*S(325,320,y)-1.2*np.exp(-((y-hem+5)/2)**4)
    d=smax(d,-(b+5+18*S(310,280,y)*S(52,68,ax)),1.5)  # nearly flat on top, so a thin shell tears open
    d=smax(d,y-hem,2)
    d=np.where((cutarm>-12)&(ax>110),smax(d,-cap([ax,y,z],(110,304,-40),(170,426,-42),33,35),1.5),d)
    v=np.minimum((48*(293-y)/58-ax)*.8,z+2);d=smax(d,v,2)
    d=smax(d,np.minimum(236-y,54-ax*.8),3)
    stand=loft(P,[(213,48,25,-60),(228,51,29,-62),(248,55,36,-66),(262,63,43,-70)],2.15,capk=3)
    stand=smax(np.abs(stand)-2.3,v,2)
    stand_top=I(z,[-65,-38,-18,0,20,40],[214,219,223,229,237,253]).astype('f4')
    return smin(d,smax(stand,stand_top-y,2),2)

def collar_mesh():
    # One curved ribbon, from the back of the neck over both shoulders
    # to the two points. Each row gives the fold and the free edge.
    from scipy.interpolate import PchipInterpolator
    rows=np.array([
        [0,213,-64, 0,235,-72],
        [29,214,-58, 34,236,-66],
        [49,217,-43, 55,237,-51],
        [52,222,-23, 63,240,-32],
        [52,228,-5, 65,244,-10],
        [50,237,16, 70,246,14],
        [47,247,30, 74,256,30],
        [43,256,44, 75,274,46]],float)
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
    a=loft(P,[(525,110,79,-86),(555,118,84,-94),(585,120,78,-87),
              (603,122,72,-79),(614,113,62,-66),(621,77,35,-43)],2.28,capk=6)
    l=loft(Q,[(579,54,68,-70,62),(607,60,70,-76,61),
              (628,61,68,-72,63),(658,58,64,-68,67),(683,54.5,60,-64,70),(714,53,55,-60,71)],2.25,capk=3)
    b=smin(a,l,7)+.9*np.sin(x*.06+y*.05)*np.sin(z*.05+y*.03)
    hem=707-6*S(77,128,x)
    d=smax(b-1.3*np.exp(-((y-hem+6)/3)**4),y-hem,2)
    d=smax(d,np.minimum(-(l+5),638-y+0*x),2)
    # Pouch and folded flap follow the round outside face of each leg.
    bag=smax(np.abs(z+6)-35,np.abs(y-647)-34,7)
    flap=smax(np.abs(z+6)-36,np.abs(y-621)-12,5)
    pocket=np.minimum(smax(b-5,bag,3),smax(b-6,flap,2))
    return smin(d,smax(pocket,98-x,3),1.5)

# The thigh starts just inside the hem. Higher up it came through the shorts in a deep crouch.
LEG=[(674,11,16,-16,68),(682,33,37,-38,68),(690,38.5,44.5,-46,68),(707,39,45,-47,68),(725,37,35,-48,69),
     (741,35,29,-54,72),(756,35,21,-62,75),(784,39,15,-70,77),
     (800,38,12,-69,77),(825,31,6,-64,78),(852,24,3,-59,80),
     (873,22.5,9,-58,80.5),(897,24,13,-61,80),(929,24,9,-64,80)]
A=np.radians(11)
def fc(Q):
    x=Q[0]-79;z=Q[2]+56;return x*np.cos(A)-z*np.sin(A)*1.0,(x*np.sin(A)+z*np.cos(A))*1.06
def footb(Q):
    w,u=fc(Q);d=loft([w,u,-Q[1]],[(-14,20,-900,-938),(5,26,-885,-943),(40,23,-890,-943),(65,24,-899,-943),(90,30,-905,-943),(115,35,-913,-943),(128,35,-919,-943)],2.3,capk=12)
    for i,(tw,tu,r) in enumerate(((-26,140,12.5),(-7,141,9.5),(9,137,8.8),(23,130,8.2),(34,121,7.6))): d=smin(d,cap([w,Q[1],u],(tw,932,tu-18),(tw,934,tu),r,r*.95),2.5)
    return d
def legs(P):
    Q=mir(P);d=loft(Q,LEG,2.1,capk=5);d=smin(d,ell(Q,(71,723,28),(24,20,10)),14);return smin(d,footb(Q),12)
def flips(P):
    Q=mir(P);w,u=fc(Q);y=Q[1]
    hw=I(u,[-22,-10,20,60,100,130,150,158],[14,27,29,33,39,41,35,20]).astype('f4')
    t=np.clip(u,8,118);r=np.sqrt(np.maximum(np.abs(w)-hw+18,0)**2+np.where(u<8,(u-8)*.62,np.maximum(u-118,0)*.45)**2)-18
    sole=smax(r,np.abs(y-946.75)-6.75,3)
    sole=np.maximum(sole,y-954+3*S(113,32,u))
    f=footb(Q);p0=(-16.5,126);ds=9e3
    for e,ey in((-31,44),(33,44)):
        ax,az=e-p0[0],ey-p0[1];t=np.clip(((w-p0[0])*ax+(u-p0[1])*az)/(ax*ax+az*az),0,1);k=np.sqrt((w-p0[0]-t*ax)**2+(u-p0[1]-t*az)**2)-(5.1+4*t);ds=np.minimum(ds,k)
    st=smax(smax(np.abs(f-1.5)-2.6,ds,2),y-940,2)
    return np.minimum(sole,st)
PARTS=dict(ears=(ears,(52,132,-35),(84,193,15),.8),
 head=(head,(-88,60,-89),(88,348,103),1.55),
 hair=(hair,(-106,25,-113),(106,265,82),1.45),
 hat=(hat,(-80,54,-97),(80,171,132),1.05),
 shirt=(shirt,(-201,205,-115),(201,568,112),1.9),
 arms=(arms,(64,300,-86),(244,644,58),1.6),
 shorts=(shorts,(-146,516,-108),(146,720,100),2.05),
 legs=(legs,(15,641,-81),(160,948,110),1.7),
 flips=(flips,(20,868,-90),(166,960,112),1.4))
def one(n):
    if n=='shirt':
        vc,fc,params=collar_mesh()
        np.savez('m_flaps.npz',v=vc,f=fc,params=params)
    F,lo,hi,s=PARTS[n];v,f=mesh(F,lo,hi,s)
    if n in('arms','legs','flips','ears'): v2=v*[-1,1,1];f2=f[:,::-1]+len(v);v=np.vstack([v,v2]);f=np.vstack([f,f2])
    np.savez(f'm_{n}.npz',v=v,f=f);return n,len(v)
# skeleton: start and end of each bone, in the same units. Left side only, mirrored for the right.
J=dict(root=[(0,589,-4),(0,566,-4)],hips=[(0,566,-4),(0,487,-2)],spine=[(0,487,-2),(0,387,-8)],
 chest=[(0,387,-8),(0,255,-15)],neck=[(0,255,-15),(0,214,-12)],head=[(0,214,-12),(0,32,0)],
 upperarm=[(111,299,-40),(166,422,-42)],forearm=[(166,422,-42),(199,531,-5)],hand=[(199,531,-5),(206,592,11)],
 thigh=[(62,588,-3),(72,738,-11)],shin=[(72,738,-11),(80,874,-26)],foot=[(80,874,-26),(105,940,46)])
if __name__=='__main__':
    from multiprocessing import Pool
    t=time.time();names=sys.argv[1:] or list(PARTS)
    with Pool(4) as p:
        for r in p.imap_unordered(one,names):print(*r,round(time.time()-t,1))
