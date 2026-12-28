"""Cuts the sheets into single card pictures and banner strips, by finding the white gaps."""
import numpy as np,os,sys,shutil
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/';O=sys.argv[1]
def spans(w,n):
    r=[];s=None
    for i,v in enumerate(list(w)+[True]):
        if not v and s is None:s=i
        if v and s is not None:
            if i-s>n:r.append((s,i))
            s=None
    return r
def panels(f,cols,rows):
    im=Image.open(f).convert('RGB');a=np.asarray(im).astype(int);a=255-np.abs(a-np.median(a[2:8,2:-2].reshape(-1,3),0) if a[2:8].min()>200 else a-255).max(2)
    # a gap is a line that is nearly all the paper colour
    X=spans((a>236).mean(0)>.93,a.shape[1]//(cols*3));Y=spans((a>236).mean(1)>.93,a.shape[0]//(rows*3));print(os.path.basename(f),len(X),len(Y));assert len(X)==cols and len(Y)==rows
    return [im.crop((x0+4,y0+4,x1-4,y1-4)) for y0,y1 in Y for x0,x1 in X]
N=[['fireball','pots','hands','slowmo'],['drop','ghost','zigzag','feet'],['tramp','lids','spare1','spare2']]
for l in 'abc':
    os.makedirs(O+'/cards/'+l,exist_ok=True)
    for i,r in enumerate(N):
        for n,p in zip(r,panels(D+f'out/{l}{i+1}.png',2,2)):p.save(O+f'/cards/{l}/{n}.jpg',quality=88)
for n,p in zip(['picnic','chair','luau','camo','sunset','lights','race','gold','towel','lounge'],panels(D+'out/banners.png',2,5)):p.save(O+f'/img/b-{n}.jpg',quality=88)
for l in 'ab':shutil.copy(O+f'/cards/{l}/spare2.jpg',O+f'/cards/{l}/hands.jpg') # both gloves read better from behind
