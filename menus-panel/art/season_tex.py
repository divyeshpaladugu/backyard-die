import re,numpy as np,cv2,sys
sys.path.insert(0,'/tmp/m/r2');import season_cloth as sc
src=open('/tmp/m/paint.py').read();T=np.asarray(sc.tile(512,n=1)).astype(np.float32)
def flamingo(x,y):
    S=.34;i=((x/S)%1*511).astype(np.float32);j=((-y/S)%1*511).astype(np.float32);return cv2.remap(T,i,j,cv2.INTER_LINEAR)
exec(src.split("for n in['mullet'")[0]);body="for n in['mullet'"+src.split("for n in['mullet'")[1]
body=body.replace("save('classic',r)","pass").replace("dict(luau=luau,rugby=rugby,tiedye=tiedye,picnic=picnic)","dict(flamingo=flamingo)").replace("site/tex/","/tmp/m/r2/site/tex/")
exec(body)
