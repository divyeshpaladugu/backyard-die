from PIL import Image,ImageEnhance
import os
os.makedirs('site/img/season',exist_ok=True)
for i in range(8):
    f=f'out/pp/{i}.png'
    if not os.path.exists(f):continue
    a=Image.open(f);a=a.resize((720,585),Image.LANCZOS);a.save(f'site/img/season/pool-{i}.webp',quality=84);print(i,os.path.getsize(f'site/img/season/pool-{i}.webp'))
