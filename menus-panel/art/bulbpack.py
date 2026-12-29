# pack b3/*.png for the page: 9 units square, joint on the cord at the middle 27% down; lit ones get their glow. python bulbpack.py
from PIL import Image
import numpy as np,math
O='/tmp/m/r2/site/img/';LN=[12,20,26,33,40]
for k in('on','off'):
    for i in range(10):
        im=Image.open(f'/tmp/m/r2/b3/{k}-{i}.png').convert('RGBA');c=Image.new('RGBA',(600,600),(0,0,0,0))
        if k=='on':
            a=np.asarray(im);y,x=np.mgrid[0:400,0:560];m=(a[...,0]>200)&(a[...,1]>120)&(a[...,3]>200);cx,cy=x[m].mean()+20,y[m].mean()+76
            y,x=np.mgrid[0:600,0:600];q=np.clip(1-np.hypot(x-cx,y-cy)/200,0,1)**1.8*.62;g=np.zeros((600,600,4),np.uint8);g[...,:3]=(255,206,84);g[...,3]=q*255;c=Image.fromarray(g)
        c.alpha_composite(im,(20,76));c.resize((360,360),Image.LANCZOS).save(f'{O}bulb-{k}-{i}.webp',quality=90,alpha_quality=90)
w=Image.open('/tmp/m/r2/b3/wire.png').crop((0,0,160,480)).resize((40,120),Image.LANCZOS);w.save(O+'cord.webp',lossless=True)
for n in('backyard','frat-house','tailgate','beach'):Image.open(f'/tmp/m/r2/pl/{n}.png').save(O+f'pl-{n}.webp',quality=90,alpha_quality=95)
