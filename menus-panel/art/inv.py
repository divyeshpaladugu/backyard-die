from PIL import Image,ImageFilter,ImageChops
import numpy as np
im=Image.open('/mnt/project-files/unity-characters/items/hat-sodahat.png').convert('RGBA');im=im.crop(im.getbbox());print(im.size)
im.resize((im.width*2//3,im.height*2//3),3).save('site/it/hat-sodahat.webp',quality=88)
im=im.resize((im.width*2,im.height*2),3)
p=26;c=Image.new('RGBA',(im.width+2*p,im.height+2*p));c.paste(im,(p,p))
a=c.split()[3]
# round edge: blur and threshold a disc-like growth
from math import cos,sin,pi
e=Image.new('L',c.size)
for r in(6,12,17):
    for i in range(40):e=ImageChops.lighter(e,ImageChops.offset(a,round(r*cos(i*pi/20)),round(r*sin(i*pi/20))))
e=e.filter(ImageFilter.GaussianBlur(3)).point(lambda v:max(0,min(255,(v-110)*8)))
w=Image.new('RGBA',c.size,(255,255,255,0));w.putalpha(e);w.alpha_composite(c);w=w.crop(w.getbbox())
w.resize((w.width*6//10,w.height*6//10),3).save('site/it/st-invite.webp',quality=90);print(w.size)
