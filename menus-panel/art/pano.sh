cd /tmp/m/r2; timeout 100 node pano.js x > /tmp/pn.txt; python3 - $1 <<'P'
import sys
from PIL import Image
X=[int(float(v)) for v in open('/tmp/pn.txt').read().split()];W=X[-1]+390
o=Image.new('RGB',(W*2,1688))
for i,x in enumerate(X):o.paste(Image.open(f'/tmp/pn-{i}.png').convert('RGB'),(x*2,0))
n=4;w=W*2//n
for i in range(n):o.crop((i*w,0,(i+1)*w,1688)).resize((w*3//4,1266),3).save(f'{sys.argv[1]}-part{i+1}-of-4.png')
q=Image.new('RGB',(1880,4*633))
o.resize((W,844),3).save('/tmp/pn-all.png')
t=o.resize((W*3//4,633),3)
for i in range(3):q.paste(t.crop((i*1300,0,min(t.width,(i+1)*1300),633)),(0,i*640))
q.crop((0,0,1300,1920)).save('/tmp/m/r2/out/st.png')
P
