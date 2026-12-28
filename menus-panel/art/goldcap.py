# a ball of polished gold in a bright room: what the gold cup looks up its shine from (matcap), 256 x 256
import numpy as np
from PIL import Image
S=512;y,x=np.mgrid[0:S,0:S];X=(x+.5)/S*2-1;Y=1-(y+.5)/S*2;R=np.hypot(X,Y);k=np.minimum(1,.995/np.maximum(R,1e-6));X*=k;Y*=k;Z=np.sqrt(np.maximum(0,1-X*X-Y*Y))
rx,ry,rz=2*Z*X,2*Z*Y,2*Z*Z-1
az=np.arctan2(rx,rz)  # 0 = back at you
s=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
side=1-s(.86,1.0,np.abs(ry))       # the lamps fade out toward straight up and straight down
box=lambda v,c,w,f:s(-f,f,w-np.abs(v-c))*side
L=.30+.28*s(-.05,.5,ry)            # room, lighter above
L+=.16*s(.1,-.7,ry)                # floor bounce
L*=1-.42*box(az,-.15,.20,.12)-.50*box(az,1.65,.30,.18)-.35*box(az,-1.75,.22,.15) # dark flags, for contrast
L+=1.15*box(az,-.85,.26,.07)*s(-.9,.0,ry+.4)  # big window at the left
L+=.70*box(az,.75,.10,.05)+.38*box(az,1.12,.05,.03)          # two thin lamps at the right
L+=.55*box(az,2.6,.3,.2)+.45*box(az,-2.6,.3,.2)
L+=.8*s(.75,.95,ry)
F0=np.array([1.0,.50,.055]);fres=.35*(1-Z)[...,None]**4
C=L[...,None]*(F0*(1-fres)+fres)+.05*np.array([1,.6,.1]);hot=np.clip(L-1.0,0,1)[...,None];C=C*(1-hot*.5)+hot*.5*np.array([1.35,1.12,.6])
C=np.clip(C*1.15,0,1)**(1/2.2)
Image.fromarray((C*255).astype(np.uint8)).resize((256,256),Image.LANCZOS).save('site/items/gold.jpg',quality=93)
