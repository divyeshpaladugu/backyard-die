exec(open('/tmp/m/r2/bake.py').read().split("R=S+'r2/it/'")[0]);R=S+'r2/it/'
save(sticker(Image.open(R+'flamingo.png'),260,8),'flamingo')
for n in('die-beach','die-pool','sh-flamingo'):save(sticker(Image.open(R+n+'.png'),240,8),n)
for g in('mullet','blond','backwards-hat','bearded'):save(sticker(Image.open(S+f'out/t/{g}-flamingo.png'),280,8),g+'-flamingo')
for g in('mullet','bearded'):
    i=Image.open(S+f'out/t/p-{g}.png').convert('RGBA');save(i.crop(i.getbbox()),'p-'+g)
em=Image.open(R+'../out/em.jpg').convert('RGB')
for n,b in(('em-sprinkler',(1360+345,28,1360+640,338)),('em-mower',(1040,3*340+28,1350,4*340-2))):
    c=em.crop(b);f=c.copy()
    for p in((0,0),(c.width-1,0),(0,c.height-1),(c.width-1,c.height-1)):ImageDraw.floodfill(f,p,(255,0,255),thresh=26)
    a=np.asarray(f);m=~((a[...,0]==255)&(a[...,1]==0)&(a[...,2]==255));A=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.6));c=c.convert('RGBA');c.putalpha(A)
    save(sticker(c.resize((c.width*2,c.height*2),Image.LANCZOS),260,8),n)
o=Image.new('RGB',(1500,560),(36,79,158));x=0
for i,n in enumerate(['flamingo','sh-flamingo','die-beach','die-pool','em-sprinkler','em-mower','mullet-flamingo','blond-flamingo','backwards-hat-flamingo','bearded-flamingo','p-mullet','p-bearded']):
    a=Image.open(O+n+'.webp').convert('RGBA');a.thumbnail((240,270));o.paste(a,((i%6)*250,(i//6)*280),a)
o.save(S+'r2/out/sa.png')
