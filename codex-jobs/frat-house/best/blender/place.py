# Where things are: the sun, the yard edges and the worn dirt
import math
from mathutils import Vector as V, noise
SUN = V((-7.8, 13.4, 8.2)).normalized()                # toward the sun: late morning, from front left
X0, X1, Z0, Z1, FH = -17, 17, -17, 23, 5.7
def dirt(x, z):
    n = noise.noise(V((x*.42, z*.42, 2)))*.9+noise.noise(V((x*1.3, z*1.3, 7)))*.35
    e = lambda cx, cz, a, b: 1-math.hypot((x-cx)/a, (z-cz)/b)
    d = max(e(.1, 5.4, 3.06, 2.51), e(-.15, -5.25, 3.9, 2.6), e(-3.3, 0, .98, 5.6)*.64, e(3.3, 0, .97, 5.6)*.64, e(-9.9, -11, 2.42, 1.77), e(4.65, -13.6, 2.2, 2.3), e(-1.55, -9.4, 2.7, 2.7)*.84, e(.2, -16.6, 16, .92)*.94)
    n += noise.noise(V((x*4.7,z*4.7,12)))*.34+noise.noise(V((x*12,z*12,1)))*.24
    # Foot traffic connects both ends of the table with the walk.
    d=max(d,e(-3.52,-8.1,3.4,1.81)*.55,e(2.74,-6.38,1.53,3.1)*.52,
          e(-6.55,-3.2,3.1,1.36)*.44,e(4.3,4.5,2.5,1.44)*.48)
    t = (d*1.47+n*.9+.139)/.77; t = min(1, max(0, t)); return t*t*(3-2*t)
