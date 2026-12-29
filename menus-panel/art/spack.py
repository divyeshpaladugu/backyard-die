from PIL import Image
import os,json
os.makedirs('site/img/season',exist_ok=True);t=0
for i in range(10):
    a=Image.open(f'out/s3/{i}.png').resize((864,814),Image.LANCZOS);p=f'site/img/season/slide-{i}.webp';a.save(p,quality=82);t+=os.path.getsize(p)
print('kB',t//1024)
X=json.load(open('out/sx.json'));out=[]
for k in '123':
    q=sorted(X[k]);import numpy as np
    v=np.arange(round(q[0][0]),q[-1][0]+.01,1.);out.append([int(v[0]),[round(float(x),2) for x in np.interp(v,[a for a,_ in q],[b for _,b in q])]])
print(json.dumps(out))
open('out/sx.txt','w').write(json.dumps(out).replace(' ',''))
