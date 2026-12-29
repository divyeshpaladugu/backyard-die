from PIL import Image,ImageDraw,ImageFont
import glob
o='/tmp/m/r2/out/ba-';fs=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Obl' not in f and 'Ital' not in f];F=ImageFont.truetype(fs[0],52)
im=Image.new('RGB',(2140,1580),'#fffaf0');d=ImageDraw.Draw(im);x=40
for n,t in(('old-0.2','Before'),('new-0.2','After')):
    im.paste(Image.open(f'{o}{n}.png').convert('RGB').resize((660,1428),Image.LANCZOS),(x,110));d.text((x,30),t,font=F,fill='#141c36');x+=690
d.text((x,30),'After, up close',font=F,fill='#141c36');a=Image.open(o+'new-0.02.png').convert('RGB');b=Image.open(o+'new-0.2.png').convert('RGB')
im.paste(a.crop((440,470,1000,1040)).resize((680,692),Image.LANCZOS),(x,110));im.paste(b.crop((330,860,890,1430)).resize((680,692),Image.LANCZOS),(x,846));im.save('/tmp/m/r2/out/ba.png')
