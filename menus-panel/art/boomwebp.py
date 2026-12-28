from PIL import Image
import glob,os
o=Image.new('RGB',(8*200,4*338))
for i,d in enumerate(['cannonball','game-day','dice-storm','watermelon','roman-candle','flamingo','twister','lights-out']):
    F=[Image.open(f'bf/{d}/{k:02d}.jpg') for k in range(42)];w,h=F[0].size;c=w/585
    F=[f.crop((int(195*c),0,int(585*c),int(660*c))).resize((390,660)) for f in F]
    F[0].save(f'site/it/bo-{d}.webp',save_all=True,append_images=F[1:],duration=67,loop=0,quality=62,method=4)
    for j,k in enumerate((4,12,20,30)):o.paste(F[k].resize((198,335)),(i*200,j*338))
print(w,h);o.save('out/bf.jpg')
