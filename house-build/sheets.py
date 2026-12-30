from PIL import Image,ImageDraw,ImageFont
import glob
D='/tmp/h/out/';P='/mnt/project-files/house-redesign/'
f=[x for x in glob.glob('/mnt/project-files/menus/unity/fonts/*') if 'Big' in x and x.lower().endswith(('ttf','otf'))][0];F=ImageFont.truetype(f,54)
try:F.set_variation_by_axes([900])
except Exception:pass
def sheet(cols,o,w,gap=40,top=96):
    ims=[[Image.open(D+n+'.png').convert('RGB') for n in c[1]] for c in cols];ims=[[i.resize((w,int(i.height*w/i.width)),Image.LANCZOS) for i in c] for c in ims];H=max(sum(i.height+gap for i in c) for c in ims)+top
    s=Image.new('RGB',(len(cols)*(w+gap)+gap,H),'#fffaf0');d=ImageDraw.Draw(s)
    for k,(c,l) in enumerate(zip(cols,ims)):
        x=gap+k*(w+gap);d.text((x,18),c[0],fill='#141c33',font=F);y=top
        for i in l:s.paste(i,(x,y));y+=i.height+gap
    s.save(P+o,quality=90)
sheet([('Before',['now']),('New',['rest']),('Chat open',['up']),('House War',['war']),('Make a flag',['flag'])],'house-page.jpg',640)
sheet([('1. Hung sheet',['f-r1','f-r2']),('2. Cut like a die table',['f-t1','f-t2'])],'flag-shapes.jpg',900)
