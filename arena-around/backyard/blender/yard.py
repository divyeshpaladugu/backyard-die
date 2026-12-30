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
from cedar import cedar, board
cedar_mat = cedar()
FENCE = ['#d7c8ac', '#d2c5af', '#cdbfa9', '#ddceb6', '#d1c1a7']
def fence(ax, at, a, b, face, name, dens=1.):
    """A run of dog-ear boards. ax 0 runs along x, 2 along z. face is the side you see: rails and posts sit there."""
    out = []; W = 1.02; n = int(round((b-a)/W)); W = (b-a)/n
    def place(u, y, d): return (u, y, at+d*face) if ax == 0 else (at+d*face, y, u)
    dim = lambda w, h, t: (w, h, t) if ax == 0 else (t, h, w)
    # Recessed continuous backing catches the narrow seams between beveled edges.
    out.append(box(place((a+b)/2,2.64,-.098),dim(b-a,5.34,.032),'#907e69',0))
    for i in range(n):
        u = a+(i+.5)*W; h = FH+R.uniform(-.1, .1); t = R.uniform(-.001, .001); col = R.choice(FENCE)
        w = W-.021; bm = bmesh.new(); e = .19; rows = [(-.086,w/2),(h-e,w/2),(h,w/2-e)]
        F = []; th = .15
        for y, x in rows: F.append([bm.verts.new((s*x, y, q*th/2)) for s, q in ((-1, 1), (1, 1), (1, -1), (-1, -1))])
        for p, q in zip(F, F[1:]):
            for k in range(4): bm.faces.new((p[k], p[(k+1)%4], q[(k+1)%4], q[k]))
        bm.faces.new(F[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.bevel(bm, geom=[x for x in bm.edges if x.calc_face_angle(0) > .6], offset=.028, segments=1, affect='EDGES')
        M = Matrix.Translation(place(u, .045, R.uniform(-.015, .015))) @ (Matrix() if ax == 0 else Matrix.Rotation(math.pi/2, 4, 'Y')) @ Matrix.Rotation(t, 4, 'Z')
        bmesh.ops.transform(bm, matrix=M, verts=bm.verts); out.append(board(obj('picket', bm, wood(col, i*3.7+at)),cedar_mat,ax,u-W/2,W,i))
        if at != Z1:
            for y in (1.05,4.55):
                # Small dull steel nail heads just above the face of the rails.
                out.append(tube([place(u,y,.279),place(u,y,.294)],[.037,.032],'#81725e',6,smooth=False))
    for i,y in enumerate((1.05,4.55)):
        rail = box(place((a+b)/2,y,.2),dim(b-a,.34,.17),wood(FENCE[1],y,ax),.03,cuts=int((b-a)/1.5))
        out.append(board(rail,cedar_mat,ax,y,.34,i+4,rail=True))
    m = max(1, round((b-a)/8.2))
    for i in range(m+1):
        u = a+(b-a)*i/m
        post = box(place(u,2.95,.27),dim(.42,5.9,.34),wood(FENCE[1],i*9.1),.05,cuts=6)
        out.append(board(post,cedar_mat,ax,u-.5,1.,i+3))
    o = join(out, name); bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal[2 if ax == 0 else 0]*face < -.9], context='FACES'); bm.to_mesh(o.data); bm.free(); o['dens'] = dens; HARD.append(o)
fence(0, Z0, X0, X1, 1, 'fence_back', 1.23)
fence(2, X0, Z0, Z1, 1, 'fence_left', .65)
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
def webchair(x, z, turn, c1, c2, dens=1.3, scale=1):
    P = []; M = Matrix.Translation((x, 0, z)) @ Matrix.Rotation(turn, 4, 'Y') @ Matrix.Diagonal((scale,scale*.80,scale,1)); al = '#a59d91'
    bez = lambda *q: [V(p) for p in q]
    def bar(pts, r=.042): P.append(tube(pts, r, al, 7))
    for s in (-1, 1):
        X = s*.98
        bar(bez((X, .06, 1.0), (X, .1, 1.05), (X, 2.15, .68), (X, 2.22, .62), (X, 2.22, -.75)))      # front leg and arm
        bar(bez((X*.94, .06, -1.15), (X*.94, 1.35, .75)))
        bar(bez((X*.9, 1.38, .95), (X*.9, 1.3, -.55), (X*.9, 1.5, -.72), (X*.9, 3.5, -1.42), (X*.8, 3.66, -1.47)))
        P.append(box((X, 2.27, .08), (.2, .09, 1.35), '#bb926a', .035))
    bar([(-.8, 3.66, -1.47), (.8, 3.66, -1.47)]); bar([(-.9, 1.38, .95), (.9, 1.38, .95)]); bar([(-.98, .07, 1.02), (.98, .07, 1.02)]); bar([(-.92, .07, -1.14), (.92, .07, -1.14)])
    seat = lambda t: V((0, 1.40-.08*t, .93-1.42*t)); back = lambda t: V((0, 1.52+2.05*t, -.73-.715*t))
    canvas = material().copy()
    canvas.name = 'webbing'
    bsdf = canvas.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Emission Color'].default_value = (.85,.78,.69,1)
    bsdf.inputs['Emission Strength'].default_value = .103
    def weave(mid,rows):
        # Transverse bands dip under alternate warp straps.
        normal = V((1,0,0)).cross(mid(1)-mid(0)).normalized()
        for warp in (True,False):
            n,k = (5,rows) if warp else (rows,5)
            for i in range(n):
                bm = bmesh.new()
                pairs = []
                for j in range(k):
                    for side in (-1,1):
                        offset = (.028 if warp else -.028)*(-1)**(i+j)
                        t = (j+.5+side*(.5 if (j==0 and side==-1) or (j==k-1 and side==1) else .32))/k
                        pair = []
                        for w in (-.376,.376):
                            s = (i+.5+w)/n
                            u,v = (s,t) if warp else (t,s)
                            pair.append(bm.verts.new(mid(v)+V(((u-.5)*1.76,0,0))+normal*(.038+offset)))
                        pairs.append(pair)
                for a,b in zip(pairs,pairs[1:]):
                    bm.faces.new((a[0],a[1],b[1],b[0]))
                bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.016)
                bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
                P.append(obj('strap',bm,(c1,c2)[(i+int(warp))%2]))
                P[-1].data.materials[0] = canvas
    weave(seat,4)
    weave(back,6)
    o = join(P, 'chair'); o.data.transform(M); o['dens'] = dens; HARD.append(o)
webchair(-2.51, -14.45, .67, '#fff6da', '#eee1be', 1.4, .9)
webchair(-12.6, -7.6, .95, '#bfbbaa', '#efe6d2', .8)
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
# --- branches and leaf cards
from foliage import crown, sprays
from oak import oak, overhang
oak(HARD, SOFT)
FAR = []
def back(x, z, r, h, seed):
    q = random.Random(seed)
    for i in range(6):
        a = i*1.257+q.random()
        rr = r*q.uniform(.46,.66) if i else r
        center = (x+math.cos(a)*r*.77,h-r*q.uniform(.20,.62),z+math.sin(a)*r*.67) if i else (x,h,z)
        SOFT.append(crown(center,(rr*1.06,rr*.79,rr),seed*31+i,True))
    FAR.append(tube([(x, 0, z), (x+.1,h*.5,z), (x,h,z)], [r*.13,r*.1,r*.07], '#73604a', 7, 'fartrunk'))
for i,tree_spec in enumerate(((15.8,-30,5.7,10.4),(19.5,-24,4.2,8.5),(-17,-30,3.98,7.14),
        (-6.2,-38,3.18,6.78),(3.9,-40,4.1,6.4),(-11.1,-34,3.09,5.99),
        (24,-36,7,12),(-32,-17,6,10),(-36,1,5.4,8),(-35,18,6,9),
        (-8,42,6,9),(6,44,6.6,9),(17,40,5,8),(-2.1,-47,4.1,7.93))):
    if i not in (8, 12): back(*tree_spec,i+1); continue
    # The neighbors' houses stand here now. Grow the tree and cut it, so the trees after it keep their shape.
    sprays.bm.verts.ensure_lookup_table(); mark = len(sprays.bm.verts); keep = len(SOFT), len(FAR)
    back(*tree_spec,i+1)
    sprays.bm.verts.ensure_lookup_table(); bmesh.ops.delete(sprays.bm, geom=list(sprays.bm.verts)[mark:], context='VERTS')
    for o in SOFT[keep[0]:]+FAR[keep[1]:]: bpy.data.objects.remove(o)
    del SOFT[keep[0]:]; del FAR[keep[1]:]
from neighbor import cottage
cottage(HARD)
def bush(x, z, r, seed):
    SOFT.append(crown((x,r*.57,z),(r,r*.74,r*.75),seed,bush=True))
for a in ((-14.2, -14.2, 1.7, 1), (14.8, -15, 1.5, 4), (-15.2, -3, 1.3, 5), (-15.2, 6.5, 1.6, 6), (15.6, -5.6, 1, 7), (-15, 17, 1.7, 8), (15.4, 19.5, 1.3, 9)): bush(*a)
overhang(SOFT)
LEAF = [sprays.finish()]
# The left side and behind you, on leaf cards of their own so that nothing above changes shape
import foliage
foliage.sprays = foliage.Sprays()
from extras import beyond, inside
beyond(HARD, SOFT, FAR, back)
from extras import unshadowed
over = foliage.sprays.finish(); over.data.materials[0] = unshadowed(over.data.materials[0]); LEAF.append(over)
foliage.sprays = foliage.Sprays()
inside(HARD, SOFT)
LEAF.append(foliage.sprays.finish())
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
from grass import blades
TUFT = [blades()]
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=.5)
for v in bm.verts: v.co = V(((v.co.x)*(X1-X0+1)+(X0+X1)/2, 0, -v.co.y*(Z1-Z0+1)+(Z0+Z1)/2))
GROUND = obj('ground', bm, '#7b8a4a')
