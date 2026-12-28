"""The chosen look, Comic + fortune: paints the dots on each blank die and writes the ten cards to OUTDIR/<card>.jpg"""
import math,os,sys
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from dots import paint
D=os.path.dirname(os.path.abspath(__file__))+'/out/';O=sys.argv[1];os.makedirs(O,exist_ok=True)
# card: picture, dots on the (top, left, right) sides, the die's seven corners: top, left, middle, right, bottom left, bottom, bottom right
C={'fireball':('n-fireball-b',(5,1,3),[(386,318),(180,411),(377,521),(589,409),(195,655),(384,770),(592,650)]),
'pots':('n-pots-b',(6,5,3),[(387,119),(290,167),(385,224),(480,168),(285,272),(379,331),(474,275)]),
'drop':('n-drop-b',(3,6,5),[(382,520),(240,591),(383,664),(527,589),(243,756),(382,841),(524,754)]),
'ghost':('f-ghost',(6,2,4),[(384,152),(174,248),(382,357),(593,246),(177,500),(382,616),(588,502)]),
'zigzag':('n-zigzag-a',(5,4,1),[(333,425),(163,558),(346,677),(516,535),(203,739),(381,851),(540,719)]),
'hands':('n-hands-a',(4,1,5),[(385,65),(313,104),(378,153),(451,102),(314,181),(379,223),(451,183)]),
'tramp':('n-stand-a',(1,5,4),[(326,77),(217,139),(307,209),(411,139),(226,234),(309,297),(411,230)]),
'slowmo':('s2-a',(3,1,2),[(384,117),(327,148),(376,185),(436,148),(328,205),(377,241),(436,205)]),
'lids':('b2-lids-a',None,None),'dive':('n-dive-a',(5,3,6),[(640,195),(570,266),(653,302),(719,223),(589,338),(664,371),(731,297)])}
# every (top, left, right) a real die can show: 1, 2, 3 run counterclockwise around their corner, opposite sides add up to 7
def real(t,l,r):
    f=[(n if n<4 else 7-n) for n in (t,l,r)];odd=tuple(f) in ((1,3,2),(3,2,1),(2,1,3));return (odd+sum(n>3 for n in (t,l,r)))%2==0
def hexmask(size,p,grow=0):
    m=Image.new('L',size);ImageDraw.Draw(m).polygon([p[i] for i in (0,1,4,5,6,3)],fill=255)
    return m.filter(ImageFilter.MaxFilter(grow)) if grow else m
def rub(im,spots):
    m=np.zeros((im.height,im.width),np.uint8)
    for x,y,rx,ry,t in spots:cv2.ellipse(m,((x,y),(2*rx,2*ry),t),255,-1)
    im.paste(Image.fromarray(cv2.inpaint(np.asarray(im).copy(),m,4,cv2.INPAINT_TELEA)))
def shape(im,pts):
    k=Image.new('L',(im.width*4,im.height*4));ImageDraw.Draw(k).polygon([(x*4,y*4) for x,y in pts],fill=255);return k.resize(im.size,Image.LANCZOS)
def stand(im):
    """Trampoline: add the lowered hand's missing pointing finger, and join the grass and rim up to the speed lines."""
    a=np.array(im).astype(int)
    for y in range(726,737):
        for x in range(262,352):
            r,g,b=a[y,x]
            if g>r+25 and g>90 and r>14: a[y,x]=(4,122,48)
    for y0,h,sl in ((736.6,2.2,-.02),(748.6,2.6,-.02)):
        for x in range(268,346):
            m=y0+(x-307)*sl
            for y in range(int(m-1),int(m+h+1)):
                if m<=y+.5<=m+h: a[y,x]=(10,8,6)
    im=Image.fromarray(a.clip(0,255).astype('uint8'))
    s=8;x0,y0=690,525;big=im.crop((x0,y0,768,600)).resize((78*s,75*s),3);d=ImageDraw.Draw(big)
    P=lambda x,y:((x-x0)*s,(y-y0)*s)
    def cap(p,q,r0,r1,c):
        for i in range(61):
            t=i/60;x=p[0]+(q[0]-p[0])*t;y=p[1]+(q[1]-p[1])*t+1.2*math.sin(math.pi*t)*-1;r=r0+(r1-r0)*t
            d.ellipse([*P(x-r,y-r),*P(x+r,y+r)],fill=c)
    A,B=(724,553.5),(747,560)
    cap(A,B,5.6,5.0,(10,8,6))
    cap((715,551.5),B,4.4,3.3,(253,176,112))
    d.line([P(727,551.2),P(737,552.2)],fill=(10,8,6),width=int(1.5*s))
    d.arc([*P(745.4,556.8),*P(750,562.4)],-80,60,fill=(190,95,50),width=5)
    im.paste(big.resize((78,75),Image.LANCZOS),(x0,y0));return im

def fix(im,n):
    """small slips the reviewers found"""
    if n=='pots':rub(im,[(363,371,4,4.5,0),(508,377,4,4,0),(544,379,4,3.5,0)])
    if n=="tramp":im.paste(stand(im))
    if n=='dive':rub(im,[(139.2,579,3,2.6,-30)])
    if n=='hands':rub(im,[(657,273,17,5,-22)])
    if n=='slowmo': # the little finger of his back hand
        k=im.crop((700,665,760,710)).resize((480,360),Image.LANCZOS);o=np.asarray(k).astype(int);f=k.copy();d=ImageDraw.Draw(f)
        for w,c in ((8.6,(12,8,8)),(4.6,(176,88,36))):
            q=[((x-700)*8,(y-665)*8) for x,y in ((710,684.5),(719,685),(729,687.5),(738,692))];d.line(q,fill=c,width=int(w*8),joint='curve')
            for x,y in q:d.ellipse((x-w*4,y-w*4,x+w*4,y+w*4),fill=c)
        blue=Image.fromarray(((o[...,2]>o[...,0]+40)*255).astype(np.uint8)) # behind the other fingers
        k.paste(f,(0,0),blue);im.paste(k.resize((60,45),Image.LANCZOS),(700,665))
    if n=='zigzag': # a scrap of yellow behind the die
        k=shape(im,[(423,471.5),(437,470.5),(445,471),(458,480),(472,496),(482,508),(470,500.5),(440,482.5)])
        g=Image.new('RGB',im.size);g.paste(im.crop((460,445,540,500)),(420,458));im.paste(g,(0,0),k)
    if n=='ghost': # let the planks show through the shadow, so it isn't a hole
        d=ImageDraw.Draw(im);d.line((338,739.5,462,739.5),fill=(8,8,8),width=4)
        a=np.asarray(im).astype(np.float32);R,G,B=a[...,0],a[...,1],a[...,2];m=np.zeros(R.shape,np.float32) # clouds that don't match the sky outside, half a star under the cost
        for x0,y0,x1,y1 in ((193,398,285,462),(480,430,573,500)):m[y0:y1,x0:x1]=((R>B-22)&(R>G))[y0:y1,x0:x1]
        m=cv2.dilate(m,np.ones((5,5)));m[:,:191]=0;m[:,575:]=0;m[205:268,72:124]=1;m[625:634,518:546]=1
        for x0,y0,x1,y1 in ((180,396,193,466),(560,428,592,502)): # and their peach tint in the glass edge
            t=a[y0:y1,x0:x1];p=((t[...,0]>t[...,1]+4)&(t[...,0]>150)&(m[y0:y1,x0:x1]<1))[...,None];t[:]=np.where(p,(203,228,216),t)
        ok=1-cv2.dilate(m,np.ones((3,3)));ok*=((B>R+35)&(B>G+45));w=cv2.GaussianBlur(ok,(0,0),14)[...,None]
        sky=cv2.GaussianBlur(a*ok[...,None],(0,0),14)/np.maximum(w,1e-4)+np.random.default_rng(2).normal(0,2.2,R.shape)[...,None]
        s=cv2.GaussianBlur(m,(0,0),.7)[...,None];im.paste(Image.fromarray((a*(1-s)+sky*s).clip(0,255).astype(np.uint8)));d=ImageDraw.Draw(im)
        k=shape(im,[(383,772),(364,776),(186,840),(180,847),(187,854),(368,930),(383,933),(398,930),(582,854),(589,847),(582,840),(402,776)])
        w=Image.new('RGB',im.size,(52,16,9));e=ImageDraw.Draw(w);rng=np.random.default_rng(4)
        for x in range(190,590,7): # grain runs toward the same far point as the planks
            y=rng.integers(775,905);f=lambda y,x=x:383+(x-383)*(y-420)/430;y2=y+rng.integers(14,46);e.line((f(y),y,f(y2),y2),fill=(26,8,6),width=1)
        for a in ((268,800,236,887),(383,768,383,938),(499,800,531,887)):e.line(a,fill=(8,6,6),width=5)
        im.paste(w,(0,0),k)
for n,(s,num,p) in C.items():
    im=Image.open(D+f'{s}.png').convert('RGB')
    if n=='lids': # this die came with wrong dots: rub them out first
        a=np.asarray(im).copy();m=np.zeros(a.shape[:2],np.uint8)
        for x,y,rx,ry,t in ((684,434.5,8,7,-60),(662.5,453.5,8,7,-60),(693,450.5,8,7,-60),(670.5,468.5,8,7,-60),(716,476,8,6,-20),(687,488.5,8,6,-20),(699,496,8,6,-20)):
            cv2.ellipse(m,((x,y),(2*rx,2*ry),t),255,-1)
        im=Image.fromarray(cv2.inpaint(a,m,4,cv2.INPAINT_TELEA))
        k=Image.new('L',(im.width*4,im.height*4));ImageDraw.Draw(k).polygon([(x*4,y*4) for x,y in ((698,417),(719,431),(732.5,449),(740,467.5),(727,461),(713.5,454),(712,448))],fill=255)
        im.paste(im.getpixel((708,433)),(0,0),k.resize(im.size,Image.LANCZOS)) # the narrow side: flat cream again
        assert real(4,2,1) # same turn: left, bottom, right
        t,l,c,r,bl,b=(694,413),(646,450),(711,456),(746,474),(665,492),(698,510);f=(729,431)
        paint(im,[(4,[t,c,bl,l]),(2,[bl,c,r,b]),(1,[t,f,r,c])],r=.11)
    elif num:
        assert real(*num),(n,num);t,l,c,r,bl,b,br=p
        t=(t[0]*.93+c[0]*.07,t[1]*.93+c[1]*.07) # the outline is thickest at the back: keep the top dots in the middle
        top=[l,c,r,t] if n=='drop' else [t,l,c,r] # keeps the 3 clear of the parachute's ring
        fix(im,n);paint(im,[(num[0],top),(num[1],[l,c,b,bl]),(num[2],[c,r,br,b])],alpha=.8 if n=='ghost' else 1,ink=(236,255,240) if n=='ghost' else (22,19,20))
    if n=='slowmo': # fading copies of the finished die along its bounce
        die=im.copy();m=hexmask(im.size,p).filter(ImageFilter.GaussianBlur(5)).point(lambda v:255 if v>132 else 0).filter(ImageFilter.GaussianBlur(.8));clean=im.copy()
        for dx,dy,o in ((-128,112,.42),(-72,46,.68)):
            q=clean.copy();q.paste(die,(dx,dy));q=Image.blend(clean,q,o);k=Image.new('L',im.size);k.paste(m,(dx,dy));im.paste(q,(0,0),k)
        im.paste(die,(0,0),m)
    if n=='hands': # headroom, so the cost and level don't cover the fingertips
        sky=im.crop((470,0,768,128)).transpose(Image.FLIP_TOP_BOTTOM);big=Image.new('RGB',(im.width,991))
        for i,x in enumerate((470,172,-126)):big.paste(sky.transpose(Image.FLIP_LEFT_RIGHT) if i%2 else sky,(x,0))
        big.paste(im,(0,128));im=big
    if n=='dive':im=im.crop((0,0,768,893)) # so the level doesn't cover the die
    im.save(f'{O}/{n}.jpg',quality=92)
