"""The chosen look, Comic + fortune: cuts all ten cards from four sheets into OUTDIR/<card>.jpg"""
import os,sys
import numpy as np
from PIL import Image,ImageEnhance,ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+'/../';O=sys.argv[1];os.makedirs(O,exist_ok=True)
# card: sheet, column, row, crop inside the panel (left, top, right, bottom as shares)
C={'fireball':('mystic2',0,0),'lids':('mystic2',1,0),'ghost':('mystic2',0,1),'feet':('mystic2',1,1),
'drop':('b2-more-b',0,0),'zigzag':('b2-more-b',1,0),'pots':('b2-pots',0,1),'slowmo':('b2-more-a',1,1,(.05,0,1,.84)),
'hands':('b2-hands-b',0,0,(0,0,1,.86)),'tramp':('b2-hands-b',1,0)}
for n,(s,x,y,*c) in C.items():
    im=Image.open(D+f'out/{s}.png').convert('RGB');W,H=im.size;m=12;g=11
    p=im.crop((W//2+g if x else m,H//2+g if y else m,W-m if x else W//2-g,H-m if y else H//2-g))
    if c:w,h=p.size;l,t,r,b=c[0];p=p.crop((int(w*l),int(h*t),int(w*r),int(h*b)))
    p=p.resize((720,round(720*p.height/p.width)),Image.LANCZOS)
    if s!='mystic2': # the later sheets came out greyer and grainier: match the first
        p=p.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.UnsharpMask(3,90,2))
        a=np.asarray(p).astype(np.float32);a=(a-14)*(255/(232-14));p=ImageEnhance.Color(Image.fromarray(a.clip(0,255).astype(np.uint8))).enhance(1.12)
    p.save(f'{O}/{n}.jpg',quality=86)
