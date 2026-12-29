from PIL import Image
import glob,os
D='/tmp/m/r2/out/s5/';O='/tmp/m/r2/site/img/season/'
for f in glob.glob(D+'*.png'):
    n=os.path.basename(f)[:-4]
    if n=='all':continue
    i=Image.open(f);i.save(O+n+'.webp',quality=82)
    if n=='frame':i.crop((0,700,i.width,704)).save(O+'frame-mid.webp',lossless=True)
print(sorted(os.listdir(O)))
