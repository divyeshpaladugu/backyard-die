# Where things are: the sun, the yard edges and the worn dirt
import math
from mathutils import Vector as V, noise
SUN = V((-11.5, 9.4, 7.8)).normalized()                # toward the sun: low, from the left and a little behind you
X0, X1, Z0, Z1, FH = -17, 17, -17, 23, 5.7
def dirt(x, z):
    n = noise.noise(V((x*.42, z*.42, 2)))*.9+noise.noise(V((x*1.3, z*1.3, 7)))*.35
    e = lambda cx, cz, a, b: 1-math.hypot((x-cx)/a, (z-cz)/b)
    d = max(e(0, 6.7, 4.6, 3.1), e(0, -6.7, 4.4, 2.9), e(-3.3, 0, 1.0, 6)*.8, e(3.3, 0, 1.0, 6)*.8, e(-7.6, -12.6, 3, 2.4), e(12.8, 4.4, 2.8, 4.4), e(3.8, -13.4, 1.5, 1.2)*.7, e(0, -16.6, 16, .9)*.9)
    t = (d*1.5+n*.75-.05)/.42; t = min(1, max(0, t)); return t*t*(3-2*t)
