from kit import *
import r3art
from PIL import Image,ImageDraw
def cl(k):
    S=512;im=Image.new('RGB',(S,S),'#1f7a45');d=ImageDraw.Draw(im,'RGBA')
    if k=='flannel':
        q=102
        for i in range(-1,6):d.rectangle((i*q,0,i*q+43,S),fill=(20,38,79,140));d.rectangle((0,i*q,S,i*q+43),fill=(20,38,79,140))
        for i in range(-1,6):
            for o,c in((70,'#ffd84a'),(20,'#e8efe2')):d.rectangle((i*q+o,0,i*q+o+5,S),fill=c);d.rectangle((0,i*q+o,S,i*q+o+5),fill=c)
    else:
        d.rectangle((0,0,S,S),fill='#1c1f2b');d.polygon([(186,30),(326,30),(256,330)],fill='#fffaf0')
        for x in(212,234,278,300):d.line((x,30,256+(x-256)*.25,250),fill='#c9cfdd',width=4)
        for a in(-1,1):d.polygon([(256+a*70,20),(256+a*122,40),(256+a*96,170),(256,350)],fill='#3a4058')
        for y in(150,195,240):d.ellipse((249,y-7,263,y+7),fill='#1c1f2b')
        d.polygon([(256,80),(206,52),(206,112)],fill='#e02a1a');d.polygon([(256,80),(306,52),(306,112)],fill='#e02a1a');d.ellipse((243,67,269,95),fill='#a81a0e')
        im=im.transpose(Image.FLIP_TOP_BOTTOM).transpose(Image.FLIP_TOP_BOTTOM)
    p=f'/tmp/m/r2/cl-{k}.png';im.save(p);return p
r3art.cloth=cl
def tuxs():
    r3art.shirt('tux','#1c1f2b')()
    M=[o for o in bpy.context.scene.objects if o.type=='MESH']
    for o in M[1:-1]:bpy.data.objects.remove(o)
    tor(mat('#0f111a',.8),(-.0,-.1,1.1),.24,.045,(1.9,0,.24))
def glass():
    m=mat('#7fdcc8',.42,glass=.35);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Subsurface Weight'].default_value=.25;die(m,mat('#fffaf0',.4),s=1.65)
J={'sh-flannel':r3art.shirt('flannel','#1f7a45'),'sh-tux':tuxs,'die-seaglass':glass}
for k in sys.argv[1:]:
    s=reset();J[k]();shot(k,s);a=Image.open(f'/tmp/m/r2/it/{k}.png');a=a.crop(a.getchannel('A').point(lambda v:255*(v>12)).getbbox());a.thumbnail((240,240));a.save(f'/tmp/m/r2/site/it/{k}.webp',quality=88)
