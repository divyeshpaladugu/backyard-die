import sys,os,glob
import numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageChops
S='/tmp/m/';O=S+'r2/site/it/';os.makedirs(O,exist_ok=True)
def sticker(im,w=300,e=9,pad=12,edge=True):
    im=im.convert('RGBA');bb=im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox();im=im.crop(bb);k=(w-2*pad)/max(im.size);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    c=Image.new('RGBA',(im.width+2*pad,im.height+2*pad));c.paste(im,(pad,pad))
    if not edge:return c
    a=c.getchannel('A').point(lambda v:255 if v>90 else 0)
    m=a.filter(ImageFilter.GaussianBlur(e*.62)).point(lambda v:max(0,min(255,int((v-26)*9))))
    # close pinholes so the outline looks cut, not traced
    o=Image.new('RGBA',c.size,(255,255,255,0));o.putalpha(m);o.alpha_composite(c);return o
def save(im,n,q=86):im.save(O+n+'.webp',quality=q,method=5)
R=S+'r2/it/'
for n in 'coin_five coin_cup coin_stack coin_square diamond diamond_die ice emerald clover fireflies marble blue_ticket blue_lid mint_sticker gold_die'.split():
    i=Image.open(R+n+'.png');save(sticker(i,150,6,8,False),n);save(sticker(i,260,8),n+'-s')
for n in 't_stall t_bag t_tag t_die t_cupdie t_shirt t_cap'.split():save(sticker(Image.open(R+n+'.png'),180,6,9),n)
for n in 'white red wood camo disco melon'.split():save(sticker(Image.open(R+f'die-{n}.png'),240,8),'die-'+n)
for f in glob.glob(S+'out/it/hat-*.png')+glob.glob(S+'out/it/shades-*.png'):save(sticker(Image.open(f),240,8),os.path.basename(f)[:-4])
for f in glob.glob(S+'out/t/*.png'):
    n=os.path.basename(f)[:-4]
    if n in('star',):continue
    im=Image.open(f).convert('RGBA');im=im.resize((im.width*2,im.height*2),Image.LANCZOS) if im.width<300 else im
    # cut the bottom with a rounded bite so a bust reads as a sticker
    save(sticker(im,280,8),n)
# cards: print grain, and one real burn on Fireball
for f in glob.glob(R+'c_*.png'):
    n=os.path.basename(f)[2:-4];im=Image.open(f).convert('RGB').resize((330,440),Image.LANCZOS)
    if n=='fireball':
        im=im.convert('RGBA');rng=np.random.default_rng(3);y,x=np.mgrid[0:440,0:330];a=np.arctan2(y-14,x-318)
        r=sum(rng.uniform(2,6)*np.sin(a*k+rng.uniform(0,6)) for k in(3,5,8,13,21));d=np.hypot(x-318,y-14)-62-r
        p=np.asarray(im).astype(np.float32).copy();t=np.clip(1-d/26,0,1)[...,None];p[...,:3]=p[...,:3]*(1-t)+np.array([22,10,6])*t
        g=(np.abs(d-3)<2.2)[...,None];p[...,:3]=np.where(g,[255,120,20],p[...,:3]);p[...,3]=np.clip((d)*120,0,255);im=Image.fromarray(p.astype(np.uint8))
    save(im,'c-'+n)
for p in('w','x'):pass
# painted underside of the table
def table(w,h,c,seed,name):
    r=np.random.default_rng(seed);g=np.zeros((h,w),np.float32)
    for s,amp in((2,1.6),(7,2)):
        n=r.normal(0,1,(h//40+2,w//s+2)).astype(np.float32);g+=np.asarray(Image.fromarray(n).resize((w,h),Image.BICUBIC))*amp*.55
    m=np.asarray(Image.fromarray(r.normal(0,1,(9,7)).astype(np.float32)).resize((w,h),Image.BICUBIC));g+=m*2
    im=np.clip(np.array(c,np.float32)+g[...,None]*np.array([.8,1,1.1]),0,255).astype(np.uint8);im=Image.fromarray(im)
    lay=Image.new('RGBA',(w*2,h*2));d=ImageDraw.Draw(lay)
    for _ in range(0):   # dings where the paint is gone
        x,y=r.integers(0,w*2),r.integers(0,h*2);a=r.uniform(-.5,.5)+1.57;l=r.uniform(8,60);d.line([(x,y),(x+l*np.cos(a),y+l*np.sin(a))],fill=(225,190,140,int(r.uniform(50,130))),width=int(r.integers(1,4)))
    im=im.convert('RGBA');im.alpha_composite(lay.resize((w,h),Image.LANCZOS));im.convert('RGB').save(S+'r2/site/img/'+name,quality=84)
os.makedirs(S+'r2/site/img',exist_ok=True)
table(780,1200,(36,79,158),5,'table.jpg');table(780,900,(206,44,28),8,'tablered.jpg')
for n in['backyard','frat-house','tailgate','beach','rooftop']:Image.open(S+f'out/ar-{n}.jpg').convert('RGB').crop((0,0,756,372)).save(S+f'r2/site/img/a-{n}.jpg',quality=82)
