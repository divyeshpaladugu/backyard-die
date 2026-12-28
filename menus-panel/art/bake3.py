exec(open('/tmp/m/r2/bake.py').read().split("R=S+'r2/it/'")[0]);R=S+'r2/it/'
for n,o in[('coin_stack_plain','coin_stack'),('coin_stack','coin_stackcup'),('coin_cup','coin_cup')]:
    i=Image.open(R+n+'.png');save(sticker(i,150,6,8,False),o);save(sticker(i,260,8),o+'-s')
save(sticker(Image.open(R+'coin_pile.png'),280,8),'coin_pile')
for k in 'stripe red picnic rugby luau tiedye'.split():save(sticker(Image.open(R+f'sh-{k}.png'),240,8),'sh-'+k)
