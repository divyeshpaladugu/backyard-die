import numpy as np,cv2
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,binary_erosion as er
from masks import lab,ear_contours
from even import even
from guy import hatline,brim_y,beard,neck as neck_shape
import json;VW=json.load(open('../views.json'))
d=np.load('maps.npz');pos,nor,pid=d['pos'],d['nor'],d['pid'];T=pid.shape[0]
region=d["region"]
X=pos[...,0];Y=VW['ground']-pos[...,2];Z=-pos[...,1];n=nor/np.maximum(np.linalg.norm(nor,axis=2,keepdims=True),1e-6);nx,nz=n[...,0],-n[...,1]
sg=np.where(X<0,-1,1)
V=dict(front=(X+VW['cx_front'],Y,nz),back=(VW['cx_back']-X,Y,-nz),side=(VW['z0_side']-Z,Y,nx*sg))
# side view of the shoulder and body is mostly hidden by the arm there
SW={1:1.,2:1.,3:1.,4:1.,5:.0,6:.9,7:1.}
# Blend around anatomical landmarks. Local normals on a nostril, an
# eyelid or a beard lock should not switch cameras.
def smooth(a,b,x):
    t=np.clip((x-a)/(b-a),0,1)
    return t*t*(3-2*t)
ax=np.abs(X)
# Stop before the ear and well behind the outside corner of the eye.
# The boundary rolls toward the sideburn on the lower cheek.
seam=66-5*smooth(141,167,Y)-12*smooth(169,192,Y)
face=smooth(seam-3,seam+3,Z)
chin=smooth(30,62,Z)*smooth(68,40,ax)
face=face+(chin-face)*smooth(179,199,Y)
rear=smooth(-13,-58,Z)*smooth(74,51,ax)
throat=smooth(207,229,Y)*smooth(24,2,Z)
face=face+(smooth(-8,34,Z)-face)*throat
rear=rear+(1-face-rear)*throat
head_weights=dict(front=face,side=(1-face)*(1-rear),back=(1-face)*rear)
col=np.zeros((T,T,3),'f4');W=np.zeros((T,T),'f4')
for name,(sx,sy,f) in V.items():
    rgb,L=lab(name);rgb=even(rgb,L,lab)
    for p in range(1,8):
        i=pid==p;k=er(L==p,iterations={1:2,2:2,7:1}.get(p,8))
        if p==1 and name=='side':
            # Remove the original ear under the new shell.
            k[129:180,187:220]=False
        if not i.any() or not k.any():continue
        # colours of this part spread outward so nothing else can bleed in
        ix=edt(~k,return_distances=False,return_indices=True);fill=rgb[ix[0],ix[1]];far=edt(~k);sm=cv2.GaussianBlur(fill,(0,0),4);a=np.clip((far-1)/6,0,1)[...,None];fill=(fill*(1-a)+sm*a).astype(np.uint8)
        u=sx-.5
        if p==2 and name=='front':
            u+=2*smooth(25,66,Z)
        if p==1 and name=='front':
            u=u+2.2*smooth(60,32,ax)*smooth(252,194,Y)
            u-=sg*2.2*smooth(45,57,ax)*smooth(191,173,Y)
            # Use the uninterrupted tail of the opposite front brow.
            tail=(X>36)&(X<56)&(Y>114)&(Y<134)
            u[tail]=672-u[tail]
        if p==1 and name=='side':
            # Open up the cheek between the ear and the front projection.
            # Land on plain skin behind the eye at the join.
            u+=smooth(22,66,Z)*(21-12*smooth(139,158,Y))*smooth(177,162,Y)
            # The side picture includes lips and moustache at the front.
            # Reserve those pixels for the separate landmark pass.
            jaw=smooth(33,44,ax)*smooth(184,196,Y)*smooth(217,207,Y)
            u+=jaw*np.maximum(0,123-u)
        c=cv2.remap(fill,u.astype('f4'),(sy-.5).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f4')
        w=np.clip(f+.15,0,1)**({1:7,2:5}.get(p,4))+1e-6
        if name=='side':w=w*SW[p]
        if p==1:
            if name=='front':
                # Compensate for the studio shadow on the right cheek.
                lit=smooth(0,40,X)*smooth(131,150,Y)*smooth(192,170,Y)
                pass
                # Warm the shadow on the temple without washing out the cheek.
                temple=smooth(36,54,X)*smooth(139,154,Y)*smooth(183,169,Y)
                pass
                front_color=c[i].copy()
            if name=='side':
                # Match the two sources by row at the seam, before the
                # narrow crossfade. Use only head texels in the skin band.
                for sign in (-1,1):
                    near=(np.abs(Z[i]-seam[i])<2)&(Y[i]>106)&(Y[i]<188)&(sg[i]==sign)
                    rows=Y[i][near].astype(int)
                    delta=(front_color[near]-c[i][near])
                    sums=np.stack([np.bincount(rows,weights=q,minlength=300) for q in delta.T],1)
                    count=np.bincount(rows,minlength=300)[:,None].astype(float)
                    blur=lambda a:cv2.GaussianBlur(a,(1,15),2.4).reshape(a.shape)
                    bias=blur(sums)/np.maximum(1,blur(count))
                    target=i&(sg==sign)&(Y>104)&(Y<192)&(Z>15)
                    amount=smooth(32,65,Z[target])*smooth(182,166,Y[target])
                    bias=np.clip(bias,[-39,-48,-48],[34,28,20])
                    c[target]+=amount[:,None]*bias[Y[target].astype(int)]
                c*=1-.18*(smooth(54,68,ax)*smooth(29,12,Z)*smooth(-34,-12,Z))[...,None]
                # Preserve the profile curls down to the nape.
                nape=smooth(174,197,Y)*smooth(212,206,Y)*smooth(-24,-42,Z)
                nape_rgb=cv2.remap(fill,sx.astype('f4'),np.minimum(Y,193),cv2.INTER_LINEAR)
                c+=nape[...,None]*(nape_rgb-c)
            w=head_weights[name]
        if p==2:
            # Keep the camo panels independent of the cord and visor.
            w=dict(front=smooth(12,69,Z),back=smooth(-10,-70,Z),
                   side=smooth(37,67,ax))[name]+.001
        if p==3:
            neck=smooth(315,270,Y)
            w=w*(1-neck)+neck*dict(front=smooth(16,46,Z)+smooth(83,110,ax)*smooth(-24,20,Z),side=smooth(42,67,ax)*smooth(50,24,Z)*smooth(110,76,ax),
                                   back=smooth(-12,-57,Z)+smooth(83,110,ax)*smooth(20,-24,Z))[name]+.0001
        if name=='side' and p==3:w*=np.maximum(neck,smooth(118,132,ax)*smooth(400,375,Y))

        if p==7:c=c*0+np.where(Y>936,1,0)[...,None]*np.array([74,60,46],'f4')+np.where(Y>936,0,1)[...,None]*np.array([98,84,64],'f4')
        w=w*i;col+=c*w[...,None];W+=w
col/=np.maximum(W,1e-9)[...,None]
# Profile landmarks. Use the actual contour at each row to keep the
# nostril, moustache shadow and exposed lip just inside the cutout.
j=(pid==1)&(Y>131)&(Y<220)&(Z>52)
x,y,z=ax[j],Y[j],Z[j]
ref=np.array(Image.open('side.png'));ref[...,:3]=even(ref[...,:3],lab('side')[1],lab)
left=np.argmax(ref[:,:,3]>200,axis=1)
limit=np.interp(y-.5,np.arange(len(left)),left)
u=np.maximum(189.5-z,limit+1.1)
v=y-.5
side=cv2.remap(ref[:,:,:3],u[:,None].astype('f4'),v[:,None].astype('f4'),cv2.INTER_CUBIC)[:,0]
# Keep the centre of the nose and the moustache parting front-facing.
bridge=smooth(140,153,y)*smooth(180,175,y)*smooth(69,85,z)*smooth(4,13,x)
ala=smooth(150,160,y)*smooth(179,174,y)*smooth(73,83,z)*smooth(7,14,x)
moustache=smooth(172,179,y)*smooth(211,202,y)*smooth(58,71,z)*smooth(12,23,x)
lip=smooth(194,197,y)*smooth(207,203,y)*smooth(75,81,z)*smooth(2,9,x)
nasal=np.maximum(bridge,ala)*smooth(22,13,x)
stache=moustache*smooth(32,20,x)*smooth(76,85,z)*smooth(198,192,y)
mouth=lip*smooth(17,12,x)

profile=np.maximum.reduce([nasal,stache,mouth])
col[j]+=profile[:,None]*(side-col[j])

# Texture the ear shells independently of the head. Map across each row
# of skin to exclude the hair on both sides of the original ears.
def ear_samples(view, fraction, height):
    ys,lo,hi=np.array(ear_contours(view)).T
    v=np.clip(height,ys[0],ys[-1])
    a,b=np.interp(v,ys,lo),np.interp(v,ys,hi)
    u=a+np.clip(fraction,0,1)*(b-a)
    pixels=np.asarray(Image.open(view+'.png'))[:,:,:3]
    return cv2.remap(pixels,u[:,None].astype('f4'),v[:,None].astype('f4'),
                     cv2.INTER_LINEAR)[:,0].astype('f4')

j=region==1
x,y,z=ax[j],Y[j],Z[j]
z=z+6
width=np.sqrt(np.maximum(.11,1-((y-152)/24)**2))
side=ear_samples('side',.51-(z-4-.17*(y-152))/(28*width),y-.5)
rim=ear_samples('front',.5-(x-71+.12*(y-146))/(17*width),y)
# Keep the side view's ear bowl, wrap the lit front skin over the edge.
turn=smooth(.45,.94,(z-4)/(14*width))
ear_tone=.92-.15*smooth(0,7,z)-.07*smooth(9,15,z)
col[j]=(side+(rim-side)*turn[:,None])*ear_tone[:,None]

# Separate the lower jaw from the neck. Pixels under the rolled
# chin are hidden in the front picture, but visible in profile.
j=(pid==1)&(Y>183)&(Y<270)
q=[a[j] for a in (X,Y,Z)]
x,y,z=q
jaw=beard(q)
neck_dist=neck_shape(q)
cover=smooth(-1,5,neck_dist-jaw)*smooth(207,248,y)*smooth(0,25,z)
rgb,_=lab('side')
edge=np.interp(z,[0,10,24,40,61,74,86,95],[192,221,239,248,256,259,257,243])
u=np.clip(190-z,98,192).astype(int)
v=np.minimum(y,edge-4).astype(int)
dark=rgb[v,u]*np.array([.87,.86,.85])
under=cover*smooth(88,56,z)
col[j]=col[j]*(1-under[:,None])+dark*under[:,None]
# Ambient shadow in the channels between the actual chin locks.
j=(pid==1)&(Y>207)&(Y<263)&(Z>59)
x,y,z=ax[j],Y[j],Z[j]
envelope=np.interp(y,[207,217,235,247,256,263],[89,94,99,97,91,78])
depth=envelope-.0036*x*x-z
shadow=smooth(1.5,6,depth)*smooth(207,223,y)*smooth(62,85,z)*smooth(260,247,y)
col[j]*=(1-.16*shadow)[:,None]
# Remap the collar to a clean continuous strip inside the side reference.
# Arc length controls the lighting, cross-strip distance controls the seam.
j=region==2
s,t,h=d['surface'][j].T
arc=np.abs(s)
u=np.interp(arc,np.arange(8),[246,243,231,214,194,176,161,155])
upper=np.interp(u,[155,165,180,195,210,225,240,246],[255,249,239,230,223,219,216,216])
lower=np.interp(u,[155,165,180,195,210,225,240,246],[264,273,262,250,244,238,234,233])
v=upper+(lower-upper)*(.2+.6*t)
rgb,_=lab('side')
fabric=cv2.remap(rgb,u[:,None].astype('f4'),v[:,None].astype('f4'),cv2.INTER_LINEAR)[:,0]
value=1-.22*smooth(3,7,s)+.05*smooth(-3,-7,s)
value+=.16*np.exp(-((t-.91)/.042)**2)+.12*np.exp(-((arc-6.9)/.08)**2)
value*=.49+.51*smooth(-.65,1.15,h)
col[j]=fabric*value[:,None]

# Use the front shirt, excluding the photographed flaps and their shadows,
# beneath the folded cloth. Give the neckline an uninterrupted turned edge.
j=(pid==3)&(region==0)&(Y<314)&(Z>0)&(ax<106)
x,y,z=ax[j],Y[j],Z[j]
rgb,_=lab('front')
u=np.where(X[j]>0,442,230)
base=rgb[np.clip(y,264,314).astype(int),u].astype('f4')
opening=x-55*(336-y)/91
shade=1-.39*smooth(16,1,opening)+.48*np.exp(-((opening-2)/1.45)**2)
shade*=1-.23*smooth(292,264,y)*smooth(101,82,x)
outline=262+.5*(x-57)
shade*=1-.52*np.exp(-((y-outline-2)/4)**2)*smooth(50,59,x)*smooth(96,91,x)
mix=smooth(313,289,y)*smooth(106,92,x)
col[j]+=mix[:,None]*(base*shade[:,None]-col[j])

# Front photos show the beard over the neck. Sample below it for the
# throat, keeping the skin in shadow inside the V of the collar.
j=(pid==1)&(Y>222)&(Y<310)&(Z>0)
x,y,z=X[j],Y[j],Z[j]
q=[x,y,z]
weight=smooth(-1,4,beard(q)-neck_shape(q))*smooth(223,246,y)*smooth(0,27,z)*smooth(308,278,y)
skin=rgb[np.clip(y,271,308).astype(int),np.clip(336+x*.62,309,361).astype(int)]
shade=.66+.34*smooth(241,281,y)
col[j]+=weight[:,None]*(skin*shade[:,None]-col[j])

# Use the same arc as the geometry to unwrap the cord, so the diagonal
# twist follows the hat all the way to both ends.
i=pid==2
x,y,z=X[i],Y[i],Z[i]
a=np.abs(x)/68
cord=y-hatline(z)+7
brim=y-brim_y(x,z)
visor=(z>68-51*a*a)&(np.abs(brim)<5.2)
rgb,L=lab('side')
# The upper surface follows the profile's camo in both coordinates.
# Stop the projection at its rolled rim, before the photographed skin.
u=VW['z0_side']-np.clip(z,38,137)
v0=np.interp(z,[38,55,75,90,115,136],[106,101,91,88,91,94])
v1=np.interp(z,[38,55,75,90,110,125,136],[108,111,114,115,112,106,98])
v=np.clip(y,v0,v1)
top=rgb[v.astype(int),u.astype(int)].astype('f4')
top=np.where((top[:,0]>1.38*top[:,1])[:,None],np.array([117,107,80]),top)
shade=np.array([40,27,18])+smooth(3,-1,brim)[:,None]*19
rolled=smooth(-1.8,1.9,brim)
edge=np.array([124,116,88])-brim[:,None]*12
color=top+(edge-top)*smooth(-2.5,0,brim)[:,None]
color+=(shade-color)*rolled[:,None]*smooth(140,130,z)[:,None]
# A narrow line separates the visible hem from the shaded underside.
turn=smooth(v1-1,v1+3,y)*smooth(80,107,z)
color+=(shade-color)*turn[:,None]
# Darken the contact shadow under the rope and keep the profile
# texture off the underside of the brim.
band=(cord>3)&(z>15)&(z<86)
col[i]=np.where(band[:,None],np.array([75,61,43]),col[i])
col[i]=np.where(visor[:,None],color,col[i])
rope=(np.abs(cord)<4.7)&(z>15)&(z<89)&(~visor | (cord<3))
twist=np.sin(.83*x+.58*cord+.00005*x**3)
light=1.06-.062*cord-.12*twist-.28*smooth(2,4,cord)
cord_color=np.array([184,158,119])*light[:,None]
col[i]=np.where(rope[:,None],cord_color,col[i])
button=(y<39)&(np.hypot(x,z+20)<9)
col[i]=np.where(button[:,None],np.array([147,91,58]),col[i])
tex=np.clip(col,0,255).astype(np.uint8)
ix=edt(pid==0,return_distances=False,return_indices=True);tex=tex[ix[0],ix[1]]
Image.fromarray(tex).save('tex.png');print('ok')
