from PIL import Image
import os
os.makedirs('site/img/house',exist_ok=True);t=0
for f in sorted(os.listdir('out/rh')):
    if f.endswith('.png'):
        a=Image.open('out/rh/'+f);a.save('site/img/house/'+f[:-3]+'webp',quality=84);t+=os.path.getsize('site/img/house/'+f[:-3]+'webp')
print(t//1024,'KB')
