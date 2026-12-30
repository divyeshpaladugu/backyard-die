# cuts the emblem sheet into 15 see-through pictures with a cream edge, and turns the cloth and sign renders into layers for the page
from PIL import Image,ImageFilter
import numpy as np,json
from collections import deque
OUT='/tmp/h/site/img/flag/'
N='die fire hand table bulb chair flamingo hat shades sandal pineapple grill goose raccoon bulldog'.split()
im=np.asarray(Image.open('/tmp/h/em/2.png').convert('RGB')).astype(float);H,W,_=im.shape
gray=(np.abs(im-128).max(2)<22)
seen=np.zeros((H,W),bool);bg=np.zeros((H,W),bool)
for y in range(H):
    for x in range(W):
        if gray[y,x] and not seen[y,x]:
            q=deque([(y,x)]);seen[y,x]=1;c=[]
            while q:
                a,b=q.popleft();c.append((a,b))
                for u,v in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                    if 0<=u<H and 0<=v<W and gray[u,v] and not seen[u,v]:seen[u,v]=1;q.append((u,v))
            if len(c)>30:
                for a,b in c:bg[a,b]=1
near=np.asarray(Image.fromarray((bg*255).astype('u1')).filter(ImageFilter.MaxFilter(5)))>0
navy=np.array([20,28,51.]);al=np.where(bg,0,1.);rim=near&~bg;lum=im.mean(2);al[rim]=np.clip(1-(lum[rim]-33)/(128-33),0,1);al[rim&(lum>150)]=1
rgb=im.copy();rgb[rim&(lum<=150)]=navy;rgb[bg]=navy
A=Image.fromarray(np.dstack([rgb,al*255]).astype('u1'),'RGBA')
for k,n in enumerate(N):
    x,y=k%3,k//3;c=A.crop((x*252,int(y*268.8),(x+1)*252,int((y+1)*268.8)));m=c.getchannel('A').point(lambda v:255*(v>100));c=c.crop(m.getbbox())
    s=max(c.size)+24;q=Image.new('RGBA',(s,s));q.paste(c,((s-c.width)//2,(s-c.height)//2));q=q.resize((s*2,s*2),Image.LANCZOS)
    e=q.getchannel('A').point(lambda v:255*(v>90)).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.6)).point(lambda v:max(0,min(255,(v-90)*4)))
    b=Image.new('RGBA',q.size,(255,250,240,0));b.putalpha(e);b.alpha_composite(q);b.resize((256,256),Image.LANCZOS).save(OUT+f'e-{n}.webp',quality=90)
box={}
for s in 'rt':
    i=Image.open(f'/tmp/m/r2/out/r4/yard-flag{s}.png').convert('RGBA');b=i.getbbox();b=(b[0]-3,b[1]-3,b[2]+3,b[3]+3);a=np.asarray(i.crop(b)).astype(float).copy();m=a[...,3]>200;L=a[...,:3].mean(2);cl=m&(L>120);t=np.percentile(a[cl][:,:3],82,axis=0);g=a[...,:3]/t*252;mean=g.mean(2,keepdims=True);g=mean+(g-mean)*.6
    g=252-(252-g)*1.5
    a[...,:3]=np.where(cl[...,None],np.clip(g,0,255),a[...,:3]);Image.fromarray(a.astype('u1'),'RGBA').save(OUT+f'cloth-{s}.webp',lossless=True);j=json.load(open(f'/tmp/m/r2/out/r4/flag{s}.json'));box[s]={'x':b[0]/3,'y':b[1]/3,'w':(b[2]-b[0])/3,'h':(b[3]-b[1])/3,'g':j['g'],'p':j['p']}
for n in('sign','signy'):
    i=Image.open(f'/tmp/m/r2/out/r4/yard-{n}.png').convert('RGBA');b=i.getbbox();print(n,[v/3 for v in b]);i.crop(b).save(OUT+n+'.webp',quality=92);box[n]=[v/3 for v in b]
open('/tmp/h/site/flagbox.js','w').write('const CLOTH = '+json.dumps(box,separators=(',',':'))+';\n')
