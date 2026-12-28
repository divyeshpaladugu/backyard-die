import sys;from PIL import Image
sys.argv=['x','coin_one'];src=open('coins.py').read();ns={};exec("from PIL import Image,ImageFilter\nimport numpy as np,cv2\n"+src[src.index("def edge"):src.index("n=sys.argv")],ns)
im=Image.new('RGB',(1500,520),'#1d4590');x=0
def fit(i,w,h):i=i.crop(i.getbbox());i.thumbnail((w,h),Image.LANCZOS);return i
for f,w,h in(('coin_one',150,150),('coin_stack',150,150),('coin_pile',280,201)):
    i=Image.open(f'coin/{f}.png').convert('RGBA');i=i.crop(i.getbbox());p=Image.new('RGBA',(i.width+40,i.height+40));p.paste(i,(20,20))
    if f=='coin_pile':p=ns['edge'](p,8)
    o=fit(p,w,h);o.save(f'site/it/{f}.webp',quality=92)
    if f=='coin_stack':fit(ns['edge'](p,8),260,260).save('site/it/coin_stack-s.webp',quality=92)
    j=p.copy();j.thumbnail((420,360));im.paste(j,(x,5),j);k=o.copy();k.thumbnail((34,34));im.paste(k,(x+20,410),k);k=o.copy();k.thumbnail((60,60));im.paste(k,(x+90,400),k);x+=450
im.save('out/c.png')
