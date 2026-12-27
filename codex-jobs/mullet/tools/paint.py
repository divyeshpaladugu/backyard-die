import numpy as np,cv2,json
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,binary_erosion as er
from masks import areas,lab
from even import even
from guy import S
VW=json.load(open('../views.json'))
d=np.load('maps.npz');pos,nor,pid,region=d['pos'],d['nor'],d['pid'],d['region']
X=pos[...,0];Y=VW['ground']-pos[...,2];Z=-pos[...,1]
n=nor/np.maximum(np.linalg.norm(nor,axis=2,keepdims=True),1e-6)
HI=VW['hi']
col=np.zeros_like(pos);W=np.zeros_like(X)
# Project onto each material separately. Sample only the occupied texels.
for name in ('front','back','side'):
    raw,L,curls=areas(name)
    gain=(even(raw,L,lab).astype('f4')+1)/(raw.astype('f4')+1)
    big=np.array(Image.open(f'../views/hi/{name}.png'))[...,:3]
    big=np.clip(big*cv2.resize(gain,big.shape[1::-1]),0,255).astype(np.uint8)
    for p in range(1,9):
        if p==7:continue
        i=(pid==p)&(region!=3) if p!=8 else region==3
        mask=(L==p)&~curls if p!=8 else curls
        k=er(mask,iterations={1:3,2:2,3:3,4:4,5:4,6:3,8:3}[p])
        if not k.any():continue
        k=cv2.resize(k.astype(np.uint8),big.shape[1::-1],interpolation=cv2.INTER_NEAREST)>0
        far,ix=edt(~k,return_indices=True)
        fill=big[ix[0],ix[1]]
        sm=cv2.GaussianBlur(fill,(0,0),4*HI)
        mix=np.clip((far/HI-1)/6,0,1)[...,None]
        fill=(fill*(1-mix)+sm*mix).astype(np.uint8)
        x,y,z=X[i],Y[i],Z[i];ax=np.abs(x);nx=n[i,0]*np.sign(x);nz=-n[i,1]
        sx,sy,f={'front':(VW['cx_front']+x,y,nz),'back':(VW['cx_back']-x,y,-nz),
            'side':(VW['z0_side']-z,y,nx)}[name]
        w=np.clip(f+.15,0,1)**({1:7,2:5}.get(p,4))+1e-5
        if p==1:
            cheek=S(33,52,ax)*S(69,36,z)
            cheek=np.maximum(cheek,S(60,25,z)*S(163,199,y)*S(18,39,ax))
            # The nose wings turn almost fully into the profile camera.
            wing=S(70,81,z)*S(3,10,ax)*S(.38,.82,nx)*S(143,158,y)*S(181,173,y)
            cheek=np.maximum(cheek,wing*.8)
            if name=='front':
                sx=VW['cx_front']+np.where(region[i]==1,x,np.clip(x,-47,46))
            if name=='side':w=(.12+.88*np.maximum(nx,0))*cheek*S(283,249,y)
            else:w=(1-cheek)*(.4+.6*np.maximum(nz,0))
            if name=='side':
                sx=np.where((region[i]!=1)&(y>180),np.minimum(sx,272),sx)
                w=np.where(region[i]==1,1,w)
            else:w=np.where(region[i]==1,.08+1.1*S(.08,.74,nz)*S(179,167,y)*S(60,69,ax),w)
        if p==2:
            # Use the fabric just inside the stitched rim.
            if name=='side':
                sy=np.minimum(sy,108-.38*z+8*S(24,70,z)+17*S(80,108,z))
                sy=np.where(z>70,109+np.clip((y-110)*.6,-3,6),sy)
            if name=='front':
                sy=np.maximum(sy,76+36*(ax/68)**2)
            # Paint the underside from the visible lower strip in profile.
            underside=S(35,60,z)*S(.03,-.3,n[i,2])*S(97,102,y)
            if name=='side':
                sx=np.where(underside>0,167+(100-z)*.15,sx)
                sy=np.where(underside>0,126+(100-z)*.045,sy)
                w=w*(1-underside)+underside
            else:w*=1-underside
        if p==8:
            # Use the gross direction of a lock instead of switching source
            # with every ridge of the wave.
            side=S(.65,1.25,ax/(np.abs(z+9)+1))
            if name=='side':
                sx=np.where(y>167,296+(-z-19)*.76+S(220,245,y)*9,sx)
            if name=='front':
                sx=VW['cx_front']+np.sign(x)*np.where(y>172,56+(ax-50)*.79,ax)
            tail=S(151,182,y)
            side=side*(1-tail)+tail*S(-23,-38,z)*S(.77,1.18,ax/(np.abs(z+4)+1))
            if name=='side':w=side
            elif name=='front':w=(1-side)*S(-64,-39,z)
            else:w=(1-side)*S(-39,-64,z)
        if p==3:
            # Continue the same stripe rows from chest to upper arm.
            # The sloped cuff has its own strip in the profile picture.
            rise=np.logaddexp(0,(ax-110)/7)*7
            along=y+.36*(ax-150)
            cuff=S(365,376,along)*S(111,116,ax)*S(413,404,y)*(region[i]!=2)
            if name=='side':
                sx=VW['z0_side']+42+np.clip((-z-42)*.45,-26,26)
                sy=along-7
                w=cuff
            else:
                wrap=S(25,-24,z)
                w=(1-cuff)*(wrap if name=='back' else 1-wrap)
                sx=(VW['cx_back'] if name=='back' else VW['cx_front'])+np.clip((-x if name=='back' else x),-90,90)
                sy=y+rise*np.interp(y,[261,280,301,332,361,392,410],[0,.1,.225,.19,.13,.03,0])
                if name=='back':
                    sy=sy+np.interp(sy,[260,285,312,338,364,389,420,450,480,502,528],[-6,-9,-6,-4,-2,1,3,3,2,0,2])*S(-92,9,z)
        if p in (4,6):
            # The inner limb is occluded in profile. Wrap the two
            # unobstructed views through the inside of the bend.
            inner=S(.15,-.55,nx)*(S(591,539,y) if p==4 else S(930,900,y))
            if name=='side':
                w*=1-inner
                if p==6:w*=S(921,884,y)
            else:
                w=w*(1-inner)+inner*S(-.72,.72,f)
                if p==4:
                    centre=np.interp(y,[380,425,480,520,565,630],[150,166,183,198,205,202])
                else:centre=np.interp(y,[700,740,800,874,940],[67,72,77,80,95])
                sx+=np.sign(x)*(1 if name=='front' else -1)*inner*(centre-ax)*.48
        if p==4 and name=='side':
            sx=np.where(y<417,np.clip(sx,285,319),sx)
            sy=np.maximum(y,407)
        if p==5:
            # The profile pocket flap is occluded by the fingers. Use the
            # angled picture there and avoid painting a second pocket.
            if name=='side':w*=S(613,655,y)
        # cv2.remap limits each dimension to 32766.
        def tile(a):return np.pad((a*HI-.5).astype('f4'),(0,(-len(x))%1024)).reshape(-1,1024)
        c=cv2.remap(fill,tile(sx),tile(sy),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).reshape(-1,3)[:len(x)]
        col[i]+=c*w[:,None];W[i]+=w
col/=np.maximum(W,1e-9)[...,None]
col[(pid==7)&(Y>940)]=[43,50,63]
col[(pid==7)&(Y<=940)]=[66,71,88]
tex=np.clip(col,0,255).astype(np.uint8)
ix=edt(pid==0,return_distances=False,return_indices=True)
Image.fromarray(tex[ix[0],ix[1]]).save('tex.png')
