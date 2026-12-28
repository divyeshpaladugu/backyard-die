"""Compare sRGB in the same game-camera regions across saved review sheets."""
import sys
from pathlib import Path
from PIL import Image
import numpy as np

def measure(path):
    im=np.asarray(Image.open(path).convert('RGB'),dtype=float)[:,-756:]
    assert im.shape==(1344,756,3)
    # Projected corners of the unchanged 4 x 8 foot surface at y = 2.5.
    # Inset each edge by 8 pixels to omit bevels and JPEG edge ringing.
    corners=np.array([[296.2,573.4],[602.5,599.7],[485.8,965.9],[-13,890.7]])
    y,x=np.ogrid[:1344,:756]
    mask=np.ones((1344,756),bool)
    for p,q in zip(corners,np.roll(corners,-1,axis=0)):
        dx,dy=q-p
        mask&=dx*(y+.5-p[1])-dy*(x+.5-p[0])>=8*np.hypot(dx,dy)
    table=im[mask]
    regions=[('table',table),('left wall',im[378:447,245:329]),
                        ('right door',im[392:459,616:678]),('near roof',im[1160:1310,97:394]),
                        ('far roof',im[520:570,211:465])]
    defense=Path(path).parent/'def.png'
    if defense.exists():
        view=np.array(Image.open(defense).convert('RGB'))
        regions.extend([('defense left',view[363:396,96:125]),('defense right',view[366:399,260:291])])
    metrics={}
    for name,region in regions:
        rgb=region.reshape(-1,3)/2.55
        luma=rgb@[.2126,.7152,.0722]
        metrics[name]=(luma.mean(),rgb.mean(0),rgb.max(0))
        print(name,'mean luma %',round(luma.mean(),2),'RGB mean/p95/max %',
              *(a.round(2) for a in (rgb.mean(0),np.percentile(rgb,95,axis=0),rgb.max(0))))

    return metrics

def white(header):
    # The direct term in the binary is already projected onto the roof.
    linear=np.array(header['sky'])+header['direct']
    return 100*(1.055*linear**(1/2.4)-.055)

if __name__=='__main__':
    for name in sys.argv[1:]: measure(name)
