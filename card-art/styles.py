"""Cuts the second round of styles (four cards each) into out/styles/<style>/<card>.jpg"""
import os,sys,re
import numpy as np
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/';O=sys.argv[1]
src=open(D+'cut.py').read();exec(src[src.index('def spans'):src.index('N=[[')])
for s in ['lino','comic','tattoo','match','fortune']:
    os.makedirs(f'{O}/{s}',exist_ok=True)
    try:P=panels(D+f'out/{s}.png',2,2)
    except AssertionError:
        im=Image.open(D+f'out/{s}.png').convert('RGB');W,H=im.size;P=None
        b={'lino':(27,27,416,560,446,30,834,555,27,592,416,1122,446,592,834,1122),'comic':(20,20,418,562,440,20,842,562,20,586,418,1130,440,586,842,1130),'tattoo':(0,0,418,564,442,0,864,564,0,588,418,1152,442,588,864,1152),'fortune':(20,20,408,554,450,20,842,554,20,596,408,1130,450,596,842,1130)}[s]
        P=[im.crop(b[i:i+4]) for i in range(0,16,4)]
    for n,p in zip(['fireball','lids','ghost','feet'],P):
        m=int(p.width*(.03 if s=='lino' else .012));p=p.crop((m,m,p.width-m,p.height-m))
        if s=='tattoo' and n=='lids': # the drink came out brown: make it water
            a=np.asarray(p).astype(int).copy();h,w=a.shape[:2];y0,y1,x0,x1=int(h*.6),int(h*.665),int(w*.25),int(w*.56);q=a[y0:y1,x0:x1];k=(q[...,0]-q[...,2]>35)&(q[...,0]<185)&(q[...,0]-q[...,1]<75);L=q.mean(2);q[k]=np.stack([L*.75+20,L*.95+45,L+75],2)[k].clip(0,255);p=Image.fromarray(a.astype(np.uint8))
        p.save(f'{O}/{s}/{n}.jpg',quality=90)
# third round, painted by Codex: even sheets, so halves are enough
for s in ['mystic','toon','skate','crate','pulp','magic','mystic2','fortune2','fortune3','toon2','toon3','nineties-a','nineties-b','sixties-a','sixties-b']:
    os.makedirs(f'{O}/{s}',exist_ok=True);im=Image.open(D+f'out/{s}.png').convert('RGB');W,H=im.size;m=22 if s[:4]=='toon' else 13 if s[-2]!='-' else 12;g=20 if s[:4]=='toon' else 12
    for n,x,y in(('fireball',0,0),('lids',1,0),('ghost',0,1),('feet',1,1)):
        im.crop((W//2+g if x else m,H//2+g if y else m,W-m if x else W//2-g,H-m if y else H//2-g)).save(f'{O}/{s}/{n}.jpg',quality=90)
