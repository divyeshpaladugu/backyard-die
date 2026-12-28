"""Dry pasture past the edge of the lawn, and groups of deciduous trees."""
import math, random
import numpy as np
import bmesh
from kit import obj, join, tube, V, lin, noise
from foliage import sprays,distant_material
from place import SUN

def outskirts(hard,soft):
    import turf
    field=turf.shader(outer=True)
    # The extra strips share the same game-space samples as the lawn. Vary
    # baked texel density by distance and keep the original lawn untouched.
    def strip(x0,x1,z0,z1,density):
        bm=bmesh.new()
        bm.faces.new([bm.verts.new((x,0,z)) for x,z in
                      ((x0,z0),(x0,z1),(x1,z1),(x1,z0))])
        o=obj('pasture',bm)
        o.data.materials.append(field)
        o['dens']=density
        hard.append(o)
    for a,b,scale in ((17.5,24,.40),(24,39,.202),(39,64,.089)):
        strip(-b,b,-b,-a,scale)
        strip(-b,b,a+6,b+6,scale*.67)
        for sign in (-1,1):
            strip(*sorted((sign*a,sign*b)),-a,a+6,scale*.80)
    # Continue the same turf under the tree line, even through narrow gaps.
    strip(-126,126,-126,-64,.022)
    strip(-126,126,70,126,.022)
    strip(-126,-64,-64,70,.022)
    strip(64,126,-64,70,.022)

def autumn(soft,far):
    rand = random.Random(937)
    bark=[]
    amber=('#763918','#ffad39')
    ochre=('#874d18','#ffdb56')
    russet=('#692419','#fe6928')
    olive=('#48351e','#d6aa41')
    trees=[
        (-19.4,-33,12.6,amber), (4.8,-35,10.8,ochre),(-3.6,-50,7.6,russet),
        (-18,-48,7.4,ochre),(-22,-54,9.3,russet),(-33,-56,9.6,olive),(-40,-49,8.6,amber),
        (-51,-31,10.6,ochre),(15,-49,9.3,olive),(24,-32,12,amber),(35,-35,10,russet),
        (-35,-20,14,russet),(29,-6,16,ochre),(-34,7,14,ochre),(23,18,15,amber),
        (-23,41,15,amber),(15,45,16,russet)]
    for index,(x,z,h,palette) in enumerate(trees):
        main = index<2
        r=rand.uniform
        low,high=map(lin,palette)
        haze = min(.41,max(.018,(math.hypot(x,z)-32)*.010))
        if index in (3,4,5,6):
            low,high=map(lin,('#979446','#e8ce72') if index%2 else ('#c7a54a','#ffdd93'))
            haze+=.16
        fog = lin('#ede2cf')
        def light(f):
            return (low+(high-low)*max(0,min(1,f)))*(1-haze)+fog*haze
        base=V((x,0,z))
        def trunk(u,y,v):
            return base+V((u,y,v))*h
        spine=[base,trunk(.01,.054,0),trunk(-.01,.31,.01),trunk(.034,.49,-.01),
               trunk(.04,.71,.013),trunk(0,.86,0)]
        bark.append(tube(spine,[h*i for i in (.036,.025,.019,.014,.011,.005)],'#826044',8))
        count=12 if index==0 else 9 if main else 7
        for j in range(count):
            a=j*2.4+index+.26
            axis=V((math.cos(a),0,math.sin(a)))
            tangent=V((-axis.z,0,axis.x))
            t=j/(count-1)
            c=trunk(0,.553+.372*t,0)+axis*h*r(.163,.268)*(1-t**4)
            y=h*(.31+.36*t)
            d=next(p.lerp(q,(y-p.y)/(q.y-p.y)) for p,q in zip(spine,spine[1:]) if p.y<=y<=q.y)
            bend=d.lerp(c,.59)+tangent*r(-.025,.025)*h
            bend.y-=h*r(.001,.044)
            elbow=d.lerp(bend,.48)+V((r(-.09,.09),h*.027,r(-.09,.09)))
            bark.append(tube([d,elbow,bend,c],[h*.011,h*.008,h*.006,h*.0025],'#745033',6 if main else 4))
            # Several airy clusters per fork. Only cut-out leaves stand
            # between the viewer and the sky, including deep in the crown.
            radius=h*r(.131,.159)
            clusters=[c,c+tangent*radius*.54+axis*radius*.22,
                      c-tangent*radius*.68+V((0,radius*.21,0)),
                      c-axis*.58*radius+V((0,radius*.47,0))]
            if main:
                for tip in clusters[1:3]:
                    bark.append(tube([bend,bend.lerp(tip,.63)+V((0,.13,0)),tip],
                                     [h*.005,h*.003,h*.001],'#764f35',4))
            for k in range(196 if index==0 else 115 if main else 47):
                n=V((rand.gauss(0,1),rand.gauss(0,1),rand.gauss(0,1))).normalized()
                offset=n*radius*r(.22,.715)
                offset.y*=.8
                q=clusters[k%4]+offset
                sunward=(q-base).normalized().dot(SUN)
                interior=min(1,(q-c).length/radius)
                intensity=.028+.18*t+.13*sunward+.163*n.dot(SUN)+.106*n.y+.18*interior+noise.noise(q*1.36)*.33+r(-.135,.14)
                span=radius*(r(.231,.427) if main else r(.535,.932))
                sprays.add(q,n,span,light(intensity)*1.38,not main or k%5!=0)
    soft.append(join(bark,'trunks'))
