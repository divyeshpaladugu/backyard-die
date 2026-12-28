"""model render + scene -> card art (768x900) and the die-cut sticker on its own. The white edge is the same width on every one."""
import sys,numpy as np,cv2
from PIL import Image,ImageFilter
N='fireball pots drop ghost zigzag slowmo hands dive tramp lids'.split();W,H=768,900;EDGE=11
def sticker(k,EDGE=EDGE):
    im=Image.open(f's3d/{k}.png').convert('RGBA');im=im.resize((W,round(W*1.16)),Image.LANCZOS)
    p=Image.new('RGBA',(W,H));p.alpha_composite(im,(0,(H-im.height)//2)) if im.height<=H else p.paste(im,(0,(H-im.height)//2))
    a=np.asarray(p)[...,3];hard=(a>110).astype(np.uint8);big=cv2.resize(hard,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR)
    d=cv2.distanceTransform(1-big,cv2.DIST_L2,5)/2;e=(np.clip(EDGE+.5-d,0,1)*255).astype(np.uint8)
    m=(e>0).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(1-m) # close gaps too small to cut
    for i in range(1,n):
        if st[i,4]<4200:e[cv2.dilate((l==i).astype(np.uint8),np.ones((5,5),np.uint8))>0]=255
    e=cv2.resize(e,(W,H),interpolation=cv2.INTER_AREA);b=Image.new('RGBA',(W,H),(255,255,255,0));b.putalpha(Image.fromarray(e));b.alpha_composite(p)
    return b,np.asarray(p)
def card(k,bg=True):
    st,p=sticker(k);o=Image.open(f's3d/bg-{k}.png').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
    sh=Image.new('L',(W,H));sh.paste(st.getchannel('A'),(8,14));sh=sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.42));o.paste((16,12,40),(0,0),sh);o.paste(st,(0,0),st);return o,st
PLAIN=dict(fireball='#6d28d9',drop='#0fb5c4',ghost='#431260',zigzag='#f0338f',pots='#ff7a0a',dive='#0b9a77',tramp='#86d41a',hands='#ffd21c',slowmo='#45b3ff',lids='#8a86f2')
def one(k):
    o,st=card(k);o.save(f'site/cards/t/{k}.jpg',quality=88);f=Image.new('RGB',(W,H),PLAIN[k]);sh=Image.new('L',(W,H));sh.paste(st.getchannel('A'),(8,14));sh=sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.34));f.paste((16,12,40),(0,0),sh);f.paste(st,(0,0),st);f.save(f'site/cards/p/{k}.jpg',quality=88)
    c=sticker(k,21)[0];c=c.crop(c.getbbox());c.thumbnail((420,420),Image.LANCZOS);c.save(f'site/cards/t/{k}.webp',quality=88);return o.resize((375,439),Image.LANCZOS),st.getbbox()
if __name__=='__main__':
    import os
    from multiprocessing import Pool
    for d in 'tp':os.makedirs('site/cards/'+d,exist_ok=True)
    c=Image.new('RGB',(1950,960),'#244f9e')
    with Pool(4) as p:
        for i,(o,b) in enumerate(p.map(one,N)):c.paste(o,(8+i%5*388,10+i//5*475));print(N[i],b,end=' ')
    c.save('out/s3c.png')
