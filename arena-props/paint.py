"""Paint props.png (2048) for the table, cups and pots. Regions are in pixels from the top left: python paint.py"""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, zoom, map_coordinates
R = np.random.default_rng(7); N = 2048
img = np.zeros((N, N, 3), 'f') + (.62, .47, .30)
REG = {}                                                       # name -> x, y, w, h
c = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], 'f')/255
mix = lambda a, b, t: a+(b-a)*np.clip(t, 0, 1)[..., None]
def noise(h, w, ch, cw):                                       # smooth noise, about -1 to 1, with cells of ch x cw pixels
    g = R.normal(size=(int(h/ch)+5, int(w/cw)+5)); y = np.arange(h)/ch+1.5+R.random()*.5; x = np.arange(w)/cw+1.5+R.random()*.5
    return map_coordinates(g, np.meshgrid(y, x, indexing='ij'), order=3).astype('f')*.8
def put(name, x, y, a, pad=4):                                 # the edge is repeated around each region so mipmaps don't bleed
    h, w = a.shape[:2]; REG[name] = (x, y, w, h)
    b = np.pad(np.clip(a, 0, 1), ((pad, pad), (pad, pad), (0, 0)), 'edge'); y0, x0 = max(0, y-pad), max(0, x-pad); y1, x1 = min(N, y+h+pad), min(N, x+w+pad)
    img[y0:y1, x0:x1] = b[y0-y+pad:y1-y+pad, x0-x+pad:x1-x+pad]
def rings(f, sharp=3.):                                        # growth lines: a slow rise and a quick drop, like cut wood
    s = f-np.floor(f); return s**sharp*(1-np.clip((s-.93)/.07, 0, 1))
def fibre(h, w): return noise(h, w, 46, 1.3)*.6+noise(h, w, 110, 3.2)*.4

def ply(h, w, s=256):                                          # one 4 x 4 ft sheet, grain running down
    y, x = np.mgrid[0:h, 0:w].astype('f')/s
    f = 5.5*x+1.25*noise(h, w, 900, 170)+.30*noise(h, w, 420, 60)+.05*noise(h, w, 90, 16)
    l = rings(f, 2.2)*.75+rings(f*3.3+.4, 1.6)*.3; a = mix(c('#e2bf90'), c('#bd9058'), l*(.42+.16*noise(h, w, 500, 120)))
    a = a*(1+.035*fibre(h, w)[..., None]+.05*noise(h, w, 300, 150)[..., None])
    for k in range(3):                                         # small plugs and pin knots
        X, Y = R.random()*3.4+.3, R.random()*3.4+.3; d = np.hypot((x-X)/.035, (y-Y)/.06); a = mix(a, c('#8a5a30'), np.exp(-d**2)*.6)
    p = Image.new('L', (w, h)); D = ImageDraw.Draw(p)          # pores
    for k in range(1500): X, Y, L = R.random()*w, R.random()*h, 4+R.random()*16; D.line((X, Y, X+R.normal()*.5, Y+L), fill=int(40+R.random()*70))
    a = mix(a, c('#8d6136'), np.asarray(p, 'f')/255*.8)
    p = Image.new('L', (w, h)); D = ImageDraw.Draw(p)          # dents from dice, and scuffs
    for k in range(70): X, Y, r = R.random()*w, R.random()*h, .8+R.random()*1.5; D.ellipse((X-r, Y-r, X+r, Y+r), fill=int(70+R.random()*90))
    for k in range(16): X, Y, t, L = R.random()*w, R.random()*h, R.random()*6.3, 12+R.random()*45; D.line((X, Y, X+L*np.cos(t), Y+L*np.sin(t)), fill=int(24+R.random()*40))
    a = mix(a, c('#7c5531'), np.asarray(p.resize((w, h)), 'f')/255*.7)
    for k in range(4):                                         # faint rings left by wet cups
        X, Y, q = .5+R.random()*3, .5+R.random()*3, R.random()*6.3; d = np.hypot(x-X, y-Y); arc = .55+.45*np.sin(np.arctan2(y-Y, x-X)+q)
        a = mix(a, c('#94683c'), np.exp(-((d-.205)/.011)**2)*.26*arc+np.exp(-(d/.2)**6)*.03)
    e = np.minimum(np.minimum(x, w/s-x), np.minimum(y, h/s-y)); a = mix(a, c('#9a7146'), np.exp(-e/.05)*.30); a = mix(a, c('#efd3a4'), np.exp(-e/.012)*.45)
    return a
def lumber(h, w, s, knots, tone=1.):                           # a two-by-four face, grain running across
    y, x = np.mgrid[0:h, 0:w].astype('f'); y /= 256; x /= s; H, W = h/256, w/s
    f = 13*(y+.045*noise(h, w, 70, 620)+.012*noise(h, w, 24, 200)); dark = np.zeros((h, w), 'f'); red = dark.copy()
    for k in range(knots):
        X, Y = (k+.25+.5*R.random())*W/knots, H*(.25+.5*R.random()); r = .028+R.random()*.014; dx, dy = (x-X)/(r*2.6), (y-Y)/r; d = np.hypot(dx/1.6*1.3, dy)
        f += 1.1*np.sign(dy)*np.exp(-(dx/1.3)**2-np.abs(dy)/1.5)*np.clip(np.abs(dy)*2, 0, 1); e = np.hypot((x-X)/(r*1.35), (y-Y)/r); dark = np.maximum(dark, np.clip((1.12-e)*5, 0, 1)*(.75+.25*np.cos(e*9))); red = np.maximum(red, np.exp(-(e/2.1)**2))
    a = mix(c('#d8ae79'), c('#ab7946'), rings(f, 1.6)*(.5+.15*noise(h, w, 50, 300))); a = mix(a, c('#b9803f'), red*.45); a = mix(a, c('#764522'), dark*.6)
    a = a*(1+.045*fibre(w, h).T[..., None]+.05*noise(h, w, 80, 300)[..., None])*tone
    e = np.minimum(y, H-y); return mix(a, c('#ecc994'), np.exp(-e/.010)*.35)
shade = lambda a, k: a*k[..., None]

for i in range(2): put(f'top{i}', 4, 4+i*1024, ply(1016, 1016, 254))
X = 1032; W = 1008
for i in range(2): put(f'end{i}', X, 4+i*116, lumber(108, W, 252, 3))
for i in range(2): put(f'side{i}', X, 236+i*116, lumber(108, W, 126, 5))
for i in range(2):                                             # the boards sit in the shade of the top's lip
    for n in (f'end{i}', f'side{i}'):
        x, y, w, h = REG[n]; k = 1-.34*np.exp(-np.arange(h)/9.); img[y-4:y+h+4, x-4:x+w+4] *= np.pad(k, 4, 'edge')[:, None, None]
a = np.zeros((20, W, 3), 'f')                                  # plywood layers
for i in range(20): a[i] = c(('#e2bd88', '#a9743f', '#d9af76', '#9a6838', '#dcb580')[i//4])
put('ply', X, 468, a*(1+.10*noise(20, W, 3, 9)[..., None]+.05*noise(20, W, 30, 60)[..., None]))
for i in range(8):                                             # leg faces: left end is the ground, right end meets the boards
    a = lumber(92, 500, 252, 1+i % 2); t = np.arange(500)/252; k = 1-.38*np.exp(-(500/252-t)/.10)-.16*np.exp(-t/.10)
    a = shade(a, np.broadcast_to(k, (92, 500))); a = mix(a, c('#7a6a45'), np.broadcast_to(np.exp(-t/.07)*.5, (92, 500))*(1+.5*noise(92, 500, 14, 10)))
    put(f'leg{i}', X+(i % 2)*508, 500+(i//2)*100, a)
for i in range(4):
    a = lumber(76, W, 252 if i < 2 else 134, 3); t = np.minimum(np.arange(W), W-1-np.arange(W))/252; put(f'brace{i}', X, 904+i*84, shade(a, np.broadcast_to(1-.3*np.exp(-t/.07), (76, W))))
put('dark', X, 1244, np.zeros((24, 100, 3), 'f')+c('#8a6338'))
y, x = np.mgrid[-16:16, -16:16]+.5; r = np.hypot(x, y); a = np.zeros((32, 32, 3), 'f')+c('#4b453d'); a = mix(a, c('#8d8577'), np.exp(-((r-12)/2.)**2)*.8); a = mix(a, c('#1f1b17'), (r < 5.5)*1.*.85); put('screw', X+112, 1240, a)
put('screwside', X+156, 1244, np.zeros((24, 24, 3), 'f')+c('#3b352e'))
# cup: rows run from the rim (top) down
W2 = 500; a = np.zeros((180, W2, 3), 'f')+c('#cb1c17'); v = np.linspace(0, 1, 180)[:, None]*np.ones((1, W2))
a = mix(a, c('#f0452c'), np.exp(-(v/.16)**2)*.5); a = mix(a, c('#a8130f'), np.clip((v-.55)/.45, 0, 1)*.42)
th = np.arange(W2)/W2*2*np.pi; g = np.broadcast_to(np.maximum(0, np.cos(3*th+.4))**14, a.shape[:2]); a = mix(a, c('#ff8f78'), g*.30*(1-v*.5))
for p in (.145, .43, .74, .93): a = mix(a, c('#7f0d0b'), np.exp(-((v-p-.012)/.010)**2)*.42); a = mix(a, c('#ff9a84'), np.exp(-((v-p+.010)/.008)**2)*.40)
put('cup', X, 1284, a*(1+.012*noise(180, W2, 30, 40)[..., None]))
v = np.linspace(0, 1, 120)[:, None]*np.ones((1, W2)); a = mix(np.zeros((120, W2, 3), 'f')+c('#fbf3ef'), c('#dba9a4'), v**.8*.75)
for p in (.2, .5): a = mix(a, c('#c99a97'), np.exp(-((v-p)/.014)**2)*.5)
put('cupin', X+508, 1284, a); put('white', X+508, 1420, np.zeros((40, 200, 3), 'f')+c('#fcfaf6')); put('cupbase', X+724, 1420, np.zeros((40, 100, 3), 'f')+c('#b8191a'))
# pot: brushed steel. Lambert has no reflections, so the yard and sky are painted in as soft upright bands.
def steel(h, w, lo, hi, bands=1.):
    th = np.arange(w)/w*2*np.pi; b = .46+.34*np.cos(3*th+.5)+.22*np.cos(7*th+1.9)+.12*np.cos(11*th+.3); b = .5+(b-.5)*bands
    a = mix(np.zeros((h, w, 3), 'f')+c(lo), c(hi), np.broadcast_to(b, (h, w))); n = noise(h, w, 1.2, 90)*.6+noise(h, w, 2.5, 240)*.4
    return a*(1+.035*n[..., None])
W3 = W; v = np.linspace(0, 1, 236)[:, None]*np.ones((1, W3)); th = np.broadcast_to(np.arange(W3)/W3*2*np.pi, v.shape)
a = steel(236, W3, '#6b6f71', '#dadedf'); a = mix(a, c('#cfe0ee'), np.exp(-(v/.35)**2)*.16); a = mix(a, c('#a59a78'), np.exp(-((v-.80)/.22)**2)*.20)   # sky above, ground below
a = mix(a, c('#6b635a'), np.clip((v-.80+.05*noise(236, W3, 60, 70))/.2, 0, 1)*.42)                                                                     # heat-darkened base
s = np.clip(noise(236, W3, 22, 38)-.75, 0, 1); a = mix(a, c('#77787a'), s*.35)
p = Image.new('L', (W3, 236)); D = ImageDraw.Draw(p)
for k in range(60): Xx, Y, L = R.random()*W3, R.random()*236, 8+R.random()*60; D.line((Xx, Y, Xx+L, Y+R.normal()*5), fill=int(40+R.random()*80))
a = mix(a, c('#f4f6f7'), np.asarray(p, 'f')/255*.7); a = shade(a, 1-.30*np.exp(-v/.05)-.22*np.exp(-(1-v)/.05)); put('pot', X, 1476, a)
v = np.linspace(0, 1, 100)[:, None]*np.ones((1, W3)); a = steel(100, W3, '#55585a', '#a2a6a8', .8); put('potin', X, 1722, shade(a, 1-.45*v**.7))
v = np.linspace(-1, 1, 60)[:, None]*np.ones((1, W3)); a = steel(60, W3, '#808588', '#cbd0d3', .8); a = mix(a, c('#ffffff'), np.exp(-((v-.1)/.13)**2)*.45); a = shade(a, 1-.28*np.abs(v)**3); put('rim', X, 1832, a)
v = np.linspace(-1, 1, 40)[:, None]*np.ones((1, 300)); a = mix(np.zeros((40, 300, 3), 'f')+c('#5f6366'), c('#c6cacc'), np.exp(-((v+.2)/.4)**2)); put('handle', X, 1902, a*(1+.03*noise(40, 300, 2, 40)[..., None]))
put('plate', X+312, 1902, steel(40, 120, '#75797c', '#a5a9ac', .5)); y, x = np.mgrid[-20:20, -20:20]+.5; r = np.hypot(x+5, y+6); put('rivet', X+444, 1902, mix(np.zeros((40, 40, 3), 'f')+c('#6f7376'), c('#e4e8ea'), np.exp(-(r/9)**2)))
put('potbase', X+500, 1902, np.zeros((40, 100, 3), 'f')+c('#5d5a57'))
# water, seen from above. Two discs.
def water(n, deep, edge, light):
    y, x = np.mgrid[-1:1:n*1j, -1:1:n*1j]; r = np.hypot(x, y); a = mix(np.zeros((n, n, 3), 'f')+c(deep), c(edge), r**5); q = noise(n, n, n/3, n/6)
    a = mix(a, c(light), np.exp(-((x*.35-y*.9+.42+.05*q)/.07)**2)*.38*np.clip((.9-r)*6, 0, 1)); a = mix(a, c('#ffffff'), np.exp(-((r-.955)/.022)**2)*.55); return mix(a, c(light), np.exp(-((r-.74+.03*q)/.03)**2)*.14)
put("water", X+640, 1900, water(112, "#a9c9d6", "#dbe8ec", "#f1fafc")); put("potwater", X+764, 1900, water(142, '#7f9ba6', '#5f7079', '#c4dbe4'))
Image.fromarray((np.clip(img, 0, 1)*255+.5).astype('u1')).save('props.png')
import json; json.dump(REG, open('regions.json', 'w'), indent=0)
if __name__ == '__main__': print(len(REG), 'regions')
