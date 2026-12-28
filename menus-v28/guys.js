// Shows the four guys in 3D. One canvas, drawn in as many boxes as a screen needs.
const GUY_META = /*META*/{"mullet":{"v":25212,"i":89202,"lo":[-1.1141713414690044,-0.04160000000000001,-0.6169091055851286],"hi":[1.050611970064073,5.372049423629736,1.04214957643522],"head":[[0.011402402439084636,4.313778561757485,-0.019156310967234802],[0.0038995661818139737,5.375502205602907,0.10346873356974484]]},"blond":{"v":22162,"i":88440,"lo":[-0.9807944131075754,-0.018200000000000213,-0.4935747276095997],"hi":[0.981393611151103,5.372889505349916,0.5839042534964906],"head":[[0.003218452638560798,4.307770780331084,-0.019377143723082746],[0.0011904335642731745,5.376660962684011,0.08311556435003009]]},"backwards-hat":{"v":27841,"i":89712,"lo":[-1.065978016506825,-0.012500000000000074,-0.6020638780285044],"hi":[1.0080716464526414,5.3806548710495194,1.044560765461447],"head":[[0.024702846354325292,4.389435899927011,0.014714284427182811],[0.009781550286518614,5.376712602190908,0.09830954799264813]]},"bearded":{"v":22674,"i":89742,"lo":[-1.2118733431448172,-0.0007999999999999942,-0.748304976346251],"hi":[1.2172988666727118,5.381368468176864,0.8648858662161064],"head":[[0.022620568019975362,4.26687474532997,-0.02109310256727781],[0.006773208432460098,5.384293845804681,0.05289780963408752]]}}/*END*/;
const Guys = (() => {
  const V = THREE.Vector3, ren = new THREE.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: false });
  ren.outputEncoding = THREE.sRGBEncoding; ren.setClearColor(0, 0); ren.autoClear = false;
  const lin = c => new THREE.Color(c).convertSRGBToLinear();
  const geos = {}, texs = {}, loader = new THREE.TextureLoader(), waiting = new Set();
  let onload = () => {};
  const geo = n => geos[n] || (geos[n] = fetch('guys/' + n + '.bin').then(r => { if (!r.ok) throw Error(r.status); return r.arrayBuffer(); }).then(b => {
    const M = GUY_META[n], N = M.v, q = new Uint16Array(b, 0, N * 3), pos = new Float32Array(N * 3);
    for (let i = 0; i < N * 3; i++) pos[i] = M.lo[i % 3] + q[i] / 65535 * (M.hi[i % 3] - M.lo[i % 3]);
    const g = new THREE.BufferGeometry(), A = THREE.BufferAttribute;
    g.setAttribute('position', new A(pos, 3)); g.setAttribute('uv', new A(new Uint16Array(b, N * 6, N * 2), 2, true));
    g.setAttribute('normal', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(new Int8Array(b, N * 10, N * 4), 4), 3, 0, true));
    g.setIndex(new A(new Uint16Array(b, N * 14, M.i), 1)); return g;
  }));
  // The same guy with a skeleton, for moves. Metres in the file, feet on screen.
  const rigs = {}, rig = n => rigs[n] || (rigs[n] = Promise.all([fetch('rig/' + n + '.bin').then(r => r.arrayBuffer()), fetch('rig/' + n + '.json').then(r => r.json())]).then(([b, J]) => {
    const h = new DataView(b).getUint32(0, true), K = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, h))), N = K.v, A = THREE.BufferAttribute; let o = 4 + h; const t = (T, c) => { const a = new T(b, o, c); o += a.byteLength; return a; };
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new A(t(Float32Array, N * 3), 3)); const nor = t(Int8Array, N * 4); t(Uint8Array, N * 4);
    g.setAttribute('normal', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(nor, 4), 3, 0, true)); g.setAttribute('skinIndex', new A(t(Uint8Array, N * 4), 4)); g.setAttribute('skinWeight', new A(t(Uint8Array, N * 4), 4, true)); g.setAttribute('uv', new A(t(Uint16Array, N * 2), 2, true)); g.setIndex(new A(t(Uint16Array, K.i), 1));
    return { g, K, J }; }));
  const PAR = b => ({ hips: 'root', spine: 'hips', chest: 'spine', neck: 'chest', head: 'neck' })[b] || (b.slice(0, -2) === 'upperarm' ? 'chest' : b.slice(0, -2) === 'thigh' ? 'hips' : ({ forearm: 'upperarm', hand: 'forearm', shin: 'thigh', foot: 'shin' })[b.slice(0, -2)] + b.slice(-2));
  const bones = ({ K }) => { const B = {}, at = b => new V(...K.rest[b][0]); K.bones.forEach(b => { const x = B[b] = new THREE.Bone(); x.position.copy(at(b)); if (b !== 'root') { x.position.sub(at(PAR(b))); B[PAR(b)].add(x); } }); const l = K.bones.map(b => B[b]); return { B, l, sk: new THREE.Skeleton(l, K.bones.map(b => new THREE.Matrix4().makeTranslation(...K.rest[b][0].map(v => -v)))), hip: B.hips.position.clone() }; };
  const QA = new THREE.Quaternion(), QB = new THREE.Quaternion();
  // sec: seconds into the move. Hats and glasses ride on the head bone
  const pose = (u, clip, sec) => { const r = u.rig, c = r.J.clips[clip]; if (!c) return; const f = Math.min(c.rot.length - 1.001, Math.max(0, sec * r.J.fps)), i = Math.floor(f), k = f - i;
    r.l.forEach((b, j) => { QA.fromArray(c.rot[i][j]); QB.fromArray(c.rot[i + 1][j]); b.quaternion.copy(QA).slerp(QB, k); }); const a = c.hips[i], z = c.hips[i + 1]; r.B.hips.position.set(...[0, 1, 2].map(q => r.hip.getComponent(q) + a[q] + (z[q] - a[q]) * k));
    if (u.extra) { r.m.updateMatrixWorld(true); const hd = r.B.head, m = new THREE.Matrix4().copy(u.g.matrixWorld).invert().multiply(hd.matrixWorld), R0 = r.K.rest.head[0], B0 = GUY_META[u.guy].head[0]; u.extra.matrixAutoUpdate = false; u.extra.matrix.copy(m).multiply(new THREE.Matrix4().makeScale(1 / 3, 1 / 3, 1 / 3)).multiply(new THREE.Matrix4().makeTranslation(-B0[0], -B0[1], -B0[2])); } };
  const tex = (n, o) => { const k = n + '-' + o; return texs[k] || (texs[k] = new Promise((ok, no) => loader.load('tex/' + k + '.jpg', t => { t.encoding = THREE.sRGBEncoding; t.anisotropy = 4; ok(t); }, undefined, no))); };

  const M = (c, o = {}) => new THREE.MeshLambertMaterial({ color: lin(c), side: THREE.DoubleSide, ...o });
  const lathe = (pts, m) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(...p)), 40), m);
  // Hats sit at the brim line and are wide enough to go over the cap or visor underneath.
  const HATS = {
    cowboy() { const g = new THREE.Group(), felt = M('#8a5a33');
      const crown = lathe([[.62, 0], [.6, .3], [.55, .58], [.44, .7], [.2, .66], [0, .6]], felt); crown.scale.set(.92, 1, 1.12);
      const p = crown.geometry.attributes.position; for (let i = 0; i < p.count; i++) if (p.getY(i) > .5) p.setY(i, p.getY(i) - .22 * Math.exp(-(p.getX(i) ** 2) / .03)); crown.geometry.computeVertexNormals();
      const brim = lathe([[.55, .02], [.8, 0], [1.05, .02], [1.2, .06], [1.2, .03], [1.05, -.02], [.8, -.05], [.55, -.03]], felt), q = brim.geometry.attributes.position;
      for (let i = 0; i < q.count; i++) { const x = q.getX(i), r = Math.max(0, Math.abs(x) - .5); q.setY(i, q.getY(i) + r * r * 1.1); q.setX(i, x * .9); } brim.geometry.computeVertexNormals();
      const band = lathe([[.635, .02], [.625, .15]], M('#2b1a12')); band.scale.set(.93, 1, 1.13); g.add(crown, brim, band); return g; },
    straw() { const g = new THREE.Group(), s = M('#e6c069'), rings = [];
      for (let i = 0; i <= 14; i++) rings.push([.55 + i * .058, .03 - i * .011 + (i % 2) * .014]);
      const c = []; for (let i = 0; i <= 12; i++) { const a = i / 12 * Math.PI / 2; c.push([.63 * Math.cos(a) + (i % 2) * .012, .62 * Math.sin(a)]); }
      const crown = lathe(c, s), brim = lathe(rings, s), band = lathe([[.65, .02], [.635, .17]], M('#1c2b52')); [crown, brim, band].forEach(m => m.scale.z = 1.12); g.add(crown, brim, band); return g; },
    bucket() { const g = new THREE.Group(), a = M('#fff6e4'), b = M('#1f5fbf');
      const crown = lathe([[.65, 0], [.6, .42], [.55, .5], [0, .54]], a), brim = lathe([[.65, .02], [1.02, -.22], [1, -.24], [.63, 0]], b), band = lathe([[.662, .03], [.645, .15]], b); [crown, brim, band].forEach(m => m.scale.z = 1.12); g.add(crown, brim, band); return g; },
  };
  const SHADES = {
    wrap() { const g = new THREE.Group(), geo = new THREE.CylinderGeometry(.5, .49, .19, 48, 1, true, -1.1, 2.2), p = geo.attributes.position;
      for (let i = 0; i < p.count; i++) if (p.getY(i) < 0) { const a = Math.abs(Math.atan2(p.getX(i), p.getZ(i))), lens = Math.max(0, 1 - ((a - .42) / .5) ** 2); p.setY(i, .075 - .165 * Math.sqrt(lens) ); }
      const lens = new THREE.Mesh(geo, new THREE.MeshPhongMaterial({ color: lin('#e8752a'), emissive: lin('#1b2f6e'), specular: 0x99ccff, shininess: 40, side: THREE.DoubleSide }));
      const rim = new THREE.Mesh(new THREE.TorusGeometry(.505, .02, 8, 48, 2.7), M('#fffaf0')); rim.rotation.set(Math.PI / 2, 0, Math.PI / 2 - 1.35); rim.position.y = .09; g.add(lens, rim); return g; },
  };
  // Where each guy's hat and glasses go, in feet: height, forward, tilt, size.
  const FIT = /*FIT*/{ mullet: { hy: 4.98, hz: .05, s: .84, gy: 4.69, gz: .12, gs: .92 }, blond: { hy: 4.98, hz: .03, s: .8, gy: 4.74, gz: .07, gs: .9 }, 'backwards-hat': { hy: 4.98, hz: .08, s: .8, gy: 4.74, gz: .19, gs: .88 }, bearded: { hy: 4.98, hz: .04, s: .82, gy: 4.73, gz: .1, gs: .92 } }/*ENDFIT*/;

  const blob = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 4, 32, 32, 32); g.addColorStop(0, 'rgba(30,18,8,.6)'); g.addColorStop(1, 'rgba(30,18,8,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const make = () => { const g = new THREE.Group(), m = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshLambertMaterial({})); m.visible = false;
    const sh = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 2.4), new THREE.MeshBasicMaterial({ map: blob, transparent: true, depthWrite: false })); sh.rotation.x = -Math.PI / 2; sh.position.set(.35, .01, -.1); const ring = new THREE.Mesh(new THREE.RingGeometry(1.28, 1.44, 48), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .95, depthWrite: false })); ring.rotation.x = -Math.PI / 2; ring.position.set(0, .03, .1); ring.visible = false;
    g.add(sh, ring, m); g.userData = { g, m, ring, sh, key: '' }; return g; };
  // real models from the characters thread, one per guy, in his own resting pose (metres). His own hat's triangles are left out
  const ITEMS = ['sodahat'], OWN = { mullet: [40212, 6300], bearded: [29202, 10800], 'backwards-hat': [31482, 11550] }, items = {}, bare = {};
  const item = (n, g) => items[n + g] || (items[n + g] = Promise.all([fetch(`items/${n}-${g}.bin`).then(r => r.arrayBuffer()), new Promise((ok, no) => loader.load(`items/${n}.jpg`, t => { t.encoding = THREE.sRGBEncoding; t.anisotropy = 4; ok(t); }, undefined, no))]).then(([b, map]) => {
    const h = new DataView(b).getUint32(0, true), K = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, h))), N = K.v, A = THREE.BufferAttribute; let o = 4 + h; const P = new Float32Array(b, o, N * 3).slice(), R = K.rest.head[0], B = GUY_META[g].head[0]; o += N * 12; for (let i = 0; i < N * 3; i++) P[i] = 3 * (P[i] - R[i % 3]) + B[i % 3];
    const q = new THREE.BufferGeometry(); q.setAttribute('position', new A(P, 3)); q.setAttribute('normal', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(new Int8Array(b, o, N * 4), 4), 3, 0, true)); o += N * 16; q.setAttribute('uv', new A(new Uint16Array(b, o, N * 2), 2, true)); q.setIndex(new A(new Uint16Array(b, o + N * 4, K.i), 1));
    return () => new THREE.Mesh(q, new THREE.MeshPhongMaterial({ map, specular: 0x333333, shininess: 30, side: THREE.DoubleSide })); }));
  const noHat = (g, ge) => { if (!OWN[g]) return ge; if (bare[g]) return bare[g]; const [a, n] = OWN[g], x = ge.index.array, k = new Uint16Array(x.length - n); k.set(x.subarray(0, a)); k.set(x.subarray(a + n), a); const c = bare[g] = new THREE.BufferGeometry(); for (const t in ge.attributes) c.setAttribute(t, ge.attributes[t]); c.setIndex(new THREE.BufferAttribute(k, 1)); return c; };
  // the die: a rounded box with real spots, painted by the same rules as the pictures. Opposite sides add to 7
  const HX = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), rnd = (x, y, z) => { const v = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return v - Math.floor(v); }, sm = t => t * t * (3 - 2 * t);
  const noise = (x, y, z) => { const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), a = sm(x - i), b = sm(y - j), c = sm(z - k), L = (p, q, t) => p + (q - p) * t, e = (q, r) => L(rnd(i, j + q, k + r), rnd(i + 1, j + q, k + r), a); return L(L(e(0, 0), e(1, 0), b), L(e(0, 1), e(1, 1), b), c); };
  const SKIN = { white: [() => '#fffaf0', '#1d1512'], red: [() => '#e02a1a', '#fffaf0'], wood: [(x, y, z) => Math.sin((x + z * .3) * 26 + 3 * noise(x * 3, y * 3, z * 3)) > .35 ? '#8a4f22' : '#cf9150', '#2b1608'], camo: [(x, y, z) => { const n = noise(x * 5 + 9, y * 5, z * 5); return n < .4 ? '#3f4a2a' : n < .56 ? '#7d8450' : n < .66 ? '#6a4a2c' : '#b9ae80'; }, '#fffaf0'],
    melon: [(x, y, z) => [x, y, z].map(Math.abs).sort((a, b) => b - a)[1] > .385 ? '#2f9e44' : '#ff4358', '#1d1512'], disco: [(x, y, z) => ['#ffffff', '#9fb4cc', '#ff8ac4', '#7be0ff', '#ffe27a', '#5d7190', '#ffffff'][Math.floor(rnd(...[x, y, z].map(v => Math.floor(v * 6.98 + 3.5))) * 7)], '#1d1512'], pool: [(x, y, z) => [x, y, z].reduce((s, v) => s + Math.floor(v * 5.98 + 3), 0) & 1 ? '#4fc3ec' : '#a6e4fa', '#123a6b'], beach: [(x, y, z) => ['#e02a1a', '#fffaf0', '#ffc814', '#fffaf0', '#2c7be0', '#fffaf0'][Math.floor((Math.atan2(z, x) / Math.PI / 2 + 1.04) * 6) % 6], '#141c33'], seaglass: [(x, y, z) => noise(x * 3 + 5, y * 3, z * 3) > .5 ? '#7fdcc8' : '#92e6d3', '#fffaf0'] };
  const SPOTS = [[[0, 0]], [[-1, -1], [1, 1]], [[-1, -1], [0, 0], [1, 1]], [[-1, -1], [1, 1], [-1, 1], [1, -1]], [[-1, -1], [1, 1], [-1, 1], [1, -1], [0, 0]], [[-1, -1], [1, 1], [-1, 1], [1, -1], [-1, 0], [1, 0]]], SIDES = [[1, 6], [3, 4], [5, 2]], dice = {};
  const dieOf = id => { const D = dice[id] || (dice[id] = (() => { const [paint, dot] = SKIN[id] || SKIN.white, q = new THREE.BoxGeometry(1, 1, 1, 10, 10, 10), P = q.attributes.position, N = q.attributes.normal, r = .13, v = new V(), c = new V();
      for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i); c.copy(v).clampScalar(-.5 + r, .5 - r); v.sub(c).normalize(); N.setXYZ(i, v.x, v.y, v.z); v.multiplyScalar(r).add(c); P.setXYZ(i, v.x, v.y, v.z); }
      const plain = id === 'white' || id === 'red', Z = 128, m = [0, 1, 2, 3, 4, 5].map(f => { const o = { specular: 0x2c2c2c, shininess: 60 }; if (plain) return new THREE.MeshPhongMaterial({ ...o, color: lin(paint()) }); const k = document.createElement('canvas'); k.width = k.height = Z; const x = k.getContext('2d'), I = x.createImageData(Z, Z);
        for (let j = 0; j < Z; j++) for (let i = 0; i < Z; i++) { const u = (i + .5) / Z - .5, w = .5 - (j + .5) / Z, p = [[.499, w, -u], [-.499, w, u], [u, .499, -w], [u, -.499, w], [u, w, .499], [-u, w, -.499]][f], h = HX(paint(...p)); I.data.set([...h, 255], (j * Z + i) * 4); } x.putImageData(I, 0, 0); const t = new THREE.CanvasTexture(k); t.encoding = THREE.sRGBEncoding; t.anisotropy = 4; return new THREE.MeshPhongMaterial({ ...o, map: t }); });
      return { q, m, ball: new THREE.SphereGeometry(1, 20, 12), dm: new THREE.MeshPhongMaterial({ color: lin(dot), specular: 0x222222, shininess: 40 }) }; })());
    const g = new THREE.Group(); g.add(new THREE.Mesh(D.q, D.m)); SIDES.forEach((two, a) => two.forEach((n, s) => SPOTS[n - 1].forEach(([u, w]) => { const b = new THREE.Mesh(D.ball, D.dm), at = [u * .25, w * .25], sz = [.095, .095]; at.splice(a, 0, s ? -.497 : .497); sz.splice(a, 0, .018); b.position.set(...at); b.scale.set(...sz); g.add(b); }))); return g; };
  const cupMesh = {}; const cup = id => cupMesh[id] || (cupMesh[id] = Promise.all([fetch('items/cup.bin').then(r => r.arrayBuffer()), new Promise(ok => loader.load(id && id !== 'red' ? `items/cup-${id}.jpg` : 'items/cup.jpg', t => { t.encoding = THREE.sRGBEncoding; ok(t); }))]).then(([b, map]) => { const [n, i] = new Uint32Array(b, 0, 2), q = new THREE.BufferGeometry(), A = THREE.BufferAttribute; q.setAttribute('position', new A(new Float32Array(b, 8, n * 3), 3)); q.setAttribute('normal', new A(new Float32Array(b, 8 + n * 12, n * 3), 3)); q.setAttribute('uv', new A(new Float32Array(b, 8 + n * 24, n * 2), 2)); q.setIndex(new A(new Uint16Array(b, 8 + n * 32, i), 1)); return new THREE.Mesh(q, new THREE.MeshPhongMaterial({ map, specular: 0x222222, shininess: 40, side: THREE.DoubleSide })); }));
  // things standing on the grass: { die or cup, x, z, size, up, turn: [x, y, z] }
  const things = (st, L) => { st.things = st.things || []; L.forEach((w, i) => { const key = w.die + '|' + (w.cup || ''); let t = st.things[i]; if (!t || t.key !== key) { if (t) st.s.remove(t.g); const g = new THREE.Group(), b = new THREE.Group(), sh = new THREE.Mesh(new THREE.PlaneGeometry(2.3, 1.7), new THREE.MeshBasicMaterial({ map: blob, transparent: true, depthWrite: false })); sh.rotation.x = -Math.PI / 2; sh.position.set(.12, .015, -.05); g.add(sh, b); t = st.things[i] = { key, g, b, sh }; st.s.add(g); const d = dieOf(w.die);
      if (w.cup) { sh.scale.setScalar(.5); d.scale.setScalar(.31); d.position.set(.02, .74, 0); d.rotation.set(.5, .7, .35); b.add(d); waiting.add('cup'); cup(w.cup).then(m => { waiting.delete('cup'); b.add(m.clone()); onload(); }); } else { d.position.y = .5; b.add(d); } t.d = d; }
      t.g.position.set(w.x, 0, w.z); t.g.scale.setScalar(w.size); t.b.position.y = w.up || 0; if (!w.cup) t.d.rotation.set(...w.turn); else t.b.rotation.set(0, w.turn[1], w.turn[2]); t.sh.material.opacity = 1 - Math.min(.7, (w.up || 0) * .6); }); };
  const dress = (g, w) => { const u = g.userData, key = [w.guy, w.outfit, w.hat, w.shades].join(); if (u.key === key) return; u.key = key;
    waiting.add(key); const real = ITEMS.includes(w.hat); Promise.all([geo(w.guy), tex(w.guy, w.outfit), real && item(w.hat, w.guy)]).then(([ge, t, mk]) => { waiting.delete(key); if (u.key !== key) return; u.m.geometry = real ? noHat(w.guy, ge) : ge; u.m.material.map = t; u.m.material.needsUpdate = true; u.m.visible = true;
      if (u.extra) g.remove(u.extra); const x = u.extra = new THREE.Group(), f = FIT[w.guy];
      if (real) x.add(mk()); if (HATS[w.hat]) { const h = HATS[w.hat](); h.position.set(f.hx || 0, f.hy, f.hz); h.rotation.x = f.ht || 0; h.scale.setScalar(f.s); x.add(h); }
      if (SHADES[w.shades]) { const h = SHADES[w.shades](); h.position.set(f.hx || 0, f.gy, f.gz); h.rotation.x = f.gt || 0; h.scale.setScalar(f.gs || 1); x.add(h); }
      g.add(x); onload(); }).catch(() => { waiting.delete(key); u.key = ''; onload(); }); };

  const move = (g, w) => { const u = g.userData, want = w.move && w.guy; if (!want) { if (u.rig) { u.rig.m.visible = false; if (u.extra) u.extra.matrixAutoUpdate = true; } return false; }
    if (u.rig && u.rig.n !== w.guy) { g.remove(u.rig.m); u.rig = null; }
    if (!u.rig) { if (u.asked !== w.guy) { u.asked = w.guy; waiting.add('rig' + w.guy); rig(w.guy).then(R => { waiting.delete('rig' + w.guy); if (u.asked !== w.guy) return; u.asked = ''; const b = bones(R), m = new THREE.SkinnedMesh(R.g, new THREE.MeshLambertMaterial({ skinning: true })); m.frustumCulled = false; m.add(b.B.root); m.bind(b.sk, new THREE.Matrix4()); m.scale.setScalar(3); g.add(m); u.rig = { ...R, ...b, m, n: w.guy }; onload(); }).catch(() => { waiting.delete('rig' + w.guy); u.asked = ''; }); } return false; }
    const M_ = u.rig.m; if (M_.material.map !== u.m.material.map) { M_.material.map = u.m.material.map; M_.material.needsUpdate = true; } M_.visible = !!u.m.material.map; u.guy = w.guy; g.updateMatrixWorld(); pose(u, w.move, w.sec || 0); return true; };

  const stages = {};
  const stage = id => { if (stages[id]) return stages[id]; const s = new THREE.Scene(), cam = new THREE.PerspectiveCamera(24, 1, 1, 80);
    s.add(new THREE.HemisphereLight(0xe4efff, 0x7a6a44, .72)); const sun = new THREE.DirectionalLight(0xffe2b8, .85); sun.position.set(-5, 7, 8); s.add(sun); const rim = new THREE.DirectionalLight(0xffc98a, .35); rim.position.set(6, 5, -6); s.add(rim);
    const edge = new THREE.DirectionalLight(0, 0); edge.position.set(-6, 4, -6); s.add(edge); return stages[id] = { s, cam, guys: [], L: [s.children[0], sun, rim, edge] }; };
  const DAY = [[0xe4efff, 0x7a6a44, .72], [0xffe2b8, .85, [-5, 7, 8]], [0xffc98a, .35, [6, 5, -6]], [0, 0, [-6, 4, -6]]];
  // view: { id, box: DOMRect-like, crew: [{guy,outfit,hat,shades,x,z,turn}], y, h, dist }
  // rubs out everything below a slanted line, from [width, y at the left, y at the right] in screen pixels
  const wm = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ blending: THREE.CustomBlending, blendSrc: THREE.ZeroFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.ZeroFactor, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide })), ws = new THREE.Scene(), wc = new THREE.OrthographicCamera(0, 1, 1, 0, -1, 1); wm.frustumCulled = false; ws.add(wm);
  const wipe = ([w, a, b], H) => { wm.geometry.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, H - a, 0, w, H - b, 0, w, 0, 0, 0, H - a, 0, w, 0, 0, 0, 0, 0]), 3)); wc.right = w; wc.top = H; wc.updateProjectionMatrix(); ren.setViewport(0, 0, w, H); ren.setScissor(0, 0, w, H); ren.render(ws, wc); };
  const ray = new THREE.Raycaster(), V2 = new THREE.Vector2();
  return {
    // x and y are pixels inside the view's box; answers which guy was touched and how high up, in feet
    pick(id, b, x, y) { const st = stages[id]; if (!st) return null; st.s.updateMatrixWorld(); ray.setFromCamera(V2.set(x / b.width * 2 - 1, 1 - y / b.height * 2), st.cam);
      const hit = st.guys.map((g, i) => g.visible && { i, h: ray.intersectObjects([g.userData.m, ...(g.userData.extra ? g.userData.extra.children : [])], true)[0] }).filter(q => q && q.h).sort((a, c) => a.h.distance - c.h.distance)[0]; return hit ? { i: hit.i, up: hit.h.point.y } : null; },
    HATS, SHADES, lin, stages,
    // where a point of a scene lands inside its box, in pixels
    spot(id, b, x, y, z) { const c = stages[id]?.cam; if (!c) return null; c.updateMatrixWorld(); const p = new V(x, y, z).project(c); return [(p.x + 1) / 2 * b.width, (1 - p.y) / 2 * b.height]; },
    // a still of one guy in the middle of a move, with a white cut-out edge
    async snap(w, W = 300, Hh = 440) { const st = stage('snap'), g = st.guys[0] || (st.guys[0] = make(), st.s.add(st.guys[0]), st.guys[0]); dress(g, w); g.visible = true; g.userData.sh.visible = false; g.rotation.y = w.turn || 0;
      for (let i = 0; i < 200; i++) { if (move(g, w) && g.userData.m.material.map) break; await new Promise(r => setTimeout(r, 50)); } g.userData.m.visible = false;
      const rt = new THREE.WebGLRenderTarget(W * 2, Hh * 2, { encoding: THREE.sRGBEncoding }), c = st.cam, need = 6.4; c.fov = 24; c.aspect = W / Hh; c.position.set(0, 2.9, need / 2 / Math.tan(12 * Math.PI / 180)); c.lookAt(0, 2.75, 0); c.updateProjectionMatrix();
      ren.setScissorTest(false); const vp = ren.getViewport(new THREE.Vector4()); ren.setRenderTarget(rt); ren.clear(); ren.render(st.s, c); const px = new Uint8Array(W * Hh * 16); ren.readRenderTargetPixels(rt, 0, 0, W * 2, Hh * 2, px); ren.setRenderTarget(null); ren.setViewport(vp); rt.dispose();
      const mk = () => { const q = document.createElement('canvas'); q.width = W * 2; q.height = Hh * 2; return q; }, a = mk(), im = new ImageData(W * 2, Hh * 2); for (let y = 0; y < Hh * 2; y++) im.data.set(px.subarray((Hh * 2 - 1 - y) * W * 8, (Hh * 2 - y) * W * 8), y * W * 8); a.getContext('2d').putImageData(im, 0, 0);
      const s1 = mk(), s2 = s1.getContext('2d'); for (let i = 0; i < 48; i++) for (const R of [7, 14]) s2.drawImage(a, Math.cos(i / 48 * 6.2832) * R, Math.sin(i / 48 * 6.2832) * R); s2.globalCompositeOperation = 'source-in'; s2.fillStyle = '#fff'; s2.fillRect(0, 0, W * 2, Hh * 2); s2.globalCompositeOperation = 'source-over'; s2.drawImage(a, 0, 0);
      let x0 = 1e9, x1 = 0, y0 = 1e9, y1 = 0; const D = s2.getImageData(0, 0, W * 2, Hh * 2).data; for (let y = 0; y < Hh * 2; y += 2) for (let x = 0; x < W * 2; x += 2) if (D[(y * W * 2 + x) * 4 + 3] > 20) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
      const o = document.createElement('canvas'); o.width = x1 - x0 + 4; o.height = y1 - y0 + 4; o.getContext('2d').drawImage(s1, -x0 + 2, -y0 + 2); return o.toDataURL('image/webp', .9); },
    length: (n, c) => rigs[n] ? rigs[n].then(R => R.J.clips[c].rot.length / R.J.fps) : null,
    el: ren.domElement, set onload(f) { onload = f; }, get busy() { return waiting.size; },
    size(w, h) { ren.setPixelRatio(Math.min(2, devicePixelRatio || 1)); ren.setSize(w, h); },
    draw(views, H, t = 0) { let u_; ren.setScissorTest(false); ren.clear(); ren.setScissorTest(true);
      for (const v of views) { const st = stage(v.id), b = v.box; if (b.width < 2 || b.height < 2) continue;
        while (st.guys.length < v.crew.length) { const g = make(); st.guys.push(g); st.s.add(g); }
        st.guys.forEach((g, i) => { const w = v.crew[i]; g.visible = !!w; if (!w) return; dress(g, w); g.userData.ring.visible = !!w.ring; g.userData.m.material.color.setHex(w.dark ? 0x05080f : 0xffffff); g.userData.m.material.emissive.setHex(w.dark ? w.dark : 0); g.position.set(w.x || 0, w.up || 0, w.z || 0); g.rotation.y = w.turn || 0; const br = 1 + .006 * Math.sin(t * 1.9 + i * 2); u_ = move(g, w); if (g.userData.key) g.userData.m.visible = !u_ && !!g.userData.m.material.map; g.userData.m.scale.set(1, br, 1); if (g.userData.extra && !u_) g.userData.extra.scale.set(1, br, 1); });
        { const [h, ...ls] = v.light || DAY, L = st.L; L[0].color.setHex(h[0]); L[0].groundColor.setHex(h[1]); L[0].intensity = h[2]; ls.forEach(([c, p, at], i) => { const q = L[i + 1]; q.color.setHex(c); q.intensity = p; q.position.set(...at); }); }
        if (v.things) things(st, v.things);
        const c = st.cam; c.fov = 24; c.aspect = b.width / b.height; const need = Math.max(v.h, (v.w || 0) / c.aspect), D = need / 2 / Math.tan(12 * Math.PI / 180); c.position.set(0, v.y + (v.lift || 0), D); c.lookAt(0, v.y, 0); c.updateProjectionMatrix();
        ren.setViewport(b.left, H - b.top - b.height, b.width, b.height); ren.setScissor(b.left, H - b.top - b.height, b.width, b.height); ren.clearDepth(); ren.render(st.s, c);
        if (v.cut) wipe(v.cut, H); } },
  };
})();
