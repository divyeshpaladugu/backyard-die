"""Feet, y up. The in-game lawn ends at the original four edges."""
import math
from mathutils import Vector as V, noise

SUN = V((-9.1, 7, 5.9)).normalized()
X0, X1, Z0, Z1 = -17, 17, -17, 23

def dirt(x, z):
    n = noise.noise(V((x*.42, z*.42, 2)))*.9+noise.noise(V((x*1.3, z*1.3, 7)))*.35
    e = lambda cx, cz, a, b: 1-math.hypot((x-cx)/a, (z-cz)/b)
    d = max(e(.1, 5.4, 3.06, 2.51), e(-.15, -5.25, 3.9, 2.6),
            e(-3.3, 0, .98, 5.6)*.64, e(3.3, 0, .97, 5.6)*.64,
            e(-3.52,-8.1,3.4,1.81)*.48,e(2.74,-6.38,1.53,3.1)*.46,
            e(-6.55,-3.2,3.1,1.36)*.40,e(4.3,4.5,2.5,1.44)*.43)
    # The pair bends together into the left-hand parking space.
    centre = -10.1+.042*(z+12)**2 if z < -5 else -8.042+.588*(z+5)
    ruts = abs(abs(x-centre)-2.12)
    d = max(d, (.49-ruts*.83)*min(1,max(0,(-z-1)/5)))
    n += noise.noise(V((x*4.7,z*4.7,12)))*.34+noise.noise(V((x*12,z*12,1)))*.24
    t = min(1,max(0,(d*1.41+n*.77+.108)/.79))
    return t*t*(3-2*t)
