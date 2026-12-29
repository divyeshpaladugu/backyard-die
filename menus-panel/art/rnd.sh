cd /tmp/m/r2; rm -f out/s5-1*; (timeout 80 node s5.js 1 390 844 0,.16,.3,.5,.72,.9,1)& (timeout 60 node s5.js 1 390 844; timeout 40 node s5.js 1 360 640)& wait
python3 -c "
from PIL import Image
L=[Image.open(f'/tmp/m/r2/out/s5-1{n}.png').convert('RGB') for n in('-0-390','-0.16-390','-390','-0.5-390','-0.72-390','-0.9-390','-1-390','-360')];L=[a.resize((round(a.width*700/a.height),700),3) for a in L];o=Image.new('RGB',(sum(a.width for a in L[:4]),1400));x=0
for i,a in enumerate(L):
  if i==4:x=0
  o.paste(a,(x,i//4*700));x+=a.width
o.save('/tmp/m/r2/out/row.png')"
