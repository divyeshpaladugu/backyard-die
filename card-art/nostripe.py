"""Takes the red stripe off the Big pots drawing: fills it with the steel just below it, mirrored. b2-more-b.png -> b2-pots.png"""
import os
import numpy as np
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/out/'
a=np.asarray(Image.open(D+'b2-more-b.png').convert('RGB')).astype(np.float32);o=a.copy()
X0,Y0=12,523;c=X0+537/3;half=(957-118)/6
for x in range(X0+38,X0+320):
    k=1-np.sqrt(max(0,1-((x-c)/half)**2)*.93+.07) # the stripe curves up toward both sides
    r,g,b=a[:,x].T;m=np.where((r-np.maximum(g,b)>28))[0];m=m[(m>Y0+280)&(m<Y0+355)]
    if len(m)<3:t=Y0+311-33*k;q=Y0+351-37*k
    else:t=min(m.min(),Y0+311-30*k);q=max(m.max(),Y0+350-30*k)
    t=int(round(t))-3;q=int(round(q))+3
    for y in range(t,q+1):
        w=min(1,(y-t+1)/4);o[y,x]=a[y,x]*(1-w)+a[2*q-y+1,x]*w if y-t>=3 else a[t-1,x]*(1-w)+a[2*q-y+1,x]*w
Image.fromarray(o.clip(0,255).astype(np.uint8)).save(D+'b2-pots.png')
