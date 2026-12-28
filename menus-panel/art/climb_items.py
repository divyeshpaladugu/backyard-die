# the trophy climb's own clothes and die: flannel, tuxedo T-shirt, sea glass
import re,numpy as np,cv2,sys,os
os.chdir('/tmp/m')
z=np.load('bearded.npz')['P'];print('button z',z[680,90],z[650,88])
src=open('/tmp/m/paint.py').read();FZ=1 if z[680,90][2]>0 else -1
def flannel(P):
    x,y=P[...,0]+P[...,2]*.0,P[...,1];c=np.zeros(x.shape+(3,),np.float32)+hexa('#1f7a45')
    p=.125;u=(x/p)%1;v=(y/p)%1;a=(u<.42).astype(np.float32);b=(v<.42).astype(np.float32);navy=hexa('#14264f');c=c*(1-.5*(a+b)[...,None])+navy*(.5*(a+b)[...,None])
    for t,q in((u,.71),(v,.71)):c=np.where((np.abs(t-q)<.035)[...,None],hexa('#ffd84a'),c)
    for t in(u,v):c=np.where((np.abs(t-.21)<.022)[...,None],hexa('#e8efe2'),c)
    return c
def tux(P):
    x,y,zz=P[...,0]-CX,P[...,1],P[...,2]*FZ;c=np.zeros(x.shape+(3,),np.float32)+hexa('#1c1f2b');f=zz>0
    top=TOP;h=np.clip((top-y)/.40,0,1);w=.105*(1-h)**.75;bib=f&(np.abs(x)<w)&(y<top+.03);c=np.where(bib[...,None],hexa('#fffaf0'),c)
    pl=bib&((np.abs(x)/.021)%1<.16);c=np.where(pl[...,None],hexa('#c9cfdd'),c)
    lap=f&(np.abs(x)>=w)&(np.abs(x)<w+.05*(1-h*.55))&(y<top+.02)&(y>top-.42);c=np.where(lap[...,None],hexa('#3a4058'),c)
    for q in(.12,.19,.26):c=np.where((f&(np.hypot(x,y-(top-q))<.0095))[...,None],hexa('#1c1f2b'),c)
    by=y-(top-.045);bow=f&(np.abs(x)<.085)&(np.abs(by)<.012+.42*np.abs(x));c=np.where(bow[...,None],hexa('#e02a1a'),c);c=np.where((f&(np.hypot(x,by)<.018))[...,None],hexa('#a81a0e'),c)
    return c
exec(src.split("for n in['mullet'")[0]);body="for n in['mullet'"+src.split("for n in['mullet'")[1]
TOP=1.27;CX=0
body=body.replace("save('classic',r)","ys=P[...,1][m];print(n,np.percentile(ys,[2,50,98]));fr=m&(np.abs(P[...,0])<.05)&(P[...,2]*FZ>.05);TOP=float(np.percentile(P[...,1][fr],97));CX=0;print('neck',TOP)").replace("dict(luau=luau,rugby=rugby,tiedye=tiedye,picnic=picnic)","dict(flannel=flannel,tux=tux)").replace("site/tex/","/tmp/m/r2/site/tex/").replace("f(P[...,0],P[...,1])","f(P)")
exec(body)
