"""Build the table, cup and pots as plain arrays: position, normal, uv, triangles. Feet, y up. python models.py writes props.bin-style files through pack()"""
import json, numpy as np
R = json.load(open('regions.json')); N = 2048
class Mesh:
    def __init__(s): s.p, s.n, s.t, s.i = [], [], [], []
    def grid(s, P, NR, UV, flip=False):                        # a (rows, columns) sheet of points
        h, w = P.shape[:2]; b = len(s.p); s.p += [*P.reshape(-1, 3)]; s.n += [*NR.reshape(-1, 3)]; s.t += [*UV.reshape(-1, 2)]
        for r in range(h-1):
            for k in range(w-1):
                q = [b+r*w+k, b+r*w+k+1, b+(r+1)*w+k+1, b+(r+1)*w+k]
                for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                    a, c, d = (s.p[j] for j in t); f = np.cross(c-a, d-a); L = np.dot(f, f)
                    if L < 1e-16: continue
                    s.i.append(t if np.dot(f, s.n[t[0]]+s.n[t[1]]+s.n[t[2]]) > 0 else t[::-1])
    def fan(s, center, ring, n, uvc, uvr):
        b = len(s.p); s.p += [np.array(center, float), *ring]; s.n += [np.array(n, float)]*(len(ring)+1); s.t += [np.array(uvc, float), *uvr]
        for k in range(len(ring)-1):
            t = (b, b+1+k, b+2+k); a, c, d = (s.p[j] for j in t); s.i.append(t if np.dot(np.cross(c-a, d-a), n) > 0 else t[::-1])
    def done(s):
        n = np.array(s.n, 'f'); n /= np.linalg.norm(n, axis=1, keepdims=True); return dict(p=np.array(s.p, 'f'), n=n, t=np.array(s.t, 'f'), i=np.array(s.i, 'u4'))
def uv(name, a, b):                                            # a, b from 0 to 1 across and down a painted region. Unity's v runs up
    x, y, w, h = R[name]; return np.stack([(x+.5+np.asarray(a, float)*(w-1))/N, 1-(y+.5+np.asarray(b, float)*(h-1))/N], -1)
FACES = ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1))
def board(m, c, s, faces, long=0, bevel=.014):                 # a box with worn edges. faces: region per side (+x -x +y -y +z -z), or None to leave it out
    c, h = np.array(c, float), np.array(s, float)/2
    corner = {}
    for (ax, sg), reg in zip(FACES, faces):
        if not reg: continue
        o = [a for a in range(3) if a != ax]; u, v = (long, [a for a in o if a != long][0]) if long in o else o; b = len(m.p); n = np.eye(3)[ax]*sg
        for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            q = c.copy(); q[ax] += sg*h[ax]; q[u] += su*(h[u]-bevel); q[v] += sv*(h[v]-bevel); corner[(ax, sg, *[int(np.sign(k)) for k in (q-c)])] = len(m.p); m.p.append(q); m.n.append(n); m.t.append(uv(reg, (su*.985+1)/2, (1-sv*.96)/2))
        t = [(b, b+1, b+2), (b, b+2, b+3)]; a, e, d = (m.p[j] for j in t[0]); m.i += t if np.dot(np.cross(e-a, d-a), n) > 0 else [q[::-1] for q in t]
    def tri(ids, out):
        a, e, d = (m.p[j] for j in ids); m.i.append(tuple(ids) if np.dot(np.cross(e-a, d-a), out) > 0 else tuple(ids[::-1]))
    for a in range(3):                                         # bevels between two faces, colored from the first one
        for b in range(a+1, 3):
            e = 3-a-b
            for sa in (-1, 1):
                for sb in (-1, 1):
                    S = [0, 0, 0]; S[a], S[b] = sa, sb; k = []
                    for se in (-1, 1): S[e] = se; k += [corner.get((a, sa, *S)), corner.get((b, sb, *S))]
                    if None in k: continue
                    q = [len(m.p)+j for j in range(2)]; m.p += [m.p[k[1]], m.p[k[3]]]; m.n += [m.n[k[1]], m.n[k[3]]]; m.t += [m.t[k[0]], m.t[k[2]]]
                    out = np.eye(3)[a]*sa+np.eye(3)[b]*sb; tri([k[0], k[2], q[1]], out); tri([k[0], q[1], q[0]], out)
def lathe(m, prof, reg, seg, vs=None, turns=1., bump=None):    # prof: (radius, height) from the first row down. Normals point left of travel
    prof = np.array(prof, float); th = np.linspace(0, 2*np.pi, seg+1); d = np.gradient(prof, axis=0); n = np.stack([-d[:, 1], d[:, 0]], -1); n /= np.linalg.norm(n, axis=1, keepdims=True)
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(prof, axis=0).T))]; v = L/L[-1] if vs is None else np.array(vs)
    r = prof[:, :1]*np.ones((1, seg+1)); y = prof[:, 1:]*np.ones((1, seg+1))
    if bump is not None: r = r-bump(th[None], y)
    P = np.stack([r*np.cos(th), y, r*np.sin(th)], -1); NR = np.stack([n[:, :1]*np.cos(th), n[:, 1:]*np.ones_like(th), n[:, :1]*np.sin(th)], -1)
    if bump is not None:
        du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); f = np.cross(du, dv); f *= np.sign((f*NR).sum(-1, keepdims=True)); f /= np.linalg.norm(f, axis=-1, keepdims=True)+1e-9; f[:, 0] = f[:, -1] = (f[:, 1]+f[:, -2])/2; NR = f
    m.grid(P, NR, uv(reg, np.broadcast_to((th/(2*np.pi)*turns)[None], r.shape), np.broadcast_to(v[:, None], r.shape)))
def disc(m, r, y, up, reg, seg):
    th = np.linspace(0, 2*np.pi, seg+1); c = np.stack([r*np.cos(th), 0*th+y, r*np.sin(th)], -1); m.fan((0, y, 0), c, (0, up, 0), uv(reg, .5, .5), uv(reg, .5+.47*np.cos(th), .5+.47*np.sin(th)))

T, HX, HZ = 2.5, 2., 4.
def table():
    m = Mesh(); D, t, P = .42, .13, .36; e = 'ply'
    for s, z in enumerate((-1, 1)):                            # two sheets with a thin gap. The top face carries the grain along the table
        c = np.array([0, T-.05, z*(HZ/2+.003)]); board(m, c, (2*HX, .1, HZ-.006), (None, None, None, 'dark', None, None), long=2, bevel=.001)
        b = .012; x = HX-b; z0, z1 = c[2]-HZ/2+.003+(b if z < 0 else .004), c[2]+HZ/2-.003-(b if z > 0 else .004)
        P4 = np.array([[[-x, T, z0], [x, T, z0]], [[-x, T, z1], [x, T, z1]]]); m.grid(P4, np.zeros((2, 2, 3))+(0, 1, 0), uv(f'top{s}', [[0, 1], [0, 1]], [[0, 0], [1, 1]]))
        for sx in (-1, 1):                                     # rounded long edges
            Q = np.array([[[sx*x, T, z0], [sx*x, T, z1]], [[sx*HX, T-b, z0], [sx*HX, T-b, z1]]]); n = np.array([[[0, 1., 0]]*2, [[sx, 0, 0]]*2]); m.grid(Q, n, uv(f'top{s}', [[(sx+1)/2]*2]*2, [[0, 1]]*2))
            z2, z3 = (-HZ, -.006) if z < 0 else (.006, HZ); Q = np.array([[[sx*HX, T-b, z2], [sx*HX, T-b, z3]], [[sx*HX, T-.1, z2], [sx*HX, T-.1, z3]]]); m.grid(Q, np.zeros((2, 2, 3))+(sx, 0, 0), uv(e, [[0, 1]]*2, [[0, 0], [1, 1]]))
        for sx in (-1, 1):                                     # the four rounded corners
            j = len(m.p); q = np.array([[sx*x, T, z*(HZ-b)], [sx*HX, T-b, z*(HZ-b)], [sx*x, T-b, z*HZ], [sx*HX, T-b, z*HZ]]); m.p += [*q]; m.n += [np.array(v, float) for v in ((0, 1, 0), (sx, 0, 0), (0, 0, z), (sx, 0, z))]; m.t += [uv(f'top{s}', (sx+1)/2, (z+1)/2)]*4
            for a3 in ((0, 1, 2), (1, 2, 3)): f = np.cross(q[a3[1]]-q[a3[0]], q[a3[2]]-q[a3[0]]); m.i.append(tuple(j+d for d in (a3 if np.dot(f, (sx, 1, z)) > 0 else a3[::-1])))
        zz = z*HZ; Q = np.array([[[-x, T, zz-z*b], [x, T, zz-z*b]], [[-x, T-b, zz], [x, T-b, zz]]]); n = np.array([[[0, 1., 0]]*2, [[0, 0, z]]*2]); m.grid(Q, n, uv(f'top{s}', [[0, 1]]*2, [[(z+1)/2]*2]*2))
        Q = np.array([[[-HX, T-b, zz], [HX, T-b, zz]], [[-HX, T-.1, zz], [HX, T-.1, zz]]]); m.grid(Q, np.zeros((2, 2, 3))+(0, 0, z), uv(e, [[0, 1]]*2, [[0, 0], [1, 1]]))
    Q = np.array([[[-HX, T+.002, -.017], [HX, T+.002, -.017]], [[-HX, T+.002, .017], [HX, T+.002, .017]]]); m.grid(Q, np.zeros((2, 2, 3))+(0, 1, 0), uv('dark', [[0, 1]]*2, [[0, 0], [1, 1]]))
    k = .025; y = T-.1-D/2                                     # boards stand in a little, so the top has a lip
    for i, z in enumerate((-1, 1)): r = f'end{i}'; board(m, (0, y, z*(HZ-k-t/2)), (2*HX-2*k, D, t), (r, r, None, 'dark', r, r))
    for i, x in enumerate((-1, 1)): r = f'side{i}'; board(m, (x*(HX-k-t/2), y, 0), (t, D, 2*HZ-2*k-2*t+.05), (r, r, None, 'dark', None, None), long=2)
    lh = T-.1-D; q = P/2+k+.012; n = 0
    def post(X, Z, a):                                         # leg faces are painted lying down, ground end on the left
        b = .016; h = P/2
        for f, (nx, nz) in enumerate(((1, 0), (0, 1), (-1, 0), (0, -1))):
            tx, tz = -nz, nx; o = h-b; A = [np.array([X+nx*h+tx*s, y_, Z+nz*h+tz*s]) for y_ in (0, lh) for s in (-o, o)]; nn = np.zeros((2, 2, 3))+(nx, 0, nz)
            m.grid(np.array(A).reshape(2, 2, 3), nn, uv(f'leg{(a+f) % 8}', [[0, 0], [1, 1]], [[.03, .97]]*2))
            mx, mz = -nz, nx; B = [np.array(v) for y_ in (0, lh) for v in ((X+nx*h+tx*o, y_, Z+nz*h+tz*o), (X+nx*o+tx*h, y_, Z+nz*o+tz*h))]
            m.grid(np.array(B).reshape(2, 2, 3), np.array([[[nx, 0, nz], [mx, 0, mz]]]*2, float), uv(f'leg{(a+f) % 8}', [[0, 0], [1, 1]], [[.97, 1.]]*2))
    for x in (-1, 1):
        for z in (-1, 1):
            post(x*(HX-q), z*(HZ-q), n*3); n += 1
            for dy in (.13, .3):
                for o in (-.07, .09):
                    for ax in (0, 2):
                        c = np.array([x*(HX-q)+o, T-.1-dy, z*(HZ-k)]) if ax == 2 else np.array([x*(HX-k), T-.1-dy, z*(HZ-q)+o]); s = (z if ax == 2 else x); th = np.linspace(0, 2*np.pi, 9); a = .026; u, w = np.cos(th)*a, np.sin(th)*a
                        ring = lambda r, d: np.array([[c[0]+uu*r, c[1]+ww*r, c[2]+s*d] if ax == 2 else [c[0]+s*d, c[1]+ww*r, c[2]+uu*r] for uu, ww in zip(u, w)]); nr = np.eye(3)[ax]*s
                        m.fan(c+nr*.012, ring(.85, .012), nr, uv('screw', .5, .5), uv('screw', .5+.42*np.cos(th), .5+.42*np.sin(th)))
                        side = np.stack([ring(.85, .012), ring(1.1, 0)]); m.grid(side, np.stack([side[0]-c]*2)+nr*.004, uv('screwside', np.zeros((2, 9))+.5, np.zeros((2, 9))+.5))
    for i, z in enumerate((-1, 1)): r = f'brace{i}'; board(m, (0, .72, z*(HZ-q)), (2*(HX-q)-P+.02, .3, .14), (None, None, r, r, r, r))
    for i, x in enumerate((-1, 1)): r = f'brace{i+2}'; board(m, (x*(HX-q), 1.12, 0), (.14, .3, 2*(HZ-q)-P+.02), (r, r, r, r, None, None), long=2)
    return m.done()

CR, CH = .27, .62
def cup(seg=36):                                               # body and rim. Water is its own disc so it can drop
    m = Mesh(); o = lambda y: CR*.74+(CR*.26-.006)*y/CH; st = .0055
    prof = [(o(.592), .592)]
    for y, d in ((.53, 0), (.36, 1), (.16, 2), (.045, 3)): prof += [(o(y+.012)-st*d*.8, y+.012), (o(y)-st*(d+1)*.8-.002, y)]
    prof += [(o(.012)-.02, .012), (o(0)-.03, 0)]; prof = np.array(prof); lathe(m, prof, 'cup', seg, vs=1-prof[:, 1]/.592)
    a = np.linspace(-2.2, 2.6, 9); lathe(m, [(CR-.002+.028*np.cos(t), CH-.004+.024*np.sin(t)) for t in a][::-1], 'white', seg)
    inn = [(o(.60)-.012, .605), (o(.5)-.016, .5), (o(.488)-.024, .488), (o(.3)-.022, .3), (o(.02)-.02, .02)]; lathe(m, inn[::-1], 'cupin', seg, vs=[1, .52, .2, .18, 0]); disc(m, o(.02)-.018, .02, 1, 'cupin', 20); return m.done()
def cupwater(seg=28): m = Mesh(); disc(m, CR*.93, 0, 1, 'water', seg); return m.done()

PH = CH*1.25
def pot(width, hole, seg=48):                                  # width and hole across, in feet. Same points in the same order at every size
    m = Mesh(); r, h = width/2, hole/2; mid, hw = (r+h)/2, (r-h)/2; H = PH; hh = min(.046, .034+hw*.12); w = r-.014
    dent = lambda th, y: sum(d*np.exp(-((((th-a+np.pi) % (2*np.pi))-np.pi)/s)**2-((y-b)/.10)**2) for a, b, d, s in ((1.25, .27, .020, .26), (3.7, .42, .015, .22), (5.3, .22, .017, .24)))
    y = [H-.05, H-.09, .60, .52, .44, .36, .28, .20, .12, .075]; prof = [(w, a) for a in y]+[(w-.008, .045), (w-.026, .018), (w-.055, .003), (w-.09, 0)]; lathe(m, prof, 'pot', seg, vs=[1-a[1]/(H-.05) for a in prof], bump=dent)
    a = np.linspace(-1.75, 4.6, 13)[::-1]; lathe(m, [(mid+hw*np.cos(t), H-hh+hh*np.sin(t)) for t in a], 'rim', seg)
    lathe(m, [(h+.012, .03), (h+.012, .3), (h+.012, H-.06)], 'potin', seg, vs=[1, .6, 0]); disc(m, h+.014, .03, 1, 'potbase', 24)
    for s in (-1, 1):                                          # handles are for looks only: a bent rod, two plates, rivets
        y0 = H-.17; W, D = .135, .155; k = np.array([(0, -1), (.45, -1), (.80, -.93), (.95, -.72), (1, -.42), (1, 0), (1, .42), (.95, .72), (.80, .93), (.45, 1), (0, 1)]); C = np.array([[w-.004+a*D, y0+a*.035, b*W] for a, b in k]); T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); up = np.array([-.2, 1., 0]); q = np.linspace(0, 2*np.pi, 9); A, B = [], []
        for c, t in zip(C, T_):
            n1 = np.cross(up, t); n1 /= np.linalg.norm(n1); n2 = np.cross(t, n1); o = np.array([n1*np.cos(v)+n2*np.sin(v) for v in q]); A.append(c+o*.0235); B.append(o)
        A, B = np.array(A), np.array(B); A[..., 0] *= s; B[..., 0] *= s; m.grid(A, B, uv('handle', np.linspace(0, 1, 11)[:, None]*np.ones((1, 9)), np.ones((11, 1))*(.5-.5*np.sin(q))[None]))
        for z in (-W, W):
            an = np.array([z-.05, z, z+.05])/w; yy = np.array([y0+.06, y0-.075]); P = np.array([[[s*(w+.007)*np.cos(a), y_, (w+.007)*np.sin(a)] for a in an] for y_ in yy]); m.grid(P, P*(1, 0, 1), uv('plate', [[0, .5, 1]]*2, [[0]*3, [1]*3]))
            for dy in (.035, -.05):
                a = z/w; nr = np.array([s*np.cos(a), 0, np.sin(a)]); tg = np.array([-nr[2], 0, nr[0]]); c = nr*(w+.007)+(0, y0+dy, 0); th = np.linspace(0, 2*np.pi, 9); ring = np.array([c+tg*np.cos(v)*.016+np.array([0, 1, 0])*np.sin(v)*.016 for v in th]); b = len(m.p); m.fan(c+nr*.011, ring, nr, uv('rivet', .4, .35), uv('rivet', .5+.45*np.cos(th), .5-.45*np.sin(th)))
    return m.done()
def potwater(hole, seg=36): m = Mesh(); disc(m, hole/2+.012, 0, 1, 'potwater', seg); return m.done()
def everything(): return dict(table=table(), cup=cup(), cupwater=cupwater(), pot1=pot(1.08, .86), pot8=pot(1.242, .88), potwater1=potwater(.86), potwater8=potwater(.88))
def pack(path='props.bytes'):                                   # the layout in arenas-job/props/unity-notes.md, as Booms/meshes.bytes
    import struct
    M = everything(); water = Mesh(); disc(water, .243, 0, 1, 'water', 32); pw = Mesh(); disc(pw, .243, 0, 1, 'potwater', 32); out = dict(table=M['table'], cup=M['cup'], water=water.done(), potwater=pw.done())
    for name, k, s in (('pot', 'pot1', 2.), ('pot8', 'pot8', 2.3)):  # saved at a cup's width: the game stretches pots by 2 to 2.3
        m = dict(M[k]); m['p'] = m['p']/(s, 1, s); n = m['n']*(s, 1, s); m['n'] = n/np.linalg.norm(n, axis=1, keepdims=True); out[name] = m
    out['pot8']['t'] = out['pot']['t']; assert np.array_equal(np.sort(out['pot']['i'], 1), np.sort(out['pot8']['i'], 1)); out['pot8']['i'] = out['pot']['i']  # so any level is a blend of the two
    b = struct.pack('<i', len(out))
    for k, m in out.items(): n = len(m['p']); b += bytes([len(k)])+k.encode()+struct.pack('<iBB', n, 1, 0)+m['p'].astype('<f4').tobytes()+m['n'].astype('<f4').tobytes()+m['t'].astype('<f4').tobytes()+struct.pack('<i', m['i'].size)+m['i'].astype('<u2').tobytes()
    open(path, 'wb').write(b); return out
if __name__ == '__main__':
    for k, m in pack().items():
        a, b, c = (m['p'][m['i'][:, j]] for j in range(3)); f = np.cross(b-a, c-a); bad = ((f*m['n'][m['i']].sum(1)).sum(1) < 0).sum(); print(k, len(m['p']), 'points', len(m['i']), 'triangles', m['p'].min(0).round(3), m['p'].max(0).round(3), 'flipped', bad, 'finite', all(np.isfinite(m[q]).all() for q in 'pnt'))
