cd /tmp/m/r2; rm -f /tmp/js; for n in $1;do echo "$n ${2:-80} ${3:-12}">>/tmp/js;done; timeout 170 bash p6.sh /tmp/js; python3 - $1 <<'P'
import sys
from PIL import Image
L=[Image.open(f'/tmp/m/r2/out/p6/{i}.png') for i in sys.argv[1:]];W=0;X=[];x=y=h=0
for i in L:
    if x+i.width>1600:x=0;y+=h;h=0
    X.append((x,y));x+=i.width;h=max(h,i.height)
o=Image.new('RGBA',(1600,y+h),'#2fb3e8')
for i,p in zip(L,X):o.alpha_composite(i,p)
o.convert('RGB').save('/tmp/m/r2/out/sp.png');print(o.size)
P
