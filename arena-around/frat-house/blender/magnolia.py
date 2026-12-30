"""Broad, waxy evergreen leaves and open saucer flowers."""
from kit import *
from PIL import Image
from place import SUN

def leaf_tile(cell,n):
    # Simple ovate outline, pale midrib and diffuse sky reflection.
    t,s=np.mgrid[0:n*3,0:n*3].astype('f')/(n*3-1)
    t=1-t
    s=s*2-1
    sign=1 if cell%2 else -1
    s+=sign*.028*np.sin(t*np.pi)
    w=np.maximum(0,np.sin(np.pi*t))**.58*(.8+.19*t)
    a=s/np.maximum(.01,w)
    inside=(abs(s)<w)&(t>.015)&(t<.997)
    vein=(t-.154*abs(s)-.072*s*s)*12
    grain=(np.cos(vein*math.tau)*.5+.5)**10
    value=.62+.22*t+.055*sign*np.sign(a)+.085*np.minimum(1,a*a)+.055*grain
    bright=np.exp(-((a*sign-.41)**2)*6.2-((t-.67)*2.8)**2)
    mid=np.exp(-s*s*980)*(1-.51*t)
    tone=([75,115,43],[63,99,49],[101,134,56],[135,116,62])[cell]
    rgb=value[:,:,None]*np.array(tone)
    rgb+=bright[:,:,None]*[51,54,45]+mid[:,:,None]*[116,109,62]
    rgb+=np.exp(-((np.abs(a)-.94)**2)*260)[:,:,None]*[26,25,11]
    pix=np.dstack([np.clip(rgb,0,255),inside*255])
    return Image.fromarray(pix.astype('u1')).resize((n,n),Image.Resampling.LANCZOS)

def blade(cards,root,delta,across,cell,light):
    vs=[]
    corners=[(0,0),(1,0),(1,1),(0,1)]
    for x,y in corners:
        p=root+y*delta+(x-.5)*across
        if p.z > -11.02: return
    for x,y in corners:
        v=cards.bm.verts.new(root+y*delta+(x-.5)*across)
        v[cards.color]=(*np.clip(light*(.64+.36*y),.015,1),1)
        vs.append(v)
    for loop,(x,y) in zip(cards.bm.faces.new(vs).loops,corners):
        loop[cards.uv].uv=((cell+.015+x*.97)*.25,1-(.985-y*.97)*.25)

def bloom(p,axis,scale):
    # Two rings of overlapping spoon-shaped petals and a golden cone of carpels.
    bm=bmesh.new()
    attrs=bm.verts.layers.float_color.new('alb')
    side=axis.orthogonal().normalized()
    for j in range(9):
        a=j*2.4
        radial=side*math.cos(a)+axis.cross(side)*math.sin(a)
        around=axis.cross(radial)
        rise=.41 if j<5 else .92
        prev=None
        for i,(r,w,h) in enumerate([(.008,.047,0),(.118,.107,.086),(.261,.109,.119),(.324,.051,.146)]):
            row=[]
            for k in [-1,0,1]:
                q=radial*r*(1.12-rise*.44)+around*k*w+axis*(h+rise*r*.72+.027*abs(k))
                v=bm.verts.new(p+q*scale)
                v[attrs]=(*lin(['#ceaf65','#fff0be','#fff8e0','#fffdf5'][i]),0)
                row.append(v)
            if prev:
                for k in range(2):
                    vs=[prev[k],row[k],row[k+1],prev[k+1]]
                    bm.faces.new(vs)
                    back=[]
                    for v in reversed(vs):
                        u=bm.verts.new(v.co-axis*.008)
                        u[attrs]=v[attrs][:]
                        back.append(u)
                    bm.faces.new(back)
            prev=row
    o=obj('bloom',bm,smooth=True)
    o.data.materials.append(material())
    return [o,tube([p+axis*.04,p+axis*.18*scale,p+axis*.242*scale],[.058,.061,.03],'#e7ac34',7)]

def magnolia(hard,soft,cards):
    from house import group,weather
    rng=random.Random(923)
    tau=math.tau
    def bark(p,n):
        k=.92+.18*noise.noise(V((p.x*5,p.y*1.3,p.z*5)))+.09*noise.noise(p*17)
        return lin('#785b43')*k
    root=V((4.18,0,-13.63))
    trunk=[tube([root+V(d) for d in [(0,0,0),(-.04,.28,.06),(-.09,1.23,.15),
            (-.226,2.41,.091),(-.18,3.84,0),(-.491,5.18,-.165),(-.24,6.92,-.24),(.36,8.29,-.41),(.74,10.18,-.41)]],
            [.66,.503,.418,.362,.343,.308,.237,.17,.094],bark,12)]
    for j in range(7):
        a=j*2.4
        d=V((math.cos(a),0,math.sin(a)))
        trunk.append(tube([root+V((0,.75,0)),root+.48*d+V((0,.14,0)),root+rng.uniform(.94,1.49)*d],
                          [.25,.217,.03],bark,7))
    tips=[]
    petals=[]
    # Low, spreading limbs frame the doorway without crossing either player.
    forks=[[(3.94,4.1,-13.62),(3.26,5.01,-13.5),(2.51,5.68,-13.26),(1.7,6.23,-13.4),(.91,6.77,-13.21)],
           [(3.74,5.23,-13.76),(2.84,6.54,-14.21),(1.79,7.85,-14.01),(.32,8.3,-14.14)],
           [(3.91,6.83,-13.85),(3.37,7.81,-13.42),(2.55,8.84,-12.8),(1.12,9.82,-12.45)],
           [(3.74,5.17,-13.77),(4.72,6.18,-13.2),(5.65,6.79,-12.66),(7.45,7.08,-12.65)],
           [(3.92,4.44,-13.7),(4.11,5.54,-14.69),(3.72,6.25,-15.76),(2.57,7.1,-16.31)],
           [(4.04,6.91,-13.86),(4.32,7.96,-14.64),(5.61,8.63,-15.43),(6.81,9.93,-15.37)],
           [(3.85,6.88,-13.84),(3.68,7.35,-12.87),(4.59,8.62,-12.27),(4.93,10.31,-12.51)],
           [(4.54,8.24,-14.04),(4.19,9.47,-14.62),(3.83,10.25,-14.02),(3.17,11.06,-14.81)]]
    for j,path in enumerate(forks):
        trunk.append(tube(path,np.linspace(.223,.047,len(path)),bark,8))
        for k in range(6):
            u=1+(len(path)-2)*(k+.3)/6
            p=V(path[int(u)]).lerp(V(path[int(u)+1]),u%1)
            d=V((rng.uniform(-1.24,1.19),rng.uniform(.24,1.42),rng.uniform(-1.16,1.23)))
            if j==0:
                d.x=max(-.66,d.x)
                d.y+=.16
            elif j<3: d.x-=.31
            q=p+d
            q.z=min(q.z,-12.17)
            mid=p.lerp(q,.46)-V((0,.165,0))
            tips.append(tube([p,mid,q],[.079,.047,.027],bark,6))
            for l in range(5):
                a=l*2.4+k*1.43
                end=q+V((math.sin(a)*.61,rng.uniform(-.23,.75),math.cos(a)*.6))
                end.z=min(end.z,-11.95)
                tips.append(tube([q,end],[.035,.016],bark,4))
                # A spreading rosette with one plane of mature leaves and a
                # shorter pair growing toward the light from the same bud.
                axis=(end-q).normalized().lerp(V((0,1,0)),.56).normalized()
                u=axis.orthogonal().normalized()
                v=axis.cross(u)
                tilt=rng.uniform(-.24,.08)
                count=rng.choice([6,7,7,8])
                for i in range(count+2):
                    t=math.tau*i/count+a+rng.uniform(-.12,.12)
                    if i>=count: t+=1.85*(i-count)+.63
                    radial=u*math.cos(t)+v*math.sin(t)
                    ang=tilt+rng.uniform(-.14,.31) if i<count else rng.uniform(.62,1.14)
                    vec=radial*math.cos(ang)+axis*math.sin(ang)
                    side=axis.cross(radial)
                    side=(side+axis*rng.uniform(-.26,.26)).normalized()
                    normal=vec.cross(side).normalized()
                    length=rng.uniform(.49,.73) if i<count else rng.uniform(.38,.56)
                    value=.21+.48*max(0,normal.dot(SUN))+.25*max(0,vec.dot(SUN))
                    value*=rng.uniform(.64,1.15)
                    cell=rng.choice([0,0,1,1,2]) if i<count else 2
                    if normal.y<.36 and rng.random()<.08: cell=3
                    blade(cards,end,vec*length,side*length*rng.uniform(.44,.575),
                          cell,np.array([.98,.96,.93])*value)
    for x,y,z,s in [(1.71,8.53,-11.68,1.04),(2.53,6.79,-12.2,.89),
                     (4.87,8.36,-11.65,1.1),(6.56,7.78,-12.16,1.03),(3.06,9.81,-11.9,.98)]:
        end=V((x,y,z))
        base=min([V(path[-1]) for path in forks],key=lambda p:(end-p).length)
        tips.append(tube([base,end-V((0,.19,.13)),end],[.044,.027,.02],bark,5))
        petals.extend(bloom(end,V((rng.uniform(-.72,.28),.93,.67)).normalized(),s))
    group(hard,trunk,'magnolia',1.14,weather('ridged bark',(7,1,6),.385,'#796250'))
    group(soft,tips,'twigs')
    group(soft,petals,'blossoms')
