from PIL import Image
import sys
i=Image.open(f'/tmp/m/r2/out/full-{sys.argv[1]}.png').convert('RGB');n=5;h=-(-i.height//n)
o=Image.new('RGB',(n*400,h))
for k in range(n):o.paste(i.crop((0,i.height-(k+1)*h,390,i.height-k*h)),(k*400,0))
o.save(f'/tmp/f{sys.argv[1]}.png');print(o.size)
