# Where things are: the sun, the yard edges and the worn dirt
import math
from mathutils import Vector as V, noise
SUN = V((-11.5, 9.4, 7.8)).normalized()                # toward the sun: low, from the left and a little behind you
X0, X1, Z0, Z1, FH = -17, 17, -17, 23, 5.7
def dirt(x, z):
    n = noise.noise(V((x*.42, z*.42, 2)))*.9+noise.noise(V((x*1.3, z*1.3, 7)))*.35
    e = lambda cx, cz, a, b: 1-math.hypot((x-cx)/a, (z-cz)/b)
    d = max(e(.1, 5.3, 3.2, 2.68), e(-.15, -5.25, 3.9, 2.6), e(-3.3, 0, .98, 5.6)*.64, e(3.3, 0, .97, 5.6)*.64, e(-10.9, -12.1, 3, 2.4), e(12.8, 4.4, 2.8, 4.4), e(3.8, -13.4, 1.5, 1.2)*.7, e(0, -16.6, 16, .9)*.9)
    n += noise.noise(V((x*4.7,z*4.7,12)))*.34+noise.noise(V((x*12,z*12,1)))*.24
    t = (d*1.55+n*.78+.075)/.73; t = min(1, max(0, t)); return t*t*(3-2*t)
