# The backyard, everything except the table, cups and players.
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
FENCE = ['#8d745c', '#977d64', '#866e57', '#9c8368', '#907860']
def fence(ax, at, a, b, face, name, dens=1., pale=None, crook=None, detail=True):
    """A run of dog-ear boards. ax 0 runs along x, 2 along z. face is the side you see: rails and posts sit there."""
    out = []; W = 1.02; n = int(round((b-a)/W)); W = (b-a)/n
    def place(u, y, d): return (u, y, at+d*face) if ax == 0 else (at+d*face, y, u)
    dim = lambda w, h, t: (w, h, t) if ax == 0 else (t, h, w)
    for i in range(n):
        u = a+(i+.5)*W; h = FH+R.uniform(-.1, .1); t = R.uniform(-.004, .004); col = R.choice(FENCE)
        if i == pale: col = '#c0a882'
        if i == crook: t = .05; h -= .14
        w = W-.022; bm = bmesh.new(); e = .2; rows = [(0, w/2)]+[(h*k/6, w/2) for k in range(1, 6)]+[(h-e, w/2), (h, w/2-e)]
        F = []; th = .15
        for y, x in rows: F.append([bm.verts.new((s*x, y, q*th/2)) for s, q in ((-1, 1), (1, 1), (1, -1), (-1, -1))])
        for p, q in zip(F, F[1:]):
            for k in range(4): bm.faces.new((p[k], p[(k+1)%4], q[(k+1)%4], q[k]))
        bm.faces.new(F[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.bevel(bm, geom=[x for x in bm.edges if x.calc_face_angle(0) > .6], offset=.028, segments=1, affect='EDGES')
        M = Matrix.Translation(place(u, .06, R.uniform(-.015, .015))) @ (Matrix() if ax == 0 else Matrix.Rotation(math.pi/2, 4, 'Y')) @ Matrix.Rotation(t, 4, 'Z')
        bmesh.ops.transform(bm, matrix=M, verts=bm.verts); out.append(obj('picket', bm, wood(col, i*3.7+at)))
    for y in (1.05, 4.55): out.append(box(place((a+b)/2, y, .2), dim(b-a, .34, .17), wood('#836b54', y, ax), .03, cuts=int((b-a)/1.5)))
    m = max(1, round((b-a)/8.2))
    for i in range(m+1): out.append(box(place(a+(b-a)*i/m, 2.95, .27), dim(.42, 5.9, .34), wood('#7c654f', i*9.1), .05, cuts=6))
    o = join(out, name); bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal[2 if ax == 0 else 0]*face < -.9], context='FACES'); bm.to_mesh(o.data); bm.free(); o['dens'] = dens; HARD.append(o)
fence(0, Z0, X0, X1, 1, 'fence_back', 1., pale=21, crook=24)
fence(2, X0, Z0, Z1, 1, 'fence_left', .55, crook=9)
fence(2, X1, Z0, -7, -1, 'fence_right', .55)
fence(0, Z1, X0, X1, -1, 'fence_front', .3)
# --- the house, on the right
def house():
    P = []; x = X1; a, b, H = -7, Z1, 10.4; lap = .62; n = int(H/lap); col = '#e3d3b2'
    door, win, win2 = (1.2, 7.6, .75, 7.7), (12, 17, 3.9, 7.9), (-4.9, -1.2, 4, 7.6)
    holes = (door, win, win2)
    zs = sorted({a, b, *[q for h in holes for q in h[:2]], *[a+i*2.5 for i in range(int((b-a)/2.5)+1)]})
    bm = bmesh.new()
    for i in range(n):
        y0, y1 = i*lap+.7, (i+1)*lap+.7
        for z0, z1 in zip(zs, zs[1:]):
            m = (z0+z1)/2
            if any(h[0] < m < h[1] and y1 > h[2]+.2 and y0 < h[3]-.2 for h in holes): continue
            v = [bm.verts.new(p) for p in ((x-.1, y0, z0), (x-.1, y0, z1), (x, y1, z1), (x, y1, z0), (x, y0, z0), (x, y0, z1))]
            bm.faces.new(v[:4]); bm.faces.new((v[0], v[4], v[5], v[1]))
    for f in bm.faces:
        f.normal_update()
        if f.normal.x > 0 or (abs(f.normal.x) < .01 and f.normal.y > 0): f.normal_flip()
    P.append(obj('siding', bm, lambda p, n: lin(col)*(1+noise.noise(V((p.y*3, p.z*.4, 1)))*.06)))
    P.append(box((x+.02, .35, (a+b)/2), (.3, .8, b-a), '#9b8f80', .04, cuts=8))                     # footing
    P.append(box((x-.12, 5.6, a+.15), (.3, 10.2, .5), '#f0e8d8', .04, cuts=5))
    trim = '#f2eadb'
    for z0, z1, y0, y1 in holes:
        P.append(box((x+.12, (y0+y1)/2, (z0+z1)/2), (.1, y1-y0, z1-z0), '#4d5a63', 0))
        for z in (z0, z1): P.append(box((x-.1, (y0+y1)/2, z), (.3, y1-y0+.4, .38), trim, .04, cuts=3))
        for y in (y0, y1): P.append(box((x-.12, y, (z0+z1)/2), (.36, .36, z1-z0+.5), trim, .04, cuts=3))
        P.append(box((x-.02, (y0+y1)/2, (z0+z1)/2), (.2, y1-y0, .22), trim, .03))
    for z0, z1, y0, y1 in holes: P.append(box((x+.04, y1-(y1-y0)*.3, (z0+z1)/2), (.06, (y1-y0)*.6, (z1-z0)*.94), '#d9cdb4', .01))  # blinds
    for i, d in enumerate((2.6, 1.3)): P.append(box((x-d/2, .19+.36*i, 4.4), (d, .38, 7.6-i*.8), wood('#8a7156', i, 2), .05, cuts=5))
    P.append(box((x-.7, 10.75, (a+b)/2), (2.2, .32, b-a+1.4), trim, .05, cuts=8))                    # eave, gutter, roof
    bm = bmesh.new(); k = 7
    for i in range(k):
        y0, x0 = 10.95+i*.62, x-1.95+i*1.15; v = [bm.verts.new(p) for p in ((x0, y0, a-.8), (x0, y0, b+.8), (x0+1.25, y0+.6, b+.8), (x0+1.25, y0+.6, a-.8), (x0, y0-.14, a-.8), (x0, y0-.14, b+.8))]
        for f in ((v[0], v[1], v[2], v[3]), (v[4], v[5], v[1], v[0])): bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        if f.normal.y < -.01 or f.normal.x > .5: f.normal_flip()
    P.append(obj('roof', bm, lambda p, n: lin('#7b6a5e')*(1+noise.noise(V((p.y*4, p.z*1.4, 3)))*.16)))
    bm = bmesh.new(); v = [bm.verts.new(p) for p in ((x-.05, 10.6, a), (x+7, 10.6, a), (x+7, 15, a))]; bm.faces.new(v); w = [bm.verts.new(p) for p in ((x, 0, a), (x+7, 0, a), (x+7, 10.7, a), (x, 10.7, a))]; bm.faces.new(w)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        if f.normal.z > 0: f.normal_flip()
    P.append(obj('gable', bm, col)); o = join(P, 'house'); o['dens'] = .5; HARD.append(o)
house()
# --- things people left out
def webchair(x, z, turn, towel, c1, c2, dens=1.3):
    P = []; M = Matrix.Translation((x, 0, z)) @ Matrix.Rotation(turn, 4, 'Y'); al = '#c9c4b8'
    bez = lambda *q: [V(p) for p in q]
    def bar(pts, r=.055): P.append(tube(pts, r, al, 7))
    for s in (-1, 1):
        X = s*.98
        bar(bez((X, .06, 1.0), (X, .1, 1.05), (X, 2.15, .95), (X, 2.22, .85), (X, 2.22, -.75)))      # front leg and arm
        bar(bez((X*.94, .06, -1.15), (X*.94, 1.35, .75)))
        bar(bez((X*.9, 1.38, .95), (X*.9, 1.3, -.55), (X*.9, 1.5, -.72), (X*.9, 3.5, -1.42), (X*.8, 3.66, -1.47)))
        P.append(box((X, 2.27, .08), (.2, .09, 1.35), '#e8dfcc', .035))
    bar([(-.8, 3.66, -1.47), (.8, 3.66, -1.47)]); bar([(-.9, 1.38, .95), (.9, 1.38, .95)]); bar([(-.98, .07, 1.02), (.98, .07, 1.02)]); bar([(-.92, .07, -1.14), (.92, .07, -1.14)])
    seat = lambda t: V((0, 1.40-.08*t, .93-1.42*t)); back = lambda t: V((0, 1.52+2.05*t, -.73-.715*t))
    def strap(a, b, w, col, lift):
        a, b = V(a), V(b); d = b-a; L = d.length; mid = (a+b)/2; e1 = d.normalized(); nn = lift.normalized(); e2 = nn.cross(e1)
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(L, w, .035), verts=bm.verts)
        bmesh.ops.transform(bm, matrix=Matrix.Translation(mid+nn*.03) @ Matrix((e1, e2, nn)).transposed().to_4x4(), verts=bm.verts); P.append(obj('strap', bm, col))
    up, bk = V((0, 1, .05)), V((0, .33, 1))
    for i in range(5):
        u = -.68+i*.34; c = (c1, c2)[i % 2]
        strap(seat(0)+V((u, 0, 0)), seat(1)+V((u, 0, 0)), .25, c, up); strap(back(0)+V((u, 0, 0)), back(1)+V((u, 0, 0)), .25, c, bk)
    for i in range(4): strap(seat(.12+i*.25)+V((-.9, .02, 0)), seat(.12+i*.25)+V((.9, .02, 0)), .24, (c2, c1)[i % 2], up)
    for i in range(5): strap(back(.1+i*.2)+V((-.88, 0, .02)), back(.1+i*.2)+V((.88, 0, .02)), .25, (c2, c1)[i % 2], bk)
    if towel:
        for k, c in enumerate(('#efe4cf', '#c98f5a', '#efe4cf', '#8798a8', '#efe4cf')):
            u = -.1+k*.17; pts = [back(q)+V((u, .02, .1+.03*math.sin(q*7+k))) for q in (.25, .5, .75, .95)]+[V((u, 3.76, -1.45)), V((u, 3.6, -1.62)), V((u, 2.7, -1.5))]
            bm = bmesh.new(); L = [[bm.verts.new(p+V((s*.086, 0, 0))) for s in (-1, 1)] for p in pts]
            for p, q in zip(L, L[1:]): bm.faces.new((p[0], p[1], q[1], q[0]))
            bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.05); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); P.append(obj('towel', bm, c))
    o = join(P, 'chair'); o.data.transform(M); o['dens'] = dens; HARD.append(o)
webchair(8.6, -13.2, -.55, True, '#e2b75c', '#efe6d2')
webchair(-12.6, -7.6, .95, False, '#8798a8', '#efe6d2', .9)
def cooler(x, z, turn):
    P = [box((0, .62, 0), (2, 1.15, 1.2), '#dba545', .1, seg=3), box((0, 1.31, 0), (2.1, .3, 1.3), '#f3ead8', .1, seg=3), box((0, .11, 0), (2.04, .16, 1.24), '#f3ead8', .05)]
    for s in (-1, 1): P.append(box((s*1.05, .86, 0), (.12, .16, .6), '#f3ead8', .04))
    P.append(box((0, 1.17, .64), (.34, .26, .08), '#f3ead8', .03)); o = join(P, 'cooler'); o.data.transform(Matrix.Translation((x, 0, z)) @ Matrix.Rotation(turn, 4, 'Y')); o['dens'] = 1.3; HARD.append(o)
cooler(11.6, -13.6, -.25)
def grill(x, z):
    P = [ball((0, 2.75, 0), (1.02, .72, 1.02), lambda p, n: lin('#3d3a3a'), 3), ball((0, 2.95, 0), (1.06, .8, 1.06), '#474343', 3), tube([(0, 3.72, 0), (0, 3.9, 0)], .1, '#3a3636'), box((0, 3.93, 0), (.5, .13, .14), wood('#8a6a48', 1, 0), .04)]
    for k in range(3): a = k*2.094+.4; P.append(tube([(math.cos(a)*.6, 2.3, math.sin(a)*.6), (math.cos(a)*1.0, .05, math.sin(a)*1.0)], .06, '#b9b3a6'))
    P.append(tube([(math.cos(a)*1.07, 2.86, math.sin(a)*1.07) for a in np.linspace(0, 6.283, 25)], .05, '#5a5553', 6))
    o = join(P, 'grill'); o.data.transform(Matrix.Translation((x, 0, z))); o['dens'] = .9; HARD.append(o)
grill(13.6, -10)
def hose(x, z):
    pts = [(x+math.cos(a)*(.85+.05*math.sin(a*.37)), .12+.055*a/2.2, z+math.sin(a)*(.85+.05*math.cos(a*.51))) for a in np.linspace(0, 6.283*4, 90)]
    pts += [(x+1.2, .1, z+.9), (x+1.7, .1, z+.2), (x+2.3, .4, z-.1), (x+2.6, 1.5, z)]
    o = tube(pts, .085, '#7c8a54', 6, 'hose'); o['dens'] = .5; HARD.append(o)
hose(14.2, 10.3)
# posts and cord for the 10 foot lights. The cord's low point is the height a toss has to clear, so it stays at 10.
P = [tube([(x, 0, 0), (x, 5, 0), (x, 10.45, 0)], [.125, .115, .105], wood('#7a6048', x), 9) for x in (-5, 5)]
P += [tube([(x, .0, 0), (x, .16, 0), (x, .3, 0)], [.42, .36, .2], '#8d7a63', 10) for x in (-5, 5)]
o = join(P, 'posts'); o['dens'] = .7; HARD.append(o)
cord = lambda x: 10+.35*(x/5)**2
P = [tube([(x, cord(x), 0) for x in np.linspace(-5, 5, 25)], .028, '#2f2620', 5)]
BULBS = [(-5+i*.5, cord(-5+i*.5)-.3, 0) for i in range(1, 20, 2)]
P += [tube([(x, y+.31, 0), (x, y+.12, 0)], [.05, .075], '#2f2620', 7) for x, y, _ in BULBS]
SOFT.append(join(P, 'cord'))
# --- clay plants
GREEN = '#5c7a49'
def leaf(base, hi, y0, y1):
    a, b = lin(base), lin(hi); return lambda p, n: (lambda t: a*(1-t)+b*t)(min(1, max(0, (p.y-y0)/(y1-y0)*.6+n.y*.25+.1+noise.noise(p*.25)*.35)))
def clump(c, r, k, seed, sq=.78):
    q = random.Random(seed); c = V(c); out = [ball(c, (r*.8, r*.8*sq, r*.8), None, 2)]
    for i in range(k):
        a = i*2.4+q.uniform(-.4, .4); y = 1-2*(i+.5)/k; h = math.sqrt(1-y*y); rr = r*q.uniform(.42, .6)
        out.append(ball(c+V((math.cos(a)*h*r*.72, y*r*.55*sq, math.sin(a)*h*r*.72)), (rr, rr*.92, rr), None, 2))
    return out
def tree(x, z, spots, trunk, col, seed, tris, tr=.75, base=GREEN):
    q = random.Random(seed); top = V((x+trunk[0], trunk[1], z+trunk[2])); foot = V((x, -.2, z)); B = []
    mid = foot.lerp(top, .5)+V((.18, 0, .1))
    B.append(tube([foot, foot+V((0, .45, 0)), foot+V((.03, 1.3, 0)), mid, top], [tr*1.9, tr*1.3, tr, tr*.86, tr*.74], None, 12))
    for k in range(5): a = k*1.257+.3; B.append(tube([foot+V((math.cos(a)*tr*2.3, .02, math.sin(a)*tr*2.3)), foot+V((math.cos(a)*tr*.9, .75, math.sin(a)*tr*.9)), foot+V((0, 1.8, 0))], [tr*.2, tr*.42, tr*.4], None, 7))
    for c, r in spots:
        c = V(c)+V((x, 0, z)); d = c-top; f = top-V((0, q.uniform(0, 1.6), 0)); w = tr*.4 if d.length < 7 else tr*.34
        B.append(tube([f, f.lerp(c, .35)+V((0, -.35, 0)), f.lerp(c, .7)+V((0, -.1, 0)), c], [w, w*.72, w*.5, w*.3], None, 7))
    bark = lin('#8a6e54'); dark = lin('#6d553f')
    t = clay(B, .12, 2600, lambda p, n: bark*(1-.5*(g := max(0, noise.noise(V((p.x*2.2, p.y*.45, p.z*2.2)))*1.3)))+dark*.5*g, .05, .5, 3, 'trunk'); SOFT.append(t)
    lo = min(c[1]-r for c, r in spots); hi = max(c[1]+r for c, r in spots)
    for i, (c, r) in enumerate(spots):
        SOFT.append(clay(clump(V(c)+V((x, 0, z)), r, 9, seed*31+i), r*.085, tris, leaf(base, col, lo, hi), r*.05, r*.42, 2, 'leaves'))
HERO = [((-4.6, 9.4, 1.6), 1.9), ((-2.4, 11.6, 3.0), 2.1), ((.9, 10.6, 3.1), 1.75), ((3.6, 9.6, 1.2), 1.7), ((4.6, 11.9, -.6), 1.9), ((-5.6, 12.4, -.8), 2.2), ((-2.6, 14.8, .4), 2.5), ((1.7, 14.2, 1.4), 2.3), ((3.2, 15.8, -1.8), 2.2), ((-.6, 17.6, -.6), 2.6), ((-3.6, 17, -2.4), 2.2), ((.6, 12.4, -3.4), 2.3), ((-3.2, 10.6, -3.0), 1.9)]
tree(-7.6, -12.6, HERO, (.4, 6.2, .3), '#86a05c', 5, 620)
FAR = []
def back(x, z, r, h, seed, tris=1500, base='#64804f', hi='#93a966'):
    q = random.Random(seed); S = [((q.uniform(-.2, .2)*r, h, 0), r)]
    for i in range(5): a = i*1.257+q.random(); S.append(((math.cos(a)*r*.8, h-r*.35+q.uniform(-.2, .35)*r, math.sin(a)*r*.6), r*q.uniform(.55, .72)))
    P = []; 
    for i, (c, rr) in enumerate(S): P += clump(V(c)+V((x, 0, z)), rr, 7, seed*7+i, .85)
    o = clay(P, r*.075, tris, leaf(base, hi, h-r, h+r), r*.03, r*.3, 2, 'far'); FAR.append(o)
    t = tube([(x, 0, z), (x+.1, h*.5, z), (x, h, z)], [r*.13, r*.1, r*.07], '#5f4b3a', 8, 'fartrunk'); FAR.append(t)
back(13.5, -27, 5.2, 11, 1, 2200); back(19.5, -24, 4.2, 8.5, 2); back(-16, -26, 5.5, 11, 3); back(-3.5, -36, 4.6, 6.6, 4); back(4.5, -40, 4.4, 6.2, 5); back(-10.5, -33, 4.8, 7.6, 6)
back(24, -36, 7, 12, 7); back(-32, -17, 6, 10, 8); back(-36, 1, 5.4, 8, 9); back(-35, 18, 6, 9, 10); back(-8, 42, 6, 9, 11, 900); back(6, 44, 6.6, 9, 12, 900); back(17, 40, 5, 8, 13, 900); back(.8, -48, 6, 6.5, 14)
P = [box((-1.5+7.4, 5.2, -33), (9, 4.4, 6), '#d8c6a5', 0)]                                             # a neighbor's roof over the fence
bm = bmesh.new(); v = [bm.verts.new(p) for p in ((.8, 7.2, -29.4), (11, 7.2, -29.4), (11, 10, -33), (.8, 10, -33), (.8, 7.2, -36.6), (11, 7.2, -36.6))]
for f in ((0, 1, 2, 3), (3, 2, 5, 4), (0, 3, 4), (1, 5, 2)): bm.faces.new([v[i] for i in f])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); P.append(obj('nroof', bm, '#8d7465')); P.append(box((8.6, 9.9, -31.6), (.9, 2.2, .9), '#a5836a', .05)); FAR.append(join(P, 'neighbor'))
def bush(x, z, r, seed, tris=620, hi='#8fa663'):
    P = clump((x, r*.62, z), r, 8, seed, .85)+clump((x+r*.9, r*.42, z+.15), r*.62, 6, seed+1, .85)
    SOFT.append(clay(P, r*.085, tris, leaf('#54703f', hi, 0, r*1.6), r*.06, r*.35, 2, 'bush'))
for a in ((-14.2, -14.2, 1.7, 1), (-2.3, -15.6, 1.05, 2), (3.1, -15.7, .8, 3), (14.8, -15, 1.5, 4), (-15.2, -3, 1.3, 5), (-15.2, 6.5, 1.6, 6), (15.6, -5.6, 1, 7), (-15, 17, 1.7, 8), (15.4, 19.5, 1.3, 9)): bush(*a)
# flowers in the bed: chunky, cream and mustard, never the team colors
def flowers(x, z, n, seed):
    q = random.Random(seed); P = []
    for i in range(n):
        a, b = x+q.uniform(-1, 1), z+q.uniform(-.3, .4); h = q.uniform(.7, 1.25); P.append(tube([(a, 0, b), (a+.05, h, b+.06)], .035, '#5d7a45', 5))
        P.append(ball((a+.05, h+.05, b+.08), (.19, .13, .19), q.choice(('#f2e6c4', '#e6b84f', '#e6b84f')), 1)); P.append(ball((a+.05, h+.13, b+.12), .08, '#9a6a3a', 1))
    SOFT.append(join(P, 'flowers'))
flowers(.6, -15.9, 7, 1); flowers(5, -15.9, 6, 2); flowers(-14.9, 1.6, 6, 3)
# --- the dog: a scruffy clay mutt, sitting, watching the die go up
def dog(x, z, turn):
    TAN, CRM, BRN = '#c39a64', '#e8d6b0', '#6d4d33'
    S = [((0, .72, -.5), (.62, .68, .66), TAN), ((0, 1.22, -.16), (.5, .66, .5), TAN), ((0, 1.72, .12), (.44, .52, .42), TAN), ((0, 1.5, .34), (.33, .52, .24), CRM), ((0, 2.18, .2), (.34, .42, .34), TAN),
         ((0, 2.72, .3), (.47, .43, .46), TAN), ((0, 2.75, .74), (.25, .22, .36), CRM), ((0, 2.6, .66), (.2, .13, .32), CRM), ((0, 2.98, .5), (.27, .16, .2), CRM)]
    for s in (-1, 1): S += [((s*.27, .9, .4), (.17, .62, .17), TAN), ((s*.27, .4, .44), (.15, .42, .15), TAN), ((s*.27, .13, .54), (.18, .13, .27), CRM), ((s*.5, .5, -.22), (.27, .46, .5), TAN), ((s*.56, .14, .16), (.18, .14, .34), CRM),
                            ((s*.26, 2.62, .62), (.14, .17, .22), CRM), ((s*.4, 3.0, .12), (.15, .2, .12), BRN)]
    near = lambda p, n: lin(min(S, key=lambda q: sum(((p[i]-q[0][i])/q[1][i])**2 for i in range(3)))[2])
    body = clay([ball(c, r, None, 3) for c, r, _ in S], .05, 3600, near, .035, .28, 3, 'dog'); P = [body]
    for s in (-1, 1):
        P.append(clay([ball((s*.47, 3.02, .14), (.17, .14, .15), None, 2), ball((s*.6, 2.82, .2), (.11, .24, .16), None, 2)], .035, 220, lambda p, n: lin(BRN), .01, .2, 2))
        P.append(ball((s*.215, 2.9, .73), .052, '#241914', 2))
    P.append(ball((0, 2.84, 1.1), (.105, .085, .08), '#241914', 2)); P.append(ball((0, 2.46, .84), (.1, .035, .2), '#d08c80', 2, (.25, 0, 0)))
    P.append(tube([(math.cos(a)*.37, 2.1+math.sin(a)*.07, .2+math.sin(a)*.37) for a in np.linspace(0, 6.283, 17)], .06, '#d9a441', 6))
    P.append(clay([ball((.1*i, .26+.035*i*i*.5, -1.05-.17*i+.02*i*i), .19-.022*i, None, 2) for i in range(5)], .04, 260, lambda p, n: lin(TAN), .02, .2, 2))
    o = join(P, 'dog'); C = V((0, 2.2, .15)); up = Matrix.Rotation(-.26, 3, 'X')
    for v in o.data.vertices:                         # tip the head back
        k = min(1, max(0, (v.co.y-2.0)/.4))
        if k: v.co = v.co.lerp(C+up @ (v.co-C), k)
    o.data.transform(Matrix.Translation((x, 0, z)) @ Matrix.Rotation(turn, 4, 'Y')); SOFT.append(o)
dog(3.8, -13.5, -.3)
# --- ground: worn dirt where people stand and run
gr = random.Random(4)
def tuft(x, z, s):
    n = gr.randint(4, 7); bm = bmesh.new(); a0 = gr.random()*6
    for i in range(n):
        a = a0+i*6.283/n+gr.uniform(-.3, .3); h = s*gr.uniform(.6, 1.1); l = h*gr.uniform(.35, .75); w = s*.16; d = V((math.cos(a), 0, math.sin(a))); q = V((-d.z, 0, d.x)); c = V((x, 0, z))+d*s*.08
        v = [bm.verts.new(p) for p in (c-q*w, c+q*w, c+d*w*1.1, c+d*l*.5+V((0, h*.62, 0))-q*w*.72, c+d*l*.5+V((0, h*.62, 0))+q*w*.72, c+d*(l*.5+w*.7)+V((0, h*.56, 0)), c+d*l+V((0, h, 0)))]
        for f in ((0, 3, 5, 2), (2, 5, 4, 1), (3, 6, 5), (5, 6, 4), (1, 4, 3, 0), (4, 6, 3)): bm.faces.new([v[k] for k in f])
    a, b = lin('#6f8c46'), lin('#a9bd68'); TUFT.append(obj('tuft', bm, lambda p, n: a+(b-a)*min(1, max(0, p.y/s))))
c = 0
while c < 330:
    x, z = gr.uniform(X0+.6, X1-.6), gr.uniform(Z0+.8, Z1-.6); d = dirt(x, z)
    if abs(x) < 2.3 and abs(z) < 4.4 or d > .8 and gr.random() < .75 or x > 13.8 and 0 < z < 9: continue
    edge = .15 < d < .85
    if not edge and gr.random() < .45: continue
    tuft(x, z, gr.uniform(.24, .46)*(1 if z > -9 else 1.25)); c += 1
join(TUFT, 'tufts'); TUFT = [bpy.data.objects['tufts']]
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=.5)
for v in bm.verts: v.co = V(((v.co.x)*(X1-X0+1)+(X0+X1)/2, 0, -v.co.y*(Z1-Z0+1)+(Z0+Z1)/2))
GROUND = obj('ground', bm, '#7b8a4a')
