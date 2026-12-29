from PIL import Image
import glob,os
O='/tmp/m/r2/site/img/season/'
for f in glob.glob('/tmp/m/r2/out/p6/*.png'):
    i=Image.open(f);n=os.path.basename(f)[:-4];i=i.convert('RGB') if n.startswith('pool') else i
    if n.endswith('-sh'):a=i.getchannel('A').point(lambda v:max(0,min(255,int((v-22)*.62))));i=Image.merge('RGBA',[Image.new('L',i.size,v) for v in(8,60,120)]+[a])
    i.save(O+n.replace('pool-','p6-')+'.webp',quality=84)
for b in('towel','lounge'):
    i=Image.open(f'/tmp/m/r2/out/hang-{b}.png');i=i.crop(i.getbbox());i.resize((420,round(i.height*420/i.width)),3).save(O+f'hang-{b}.webp',quality=86);print(b,i.size)

i=Image.open('/tmp/m/r2/out/p6/secret.png').crop((268,60,632,560));i.resize((168,231),3).save(O+'secret-i.webp',quality=86)
