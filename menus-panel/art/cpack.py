from PIL import Image,ImageFilter,ImageDraw
import os,sys
for f,n in((160,2),(204,3)):
    p=f'out/cool-{f}.png'
    if not os.path.exists(p): print('no',p); continue
    im=Image.open(p).convert('RGBA');W,H=im.size;by=H-int(.45*64*3)  # where the foot meets the table
    sh=Image.new('L',(W,H),0);d=ImageDraw.Draw(sh);d.ellipse((70,by-26,W-70,by+34),fill=190);sh=sh.filter(ImageFilter.GaussianBlur(16));t=Image.new('L',(W,H),0);ImageDraw.Draw(t).rounded_rectangle((92,by-14,W-92,by+7),8,fill=235);t=t.filter(ImageFilter.GaussianBlur(5))
    o=Image.new('RGBA',(W,H),(11,20,69,0));from PIL import ImageChops
    a=ImageChops.lighter(sh,t);o.putalpha(a);o.alpha_composite(im);o.save(f'site/img/cooler-{n}.webp',quality=90);print(n,W/3,H/3,os.path.getsize(f'site/img/cooler-{n}.webp')//1024)
