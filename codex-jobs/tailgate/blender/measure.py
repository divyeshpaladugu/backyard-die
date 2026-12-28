"""Compare sRGB in the same game-camera regions across saved review sheets."""
import sys
from pathlib import Path
from PIL import Image
import numpy as np

def measure(path):
    im=np.asarray(Image.open(path).convert('RGB'),dtype=float)[:,776:]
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
    print(Path(path).parent.name,len(table),'table RGB',table.mean(0).round(2),
          'percent',(table.mean(0)/2.55).round(2),'p95',(np.percentile(table,95,axis=0)/2.55).round(2))
    for name,cut in [('siding',im[164:280,92:145]),('lawn',im[560:706,34:163]),
                     ('front',im[1160:1320,44:396])]:
        print(name,cut.mean((0,1)).round(1),'luma',round(float(cut.mean((0,1))@[.2126,.7152,.0722]),1))

if __name__=='__main__':
    for name in sys.argv[1:]: measure(name)
