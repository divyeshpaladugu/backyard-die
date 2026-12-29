cd /tmp/m/r2; echo "$1" | tr ' ' '\n' | sed "s/.*/pool ${2:-40} ${3:-8} & 13/" >/tmp/j; timeout 170 bash p6.sh /tmp/j; python3 - $1 <<'P'
import sys
from PIL import Image
L=[Image.open(f'/tmp/m/r2/out/p6/pool-{i}.png').convert('RGB') for i in sys.argv[1:]];o=Image.new('RGB',(sum(i.width for i in L),L[0].height));x=0
for i in L:o.paste(i,(x,0));x+=i.width
o.save('/tmp/m/r2/out/p6a.png')
P
