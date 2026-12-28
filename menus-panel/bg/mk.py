from PIL import Image
import numpy as np,cv2
r=np.random.default_rng(1);PL=['backyard','frat-house','tailgate','beach','rooftop']
Y=np.linspace(0,1,1688)[:,None,None];yy,xx=np.mgrid[0:1688,0:780].astype(np.float32)
def load(n):
    a=cv2.imread(f'r-{n}.png',-1).astype(np.float32);a=cv2.resize(a,(780,1688),interpolation=cv2.INTER_CUBIC);return a[...,[2,1,0,3]]
def mul(a,pts):return a*np.interp(Y,[p for p,_ in pts],[v for _,v in pts])
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def blue(a,k):  # pull purple back to the game's blue, leave pinks and ambers alone
    R,g,b=a[...,0],a[...,1],a[...,2];w=np.clip((b-R)/40,0,1)*np.clip(R-g+14,0,99);a=a.copy();a[...,0]-=k*w;a[...,1]+=k*.35*w;return a
def save(a,f,q=88):
    a=a+r.normal(0,1.1,a.shape[:2])[...,None]   # fine grain hides banding
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save('../'+f,quality=q,subsampling=0)
TOP={'backyard':.82,'frat-house':.8,'tailgate':.9,'beach':.86,'rooftop':.95}
for n in PL:
    a=B(load(n)[...,:3],3.4);a=a+B(np.clip(a-165,0,255),45)*(.2 if n in('backyard','beach') else .42)
    if n in('frat-house','rooftop'):a=blue(a,.6)
    if n=='backyard':a=a*np.array([1.32,1.17,.98])+np.array([10,5,0])
    # a soft shade behind the guys' faces and chests lifts them off bright places
    if n in('backyard','beach'):
        s=sum(np.exp(-(((xx-x)/175)**2+((yy-690)/330)**2)**1.4)for x in(205,575));a=a*(1-.17*np.clip(s,0,1))[...,None]
    save(mul(a,[(0,TOP[n]),(.13,.96),(.3,1),(1,1)]),f'play-{n}.jpg')
# Shop and Locker: lawn-chair weave, very low contrast, lit by the party lights
w=cv2.imread('/tmp/bg/pattern/t-teal.jpg').astype(np.float32).mean(2);w/=np.median(w);w=B(np.vstack([w]*7),1.6)[312:2000]
for n,k in(('shop',.34),('room',.34)):
    a=B(load(n)[...,:3],4);a+=B(np.clip(a-150,0,255),40)*.35;a=blue(a,.85)
    m=np.clip((yy-(225 if n=='shop' else 0))/60,0,1)*np.clip((215-B(a.max(2),3))/40,0,1)
    a=a*(1+(w-1)*k*m)[...,None]*np.array([1,1,1])
    a=mul(a,[(0,1),(.12,1),(.3,.9),(1,.86)]);save(a,n+'.jpg')
    if n=='room':save(a[900:1300],'tray.jpg')
# the table, with the guys' shade on it and on their legs just behind its edge
t=load('table');al=np.clip(t[...,3:],0,255)/255
c=blue(t[...,:3],.9)*np.interp(Y,[0,.62,.8,1],[1,1,.86,.7]);red=np.clip((c[...,0:1]-c[...,2:3])/40,0,1);c=c*(1+red*np.array([.4,.1,.05]))
u=(xx-390)/np.maximum(yy-700,1);s=np.zeros_like(u)
for k in np.arange(-6,7)*.36+.18:s+=np.exp(-((u-k)*np.maximum(yy-700,1)/(1.6+(yy-1040).clip(0)/130))**2)
top=(yy>1078)&(np.abs(c[...,0]-c[...,2])>10)&(c[...,2]>c[...,0])
c=c*np.array([.74,.86,.95]);c=c*(1-.3*B((s*top).astype(np.float32),1.2))[...,None]
E=1076;sh=np.zeros_like(u)
for x in(212,572):sh=np.maximum(sh,np.exp(-(np.abs(xx-x-(yy-E).clip(0)*.35)/150)**4)*np.exp(-((yy-E).clip(0)/38)**1.3))
sh*=(yy>=E-1);c=c*(1-.62*B(sh,3)*(c[...,2]>c[...,0]))[...,None]
# soften cups and the edge a touch (premultiplied, so no dark fringe)
p=B(c*al,1.9);q=B(al.astype(np.float32),1.9)[...,None]
f=np.exp(-((E-yy).clip(0)/30)**1.2)*(yy<=E+3)*.55                      # shade rising up the legs
f=f[...,None]*(1-q);A=q+f;C=(p+f*np.array([14,20,58]))/np.maximum(A,1e-4)
C=C+r.normal(0,1.1,C.shape[:2])[...,None]
im=Image.fromarray(np.clip(np.concatenate([C,A*255],2),0,255).astype('uint8'));im.crop((0,940,780,1688)).save('../table.webp',quality=90)
