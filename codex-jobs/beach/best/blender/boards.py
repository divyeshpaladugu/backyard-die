"""Hand-striped boards sunk tail first and a rumpled woven towel."""
import math,random
import bmesh
from kit import lin,obj,join,box,V,material

def board(right):
    bm=bmesh.new()
    color=bm.loops.layers.float_color.new('alb')
    if right:
        x,z,h,slant,yaw=3.465,-16.85,3.29,.006,-.123
    else:
        x,z,h,slant,yaw=-10.54,-21.87,3.37,-.16,.118
    def point(s,t,d):
        waist=.132 if right else .282
        width=(.406 if right else .626)*max(.001,1-((t-waist)/(1.003-waist))**2)**.75
        lift=((.084*(1-s*s)+.031) if right else (.112*(1-s*s)+.036))*(1-.62*t)
        rocker=(.12 if right else .225)*max(0,(t-.64)/.36)**2
        l=s*width
        v=lift*d+rocker
        return (x+math.cos(yaw)*l+math.sin(yaw)*v+slant*h*t,h*t,
                z-math.sin(yaw)*l+math.cos(yaw)*v)
    # Separate face colours keep the fine cedar stringer sharp.
    cuts=[-1,-.96,-.77,-.344,-.024,.024,.344,.77,.96,1]
    rows=[-.091,.04,.18,.33,.48,.57,.609,.704,.794,.867,.93,.974,.995,1.]
    def make(s,t,face):
        if right:t-=abs(s)*.168*math.sin(max(0,(t-.3)/.7)*math.pi)**2
        return bm.verts.new(point(s,t,face))
    surfaces=[]
    for face in [1,-1]:
        mesh=[[make(s,t,face) for s in cuts] for t in rows]
        surfaces.append(mesh)
        for j,(a,b) in enumerate(zip(mesh,mesh[1:])):
            for i in range(len(cuts)-1):
                if right:
                    tint=('#87c7d2' if j<5 else '#f1d895' if j<6 else '#fff2c5' if j<7 else '#ecabad')
                    if i in (0,8):tint='#e79c84'
                else:
                    tint=['#d59686','#f7af96','#f7ccaa','#f9eacb','#97634d',
                          '#f9eacb','#f7ccaa','#f7af96','#d59686'][i]
                if i==4:tint='#d4af84'
                verts=[a[i],a[i+1],b[i+1],b[i]]
                f=bm.faces.new(verts if face==1 else verts[::-1])
                for loop in f.loops:loop[color]=(*lin(tint),0)
    a,b=surfaces
    for j in range(len(rows)-1):
        bm.faces.new([a[j][0],a[j+1][0],b[j+1][0],b[j][0]])
        bm.faces.new([b[j][-1],b[j+1][-1],a[j+1][-1],a[j][-1]])
    for i in range(len(cuts)-1):
        bm.faces.new([a[-1][i],a[-1][i+1],b[-1][i+1],b[-1][i]])
        bm.faces.new([b[0][i],b[0][i+1],a[0][i+1],a[0][i]])
    for f in bm.faces:
        if not any(f.loops[0][color][:3]):
            for loop in f.loops:loop[color]=(*lin('#d38a72'),0)
    o=obj('longboard',bm,smooth=True)
    o.data.materials.append(material())
    o['dens']=1.75
    return o

def towel(hard,soft):
    rng=random.Random(213)
    bm=bmesh.new()
    attr=bm.loops.layers.float_color.new('alb')
    def surface(u,v):
        x=2.04*u; z=.966*v
        q=.009*math.sin(18*u+8*v)+.012*math.cos(8*v+2*u)
        return (-.47+.788*x+.616*z+q,.016+.006*math.sin(16*u+7*v)+.005*math.cos(12*v-9*u),
                -20.32-.616*x+.788*z+q)
    stripes=['#e59374','#ffe6b6','#f7f0e5','#75b7c2','#f7f0e5','#eeba59','#ffeedc','#e8876e','#ffefdc']
    points=[[bm.verts.new(surface(i/10-1,j/9-1)) for i in range(21)] for j in range(19)]
    for j,(a,b) in enumerate(zip(points,points[1:])):
        for i in range(20):
            f=bm.faces.new([a[i],b[i],b[i+1],a[i+1]])
            for l in f.loops:l[attr]=(*lin(stripes[j%len(stripes)]),0)
    o=obj('beach towel',bm,smooth=True)
    o.data.materials.append(material())
    o['dens']=1.34
    hard.append(o)
    threads=[]
    for end in (-1,1):
        for i in range(24):
            p=V(surface(end,(i+.3)/12-1))
            threads.append(box((p.x+.037*end,.012,p.z-.027*end),(.107,.011,.028),'#fff2db',0,(0,.665+rng.uniform(-.23,.23),0)))
    soft.append(join(threads,'fringe'))
