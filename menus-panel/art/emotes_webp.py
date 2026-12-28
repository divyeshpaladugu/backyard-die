import glob,numpy as np
from PIL import Image,ImageDraw,ImageFilter
F=sorted(glob.glob('/tmp/m/r2/ef/f*.png'));L=[np.asarray(Image.open(f).convert('L').crop((0,0,260,26))).astype(int) for f in F]
cut=[i for i in range(1,len(F)) if np.abs(L[i]-L[i-1]).mean()>1.5];print(len(F),cut)
def clip(a,b,n):
    out=[]
    for f in F[a:b]:
        c=Image.open(f).convert('RGB');d=ImageDraw.Draw(c);bg=c.getpixel((700,8));d.rectangle((0,0,175,26),fill=bg)
        k=c.copy()
        for x in range(0,1360,85):
            for y in(1,338):
                if sum(abs(p-q) for p,q in zip(k.getpixel((x,y)),bg))<24:ImageDraw.floodfill(k,(x,y),(255,0,255),thresh=26)
        z=np.asarray(k);m=~((z[...,0]==255)&(z[...,1]==0)&(z[...,2]==255));A=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7));c.putalpha(A);q=Image.new('RGBA',(480,400))
        # two behind and two in front, so all four are big enough to see on a phone
        for g,x,y in((1,185,0),(3,405,0),(0,75,72),(2,295,72)):
            p=c.crop((g*340+50,10,g*340+290,335));q.alpha_composite(p.crop((max(0,120-x),0,min(240,120+480-x),325)),(max(0,x-120),y))
        out.append(q)
    out[0].save(f'/tmp/m/r2/site/it/{n}.webp',save_all=True,append_images=out[1:],duration=67,loop=0,quality=72,method=3)
    out[len(out)//2].save(f'/tmp/m/r2/out/{n}.png')
cut=[0]+cut+[len(F)];clip(cut[-3],cut[-2],'mv-sprinkler');clip(cut[-2],cut[-1],'mv-mower')
