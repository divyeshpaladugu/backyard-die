# Frat House front lawn
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector as V, Matrix, Euler, noise
from kit import *
from place import *
R = random.Random(11)
HARD, SOFT, TUFT = [], [], []                        # textured pieces, clay pieces, grass
def wood(base, seed, along=1):
    b = lin(base)
    def f(p, n):
        q = V(p); q[along] *= .12; g = noise.noise(q*7+V((seed, 0, 0)))*.5+noise.noise(q*19+V((0, seed, 0)))*.3
        low = max(0, 1-p[1]/1.3)*.25
        return np.append(b*(1+g*.2)*(1-low), 1. if along == 1 else 0.)
    return f
# posts and cord for the 10 foot lights. The cord's low point is the height a toss has to clear, so it stays at 10.
P = [tube([(x, 0, 0), (x, 5, 0), (x, 10.45, 0)], [.125, .115, .105], wood('#7a6048', x), 9) for x in (-5, 5)]
P += [tube([(x, .0, 0), (x, .16, 0), (x, .3, 0)], [.42, .36, .2], '#8d7a63', 10) for x in (-5, 5)]
o = join(P, 'posts'); o['dens'] = .7; HARD.append(o)
cord = lambda x: 10+.35*(x/5)**2
P = [tube([(x, cord(x), 0) for x in np.linspace(-5, 5, 25)], .028, '#2f2620', 5)]
BULBS = [(-5+i*.5, cord(-5+i*.5)-.3, 0) for i in range(1, 20, 2)]
P += [tube([(x, y+.31, 0), (x, y+.12, 0)], [.05, .075], '#2f2620', 7) for x, y, _ in BULBS]
SOFT.append(join(P, 'cord'))

from house import house
from street import street
from foliage import sprays
FAR = []
house(HARD, SOFT)
street(HARD, SOFT, FAR)
from magnolia import magnolia
from porch_props import couch,bike
magnolia(HARD, SOFT, sprays)
couch(HARD, SOFT)
bike(SOFT,-9.93,-17.98,.014,'#34445a')
bike(SOFT,-12.98,-17.45,-.16,'#cab390')
from row import row
row(HARD, SOFT, FAR)
LEAF = [sprays.finish()]

# --- ground: worn dirt where people stand and run
from grass import blades
TUFT = [blades()]
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=.5)
for v in bm.verts: v.co = V(((v.co.x)*(X1-X0+1)+(X0+X1)/2, 0, -v.co.y*(Z1-Z0+1)+(Z0+Z1)/2))
GROUND = obj('ground', bm, '#7b8a4a')

# Brighten only authored diffuse colors. Emissive canopy cards carry their
# own daylight, and live props, players and the table use unmodified albedos.
def daylight_pigments():
    for o in HARD+SOFT+FAR+TUFT:
        if any(m.name=='hazy crown' for m in o.data.materials): continue
        a=o.data.color_attributes.get('alb')
        if a is None: continue
        colors=np.empty((len(a.data),4),'f')
        a.data.foreach_get('color',colors.ravel())
        gain=1.25
        if o.name=='siding0': gain=1.095
        elif o.name in ('columns','capitals','apron','entablature','balusters','handrails','tufts'): gain=1.14
        colors[:,:3]=np.minimum(1.,colors[:,:3]*gain)
        a.data.foreach_set('color',colors.ravel())
daylight_pigments()
