import glob,json,os,re
import numpy as np
from PIL import Image,ImageFilter
R='/tmp/m/r2/out/r4/';O='/tmp/h/site/img/house/'
def out(n,o,w=960,q=84):
    a=Image.open(R+n+'.png').convert('RGBA')
    if 'dark' in n:
        from PIL import ImageEnhance as E;al=a.getchannel('A');a=E.Brightness(a.convert('RGB')).enhance(1.28).convert('RGBA');a.putalpha(al)
    a=a.resize((w,round(a.height*w/a.width)),Image.LANCZOS);a.save(o,quality=q,method=6);print(n,os.path.getsize(o)//1024,'KB')
for n in 'yard living kitchen game movie top roof living-dark kitchen-dark game-dark movie-dark yard-table'.split():
    if os.path.exists(R+n+'.png') :out(n,O+n+'.webp')
for k in('ply','post','box'):
    for t in 'nyl':
        if os.path.exists(f'{R}yard-sg_{k}_{t}.png'):out(f'yard-sg_{k}_{t}',f'/tmp/h/site/img/flag/{k}-{t}.webp',400,88)
for f in glob.glob(R+'yard-sg_board_*')+glob.glob(R+'yard-sg_cloth_*'):
    n=os.path.basename(f)[:-4];_,k,t=n.split('_');out(n,f'/tmp/h/site/img/flag/{k}-{t}.webp',400,88)
SH={}
X={'yard':[-140,-60,0,60,140,-124,124,-162,162],'room':[-143,-71,0,71,143]}
for k in('yard','living','movie','top'):
    if not os.path.exists(f'/tmp/h/shade/{k}-0.png'):continue
    rd=lambda i:np.asarray(Image.open(f'/tmp/h/shade/{k}-{i}.png')).astype(float).reshape
    def rd(i):
        from PIL import Image as I
        import cv2
        a=cv2.imread(f'/tmp/h/shade/{k}-{i}.png',-1).astype(float);return a[...,:3].mean(2)
    b=rd(0);SH[k]={}
    for i,x in enumerate(X['yard' if k=='yard' else 'room']):
        if not os.path.exists(f'/tmp/h/shade/{k}-{i+1}.png'):continue
        r=np.clip(1-rd(i+1)/np.maximum(b,400),0,1);r=np.clip((r-.035)*1.12,0,.86);r[b<400]=0
        A=Image.fromarray((r*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8));bb=A.point(lambda v:255 if v>7 else 0).getbbox();s=b.shape[1]/480
        m=Image.new('RGBA',A.size,(24,14,20,255) if k!='yard' else (16,16,30,255));m.putalpha(A);m=m.crop(bb);f=f'{O}sh-{k}{x}.webp';m.save(f,quality=80,method=6)
        SH[k][x]=[round(bb[0]/s,1),round((b.shape[0]-bb[3])/s,1),round((bb[2]-bb[0])/s,1),round((bb[3]-bb[1])/s,1)]
p='/tmp/h/site/app.js';s=open(p).read();s=re.sub(r'/\*SHD\*/.*',lambda m:'/*SHD*/const SHD = '+json.dumps(SH,separators=(',',':'))+';',s,count=1);open(p,'w').write(s)
print({k:len(v) for k,v in SH.items()})
