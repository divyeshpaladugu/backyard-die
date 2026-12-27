import numpy as np,sys,time
from sdf import *
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mir=lambda P:[np.abs(P[0]),P[1],P[2]]
I=np.interp
# units: pixels of the picture. x sideways from the middle, y down, z toward the front.
def hatline(z): return I(z,[-85,-78,15,80,90],[151,149,113,90,88]).astype('f4')
def skull(P):
    Q=mir(P);d=loft(P,[(50,50,55,-60),(100,64,84,-72),(122,66,86,-74),(140,66,82,-72),(160,66,80,-68),(180,65,80,-58),(200,62,80,-45),(230,50,74,-20),(250,30,60,10)],2.35,capk=12)
    d=smin(d,ell(Q,(27,124,80),(24,7,11)),9)
    d=smax(d,-ell(Q,(29,141,96),(17,9,14)),8)
    d=smin(d,ell(Q,(28.5,140,67),(15,12,15)),3)
    d=smin(d,ell(Q,(40,162,64),(22,20,16)),16)
    n=chain(P,[(0,136,82),(0,150,88),(0,162,90)],[6,8.5,12.5],8);n=smin(n,ell(Q,(12,165,86),(7.5,7,9)),5)
    d=smin(d,n,7)
    e=ell(Q,(74,153,-12-.0),(9,26,16));e=smax(e,-ell(Q,(84,151,-6),(8,17,9)),3);return smin(d,e,4)
def beard(P):
    Q=mir(P);x,y,z=P
    d=loft(P,[(168,60,58,8),(180,65,80,4),(200,69,93,2),(215,69,99,2),(230,65,101,8),(245,55,100,20),(256,41,94,36),(264,17,82,56)],2.25,capk=10)
    d=d+S(170,200,y)*1.3*np.sin(x*.32+2.2*np.sin(y*.05))*np.sin(y*.045+z*.06)
    side=loft(P,[(110,68,30,-6),(150,69,36,-4),(200,69,40,0)],2.4,capk=5)
    d=smin(d,smax(side,20-Q[0],3),6)
    d=smin(d,chain(Q,[(4,178,91),(20,182,90),(36,194,80)],[7.5,9.5,6],6),5)
    return smin(d,ell(P,(0,199,87),(20,4.5,9)),4)
def hair(P):
    x,y,z=P
    d=loft(P,[(95,66,10,-78),(130,68,4,-82),(160,68,-6,-86),(185,67,-16,-87),(200,62,-28,-83),(210,52,-42,-74)],2.3,capk=7)
    a=np.arctan2(x,-z+1e-3)
    d=np.maximum(d,np.where(y<hatline(z)+3,loft(P,HAT,2.25,capk=5)+5,-9))
    return d+S(148,185,y)*(3.4*np.sin(a*11+.05*y)*np.sin(y*.13+a*2.)+1.2*np.sin(a*23-y*.1))
def neck(P): return loft(P,[(185,48,30,-52),(215,51,34,-55),(240,56,42,-62),(262,72,50,-74),(290,95,62,-88),(340,100,84,-92),(360,90,80,-85)],2.2,capk=8)
def head(P): return np.minimum(smin(skull(P),neck(P),14),smin(beard(P),hair(P),4))
HAT=[(30,15,28,-22),(33,28,42,-31),(38,39,53,-42),(47,50,62,-55),(60,58,71,-66),(80,65,79,-78),(100,69,81,-85),(125,71,79,-88),(152,72,72,-82)]
def hat(P):
    x,y,z=P;b=loft(P,HAT,2.25,capk=5);hl=hatline(z)
    seam=.9*np.exp(-(x/1.6)**2)*(z<10)+.9*np.exp(-((z+12)/1.6)**2)
    d=smax(b-seam,y-hl,2);d=smax(d,-(b+4),1)
    hole=np.maximum(np.sqrt(x*x+np.where(y<134,(y-134)*1.25,0)**2)-32,np.maximum(z+30,y-136));d=smax(d,-hole,2)
    rope=np.sqrt((b-1)**2+(y-(hl-6))**2)-4.6+.7*np.sin(x*.75+y*.6);d=np.minimum(d,smax(rope,8-z,2))
    yb=92+26*np.abs(x/67)**2.1+.10*(z-85)-.0011*(z-85)**2*0;o=(np.sqrt((x/70)**2+(np.maximum(z-58,0)/82)**2)-1)*62
    br=smax(smax(np.abs(y-yb)-3.0,o,3),66-z,2);d=smin(d,br,2)
    return np.minimum(d,ell(P,(0,31,-24),(7.5,4,7.5)))
ARM=[(122,305,-38),(172,386,-42),(199,428,-40),(228,470,-26),(248,503,-12),(257,530,2)];ARR=[40,41,38,36.5,29,22]
def arms(P):
    Q=mir(P);d=chain(Q,ARM,ARR,10);d=smin(d,cap(Q,(246,512,-8),(262,538,8),24,22),10)
    d=smin(d,ell(Q,(280,562,12),(18,33,41)),12)
    fg=None
    for z,y0,y1,r in((50,577,618,11.5),(30,580,625,12),(9,578,621,11.5),(-12,573,613,10.5)):
        c=chain(Q,[(286,y0-12,z*.9+1),(292,y0+18,z),(279,y1,z+1)],[r+1.5,r,r-1.5],5);fg=c if fg is None else smin(fg,c,1.5)
    d=smin(d,fg,6)
    return smin(d,chain(Q,[(264,532,18),(246,552,42),(243,572,54),(243,585,57)],[17,13.5,12.5,11],7),8)
TOR=[(236,60,30,-70),(250,88,42,-82),(265,108,52,-92),(290,120,68,-103),(320,123,82,-110),(350,123,92,-112),(400,124,107,-107),(450,126,127,-102),(480,128,135,-104),(510,128,135,-105),(550,131,130,-109),(600,131,128,-108)]
def shirt_s(P):
    Q=mir(P);d=loft(P,TOR,2.25,capk=10)
    d=smin(d,cap(Q,(50,272,-36),(125,304,-38),26,45),16)
    sl=chain(Q,[(122,304,-38),(182,398,-41)],[45,48],4)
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
    # collar
    nb=smin(loft(P,[(205,55,36,-64),(225,58,40,-68),(242,66,44,-74),(262,84,54,-84),(290,112,69,-99)],2.2,capk=2),b,12)
    lo=I(z,[-80,-60,-15,20,40,60],[235,237,250,274,279,272]).astype('f4');lo=np.where(z>25,lo+ (ax-91)*.2*(ax>44),lo)
    hi=I(z,[-70,-20,25,45],[212,216,232,240]).astype('f4')
    c=smax(np.abs(nb-5)-3.2,y-lo,2);c=smax(c,hi-y,2);c=smax(c,np.minimum((55*(336-y)/91-ax)*.8,z-5),2);c=smax(c,ax-93,2);c=smax(c,z-66,2)
    return np.minimum(d,c)
def shorts(P):
    Q=mir(P);x,y,z=P
    a=loft(P,[(530,118,104,-92),(560,127,104,-99),(600,131,97,-95),(632,133,88,-82)],2.3,capk=8)
    l=loft(Q,[(605,58,84,-80,72),(640,62,81,-76,73),(665,63.5,78,-71,74),(700,64,75,-68,74.5)],2.35,capk=2)
    b=smin(a,l,9)+1.2*np.sin(x*.06+y*.05)*np.sin(z*.05+y*.03)
    hem=690-9*S(70,135,Q[0]);d=b-1.3*np.exp(-((y-hem+6)/3)**4);d=smax(d,y-hem,2)
    return smax(d,np.minimum(-(l+5),640-y+0*x),2)
LEG=[(640,46,58,-52,70),(700,46.5,62,-51,70.5),(725,43.5,51,-46,70.5),(750,39.5,43,-48,74.5),(785,43.5,21,-66,77.5),(803,43.5,17,-69,77.5),(825,37.5,13,-66,77.5),(850,29,8,-60,79),(875,24.5,5,-58,81),(905,27,9,-62,82),(930,26,6,-64,82)]
A=np.radians(13)
def fc(Q):
    x=Q[0]-81;z=Q[2]+58;return x*np.cos(A)-z*np.sin(A)*1.0,x*np.sin(A)+z*np.cos(A)
def footb(Q):
    w,u=fc(Q);d=loft([w,u,-Q[1]],[(-14,20,-900,-938),(5,26,-885,-939),(40,27,-878,-939),(65,30,-888,-939),(90,34,-902,-939),(115,37,-913,-939),(128,36,-917,-939)],2.3,capk=12)
    for i,(tw,tu,r) in enumerate(((-26,140,12.5),(-7,141,9.5),(9,137,8.8),(23,130,8.2),(34,121,7.6))): d=smin(d,cap([w,Q[1],u],(tw,929,tu-18),(tw,930.5,tu),r,r*.95),2.5)
    return d
def legs(P):
    Q=mir(P);d=loft(Q,LEG,2.1,capk=5);d=smin(d,ell(Q,(71,727,40),(26,22,17)),14);return smin(d,footb(Q),12)
def flips(P):
    Q=mir(P);w,u=fc(Q);y=Q[1]
    hw=I(u,[-22,-10,20,60,100,130,150,158],[14,28,33,35,43,45,36,20]).astype('f4')
    t=np.clip(u,8,118);r=np.sqrt(np.maximum(np.abs(w)-hw+18,0)**2+np.where(u<8,(u-8)*.62,np.maximum(u-118,0)*.45)**2)-18
    sole=smax(r,np.abs(y-946)-8,3)
    f=footb(Q);p0=(-16.5,126);ds=9e3
    for e,ey in((-31,44),(33,44)):
        ax,az=e-p0[0],ey-p0[1];t=np.clip(((w-p0[0])*ax+(u-p0[1])*az)/(ax*ax+az*az),0,1);k=np.sqrt((w-p0[0]-t*ax)**2+(u-p0[1]-t*az)**2)-(5+6*t);ds=np.minimum(ds,k)
    st=smax(smax(np.abs(f-1.5)-2.6,ds,2),y-940,2)
    return np.minimum(sole,st)
PARTS=dict(head=(head,(-90,28,-98),(90,366,112),1.6),hat=(hat,(-78,22,-98),(78,156,148),1.4),shirt=(shirt,(-236,200,-122),(236,596,146),2.0),
 arms=(arms,(20,250,-92),(312,656,80),1.8),shorts=(shorts,(-146,520,-108),(146,696,112),2.2),legs=(legs,(14,630,-84),(160,948,110),1.7),flips=(flips,(20,868,-90),(166,960,112),1.4))
def one(n):
    F,lo,hi,s=PARTS[n];v,f=mesh(F,lo,hi,s)
    if n in('arms','legs','flips'): v2=v*[-1,1,1];f2=f[:,::-1]+len(v);v=np.vstack([v,v2]);f=np.vstack([f,f2])
    np.savez(f'm_{n}.npz',v=v,f=f);return n,len(v)
# skeleton: start and end of each bone, in the same units. Left side only, mirrored for the right.
J=dict(root=[(0,600,0),(0,575,0)],hips=[(0,575,0),(0,500,0)],spine=[(0,500,0),(0,400,-5)],chest=[(0,400,-5),(0,262,-15)],neck=[(0,262,-15),(0,222,-8)],head=[(0,222,-8),(0,31,0)],
 upperarm=[(112,292,-38),(197,425,-41)],forearm=[(197,425,-41),(252,522,-2)],hand=[(252,522,-2),(287,590,14)],thigh=[(62,600,0),(74,735,3)],shin=[(74,735,3),(83,881,-28)],foot=[(83,881,-28),(108,940,45)])
if __name__=='__main__':
    from multiprocessing import Pool
    t=time.time();names=sys.argv[1:] or list(PARTS)
    with Pool(4) as p:
        for r in p.imap_unordered(one,names):print(*r,round(time.time()-t,1))
