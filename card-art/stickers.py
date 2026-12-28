"""The sticker look: glossy toy pictures (stk/<card>.png), dots painted on each blank die, cut out along the white edge,
set on a flat color. Writes the ten cards to OUTDIR/<card>.jpg and see-through stickers to OUTDIR/<card>.webp"""
import os,sys
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from dots import paint
D=os.path.dirname(os.path.abspath(__file__))+'/stk/';O=sys.argv[1];os.makedirs(O,exist_ok=True)
# card: background, the numbers on (top, left, right), corners: top, left, middle, right, bottom left, bottom, bottom right.
# Then which way a 2 or 3 leans on each side ('' or a letter in "tlr" to flip), so no dot lands under a flame or a hand.
C={'fireball':('#6d28d9',(5,1,3),[(385,402),(158,512),(383,640),(612,505),(186,790),(383,902),(604,762)],'r'),
'drop':('#0fb5c4',(1,4,2),[(372,565),(205,630),(380,728),(555,630),(210,870),(372,952),(550,870)],''),
'ghost':('#431260',(5,1,3),[(388,408),(212,480),(383,560),(572,480),(225,700),(388,775),(560,705)],'r'),
'zigzag':('#f0338f',(2,3,1),[(375,640),(205,705),(380,765),(552,705),(208,900),(380,980),(548,900)],'t'),
'pots':('#ff7a0a',(6,5,3),[(385,198),(258,262),(388,335),(510,258),(262,405),(387,470),(505,398)],''),
'dive':('#0b9a77',(5,3,6),[(683,141),(617,172),(686,204),(744,167),(617,246),(685,274),(742,240)],''),
'tramp':('#86d41a',(1,5,4),[(388,60),(232,150),(378,245),(553,145),(245,315),(380,398),(540,315)],''),
'hands':('#ffd21c',(4,1,5),[(384,527),(283,565),(384,608),(482,565),(283,690),(383,737),(478,688)],''),
'slowmo':('#45b3ff',(3,1,2),[(478,215),(275,330),(478,440),(727,320),(300,610),(480,705),(722,625)],''),
'lids':('#8a86f2',(6,2,4),[(602,57),(515,105),(620,172),(713,132),(487,222),(592,288),(672,238)],'')}
def real(t,l,r):
    f=[(n if n<4 else 7-n) for n in (t,l,r)];odd=tuple(f) in ((1,3,2),(3,2,1),(2,1,3));return (odd+sum(n>3 for n in (t,l,r)))%2==0
def mask(im):
    """the sticker without its background"""
    if im.mode=='RGBA':
        a=np.asarray(im)[...,3];m=(a>150).astype(np.uint8)
    else:
        a=np.asarray(im.convert('RGB')).copy();f=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8)
        for p in ((2,2),(765,2),(2,1021),(765,1021)):
            if not f[p[1]+1,p[0]+1]:cv2.floodFill(a,f,p,(0,0,0),(22,)*3,(22,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
        m=1-(f[1:-1,1:-1]>0).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(m);keep=np.isin(l,[i for i in range(1,n) if s[i,4]>400]).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(1-keep);keep[np.isin(l,[i for i in range(1,n) if s[i,4]<150])]=1 # pinholes
    keep=cv2.erode(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)));return cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.1)
W,H=768,1024;TOP,VIS=int((1024-893)*.35),893 # the part of the picture a card shows
# room for each sticker, in the visible part: left, top, right, bottom. The cost and level sit in the top corners
ROOM={'dive':(14,200,754,880),'lids':(70,170,640,874),'zigzag':(190,26,640,872),'drop':(150,40,618,876),'tramp':(100,24,668,874),'slowmo':(26,190,742,866),'hands':(22,190,746,870),'pots':(20,190,748,866),'ghost':(80,50,688,872),'fireball':(60,30,708,874)}
for k,(bg,num,c,flip) in C.items():
    im=Image.open(D+k+'.png');A=mask(im);rgb=im.convert('RGB') if im.mode=='RGB' else Image.fromarray(np.asarray(im)[...,:3])
    if k=='slowmo': # one pair of sleepy eyes is enough: they are on the stalks
        m=Image.new('L',rgb.size);d=ImageDraw.Draw(m);d.ellipse((55,497,102,536),fill=255);d.ellipse((143,506,210,542),fill=255)
        rgb=Image.fromarray(cv2.inpaint(np.asarray(rgb).copy(),np.asarray(m),9,cv2.INPAINT_TELEA))
    assert real(*num),(k,num);t,l,mi,r,bl,b,br=c;Q=[[l,t,r,mi],[l,mi,b,bl],[mi,r,br,b]]
    for i,s in enumerate('tlr'):
        if s in flip and s!='t':Q[i]=Q[i][1:]+Q[i][:1]
    paint(rgb,list(zip(num,Q)),r=.1,ink=(20,20,26))
    st=rgb.convert('RGBA');st.putalpha(Image.fromarray((A*255).astype(np.uint8)));x0,y0,x1,y1=Image.fromarray((A>.5).astype(np.uint8)*255).getbbox();st=st.crop((x0-2,y0-2,x1+2,y1+2))
    a0,b0,a1,b1=ROOM[k];z=min((a1-a0)/st.width,(b1-b0)/st.height);st=st.resize((round(st.width*z),round(st.height*z)),Image.LANCZOS);x=round((a0+a1-st.width)/2);y=TOP+round((b0+b1-st.height)/2)
    o=Image.new('RGB',(W,H),bg);sh=Image.new('L',(W,H));sh.paste(st.getchannel('A'),(x+7,y+12));sh=sh.filter(ImageFilter.GaussianBlur(7)).point(lambda v:int(v*.34))
    o.paste(tuple(int(v*.18) for v in o.getpixel((0,0))),(0,0),sh);o.paste(st,(x,y),st);o.save(f'{O}/{k}.jpg',quality=88);st.thumbnail((420,420));st.save(f'{O}/{k}.webp',quality=86)
