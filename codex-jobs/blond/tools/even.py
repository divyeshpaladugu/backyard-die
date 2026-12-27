# Takes the studio light out of a picture. Each view was lit differently, so the same cheek is pale from one side and dark
# from the other, and patches show where two views meet. Large soft light and shadow is pulled toward the average colour of
# that material. Small detail (hair strands, folds, freckles, stitching) stays.
import numpy as np,cv2,masks
from PIL import Image
AMOUNT={1:.7,2:.25,3:.8,4:.8,5:.85,6:.8,7:.5};_mean={}
def split(rgb,L):
    # white trim (stripes, collars, cuffs, socks) is its own material, or it takes on the colour of the cloth or skin around it
    h=cv2.cvtColor(cv2.GaussianBlur(rgb,(0,0),.8),cv2.COLOR_RGB2HSV).astype(int);white=(h[...,1]<np.where(L==6,50,88))&(h[...,2]>165)
    K=split_hair(rgb,L);return np.where(np.isin(L,(3,6))&white,K+20,K).astype(np.uint8)
def split_hair(rgb,L):
    # one number per material: the part, with hair on the head kept apart from skin
    # masks.hair(rgb) can say what counts as hair. The rule below suits ginger and brown hair on light skin.
    if hasattr(masks,'hair'):return np.where((L==1)&masks.hair(rgb),11,L).astype(np.uint8)
    h=cv2.cvtColor(cv2.GaussianBlur(rgb,(0,0),1.2),cv2.COLOR_RGB2HSV).astype(int);hair=cv2.medianBlur(((h[...,1]>172)|(h[...,2]<95)).astype(np.uint8),9)>0
    return np.where((L==1)&hair,11,L).astype(np.uint8)
def means(lab):
    if not _mean:
        A={}
        for v in('front','back'):
            rgb,L=lab(v);K=split(rgb,L)
            for k in np.unique(K):
                if k:A.setdefault(int(k),[]).append(rgb[K==k])
        # the back of the neck should not decide the colour of the face
        for k,q in A.items():_mean[k]=np.percentile(q[0] if k in(1,11) else np.vstack(q),{11:68,1:60}.get(k,50),axis=0).astype('f4')
        for a,b in((1,11),(11,1)):_mean.setdefault(a,_mean[b])
    return _mean
def even(rgb,L,lab,size=20):
    M=means(lab);K=split(rgb,L);o=rgb.astype('f4').copy();f=rgb.astype('f4')
    for k in np.unique(K):
        if not k or int(k) not in M:continue
        m=(K==k).astype('f4');b=cv2.GaussianBlur(m,(0,0),size);low=cv2.GaussianBlur(f*m[...,None],(0,0),size)/np.maximum(b,1e-4)[...,None]
        g=np.clip(M[int(k)]/np.maximum(low,8),.45,2.2)**(.5 if k==11 else AMOUNT[int(k)%20])
        w=cv2.GaussianBlur(m,(0,0),1.)[...,None] if k in(1,11) else m[...,None]
        o=np.where(m[...,None]>0,f*g,o)
    return np.clip(o,0,255).astype(np.uint8)
