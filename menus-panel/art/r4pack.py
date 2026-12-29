from PIL import Image
import os,glob
for f in glob.glob('site/img/house/*'):os.remove(f)
t=0
for f in glob.glob('out/r4/*.png'):
    p='site/img/house/'+os.path.basename(f)[:-3]+'webp';Image.open(f).save(p,quality=84);t+=os.path.getsize(p)
print(t//1024,'KB')
