import json,os;from PIL import Image,ImageFilter,ImageDraw
T='/mnt/project-files/menus/treasure/unity/Resources/Menu/'
m=json.load(open('/tmp/b/out/map.json'));D='/tmp/w/invite-v1/img/invite/';os.makedirs(D,exist_ok=True)
old=Image.open('/tmp/b/out/empty1.png').convert('RGB');e=Image.open('/tmp/b/out/empty.png').convert('RGB');
import numpy as np
q=np.asarray(e).astype('f4');kk=e.width/m['w'];Y1=round(349*kk);X0,X1=round(125*kk),round(415*kk);w=q[:Y1,X0:X1];o=np.clip((w[...,0]-w[...,2]*1.5)/60,0,1)[...,None];w[:]=w*(1-o)+np.clip(w*[1.2,1.36,1.3],0,255)*o;e=Image.fromarray(q.astype('u1'));f=Image.open('/tmp/b/out/full.png').convert('RGB').resize(e.size);k=e.width/m['w'];r=[round(v*k) for v in m['rack']]
def bay(i,items):
    b=[round(v*k) for v in m['prizes'][i]];p=e.crop(b).convert('RGBA');sh=Image.new('L',p.size,0);d=ImageDraw.Draw(sh);W,H=p.size;fl=H-round(4*k);A=[]
    for n,x,h in items:
        q=Image.open(T+n+'.png').convert('RGBA');q=q.crop(q.getbbox());hh=round(h*k);q=q.resize((round(q.width*hh/q.height),hh),Image.LANCZOS);cx=round(x*W);A.append((q,(cx-q.width//2,fl-hh)));d.ellipse((cx-q.width*.46,fl-3.4*k,cx+q.width*.5,fl+2.2*k),fill=170)
    p.paste((8,14,40),(0,0),sh.filter(ImageFilter.GaussianBlur(1.6*k)))
    for q,at in A:p.alpha_composite(q,at)
    f.paste(p.convert('RGB'),b[:2])
bay(0,[('coin_stack-big',.33,40),('coin_stack-big',.69,40),('coin_pile',.51,42)])
bay(1,[('dice_3',.52,43)]);bay(3,[('dice_3',.53,41)])
B=Image.open('/mnt/project-files/menus/unity/pictures/banners/b-guest@2x.jpg').convert('RGB');b=[round(v*k) for v in m['prizes'][2]];p=e.crop(b);w=round(136*k);h=round(w*302/1100);B=B.resize((w,h),Image.LANCZOS);fr=Image.new('RGB',(w+round(3*k),h+round(3*k)),(225,214,205));fr.paste(B,(round(1.5*k),)*2);x,y=p.width-fr.width-round(5*k),p.height-fr.height-round(3*k)
sh=Image.new('L',p.size,0);ImageDraw.Draw(sh).rectangle((x+2*k,y+2*k,x+fr.width+2*k,y+fr.height+2*k),fill=170);p.paste((8,14,40),(0,0),sh.filter(ImageFilter.GaussianBlur(2*k)));p.paste(fr,(x,y));f.paste(p,b[:2])
H_=Image.open('/tmp/b/out/hat.png').convert('RGB').resize(e.size);b=[round(v*k) for v in m['prizes'][4]];f.paste(H_.crop(b),b[:2])
e.save(D+'door.webp',quality=88);e.crop(r).save(D+'rack.webp',quality=92);
import numpy as np,cv2
a=np.asarray(f).astype('f4');z=np.asarray(old).astype('f4');M=np.full(a.shape[:2],255,'u1')
for b in m['shoes']:
    x0,y0,x1,y1=[round(v*k) for v in b];d=np.abs(a[y0:y1,x0:x1]-z[y0:y1,x0:x1]).max(2);g=cv2.GaussianBlur((d>22).astype('f4'),(0,0),2.5);g=cv2.dilate(g,np.ones((9,9)));g=np.clip(cv2.GaussianBlur(g,(0,0),3)*1.6-.1,0,1)
    for q in range(round(4*k)):
        w=q/(4*k);g[:,q]=np.minimum(g[:,q],np.maximum(w,(d[:,q]>40)));g[:,-1-q]=np.minimum(g[:,-1-q],np.maximum(w,(d[:,-1-q]>40)))
    M[y0:y1,x0:x1]=g*255
A_=np.asarray(Image.open('/tmp/b/out/mask.png').convert('RGBA').resize(e.size))[...,3];g=(A_>110).astype('u1');g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));o=cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)))-cv2.erode(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)));C_,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);S=np.zeros(g.shape,'u1');cv2.drawContours(S,C_,-1,70,-1);cv2.drawContours(S,C_,-1,255,round(1.7*k),cv2.LINE_AA)
Q=Image.new('RGBA',f.size,(255,255,255,0));Q.putalpha(Image.fromarray(S));Q.crop(r).save(D+'shape.webp',quality=90)
F=f.copy();F.putalpha(Image.fromarray(M));F.crop(r).save(D+'full.webp',quality=92);P_='/mnt/project-files/invites/redesign/pictures/';os.makedirs(P_,exist_ok=True);e.save(P_+'door.png');e.crop(r).save(P_+'rack.png');F.crop(r).save(P_+'full.png');Q.crop(r).save(P_+'shape.png');json.dump(m,open(P_+'map.json','w'));json.dump(m,open(D+'map.json','w'));print(e.size,k,[(x,os.path.getsize(D+x)) for x in os.listdir(D)])
