import sys
from PIL import Image
f=sys.argv[2:];I=[Image.open(x).convert('RGB') for x in f];o=Image.new('RGB',(sum(i.width+8 for i in I)-8,max(i.height for i in I)))
x=0
for i in I:o.paste(i,(x,0));x+=i.width+8
o.save(sys.argv[1])
