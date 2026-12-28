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
      const crown = lathe(c, s), brim = lathe(rings, s), band = lathe([[.65, .02], [.635, .17]], M('#d8321f')); [crown, brim, band].forEach(m => m.scale.z = 1.12); g.add(crown, brim, band); return g; },
    bucket() { const g = new THREE.Group(), a = M('#fff6e4'), b = M('#1f5fbf');
      const crown = lathe([[.65, 0], [.6, .42], [.55, .5], [0, .54]], a), brim = lathe([[.65, .02], [1.02, -.22], [1, -.24], [.63, 0]], b), band = lathe([[.662, .03], [.645, .15]], b); [crown, brim, band].forEach(m => m.scale.z = 1.12); g.add(crown, brim, band); return g; },
  };
  const SHADES = {
    wrap() { const g = new THREE.Group(), geo = new THREE.CylinderGeometry(.5, .49, .19, 48, 1, true, -1.1, 2.2), p = geo.attributes.position;
      for (let i = 0; i < p.count; i++) if (p.getY(i) < 0) { const a = Math.abs(Math.atan2(p.getX(i), p.getZ(i))), lens = Math.max(0, 1 - ((a - .42) / .5) ** 2); p.setY(i, .075 - .165 * Math.sqrt(lens) ); }
      const lens = new THREE.Mesh(geo, new THREE.MeshPhongMaterial({ color: lin('#1d2f57'), emissive: lin('#1c1030'), specular: 0x99ccff, shininess: 40, side: THREE.DoubleSide }));
      const rim = new THREE.Mesh(new THREE.TorusGeometry(.505, .02, 8, 48, 2.7), M('#ffb32e')); rim.rotation.set(Math.PI / 2, 0, Math.PI / 2 - 1.35); rim.position.y = .09; g.add(lens, rim); return g; },
  };
  // Where each guy's hat and glasses go, in feet: height, forward, tilt, size.
  const FIT = /*FIT*/{ mullet: { hy: 4.98, hz: .05, s: .84, gy: 4.69, gz: .12, gs: .92 }, blond: { hy: 4.98, hz: .03, s: .8, gy: 4.74, gz: .07, gs: .9 }, 'backwards-hat': { hy: 4.98, hz: .08, s: .8, gy: 4.74, gz: .19, gs: .88 }, bearded: { hy: 4.98, hz: .04, s: .82, gy: 4.73, gz: .1, gs: .92 } }/*ENDFIT*/;

  const blob = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 4, 32, 32, 32); g.addColorStop(0, 'rgba(30,18,8,.6)'); g.addColorStop(1, 'rgba(30,18,8,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const make = () => { const g = new THREE.Group(), m = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshLambertMaterial({})); m.visible = false;
    const sh = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 2.4), new THREE.MeshBasicMaterial({ map: blob, transparent: true, depthWrite: false })); sh.rotation.x = -Math.PI / 2; sh.position.set(.35, .01, -.1); const ring = new THREE.Mesh(new THREE.RingGeometry(1.28, 1.44, 48), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .95, depthWrite: false })); ring.rotation.x = -Math.PI / 2; ring.position.set(0, .03, .1); ring.visible = false;
    g.add(sh, ring, m); g.userData = { m, ring, key: '' }; return g; };
  const dress = (g, w) => { const u = g.userData, key = [w.guy, w.outfit, w.hat, w.shades].join(); if (u.key === key) return; u.key = key;
    waiting.add(key); Promise.all([geo(w.guy), tex(w.guy, w.outfit)]).then(([ge, t]) => { waiting.delete(key); if (u.key !== key) return; u.m.geometry = ge; u.m.material.map = t; u.m.material.needsUpdate = true; u.m.visible = true;
      if (u.extra) g.remove(u.extra); const x = u.extra = new THREE.Group(), f = FIT[w.guy];
      if (HATS[w.hat]) { const h = HATS[w.hat](); h.position.set(f.hx || 0, f.hy, f.hz); h.rotation.x = f.ht || 0; h.scale.setScalar(f.s); x.add(h); }
      if (SHADES[w.shades]) { const h = SHADES[w.shades](); h.position.set(f.hx || 0, f.gy, f.gz); h.rotation.x = f.gt || 0; h.scale.setScalar(f.gs || 1); x.add(h); }
      g.add(x); onload(); }).catch(() => { waiting.delete(key); u.key = ''; onload(); }); };

  const stages = {};
  const stage = id => { if (stages[id]) return stages[id]; const s = new THREE.Scene(), cam = new THREE.PerspectiveCamera(24, 1, 1, 80);
    s.add(new THREE.HemisphereLight(0xe4efff, 0x7a6a44, .72)); const sun = new THREE.DirectionalLight(0xffe2b8, .85); sun.position.set(-5, 7, 8); s.add(sun); const rim = new THREE.DirectionalLight(0xffc98a, .35); rim.position.set(6, 5, -6); s.add(rim);
    return stages[id] = { s, cam, guys: [] }; };
  // view: { id, box: DOMRect-like, crew: [{guy,outfit,hat,shades,x,z,turn}], y, h, dist }
  const ray = new THREE.Raycaster(), V2 = new THREE.Vector2();
  return {
    // x and y are pixels inside the view's box; answers which guy was touched and how high up, in feet
    pick(id, b, x, y) { const st = stages[id]; if (!st) return null; st.s.updateMatrixWorld(); ray.setFromCamera(V2.set(x / b.width * 2 - 1, 1 - y / b.height * 2), st.cam);
      const hit = st.guys.map((g, i) => g.visible && { i, h: ray.intersectObjects([g.userData.m, ...(g.userData.extra ? g.userData.extra.children : [])], true)[0] }).filter(q => q && q.h).sort((a, c) => a.h.distance - c.h.distance)[0]; return hit ? { i: hit.i, up: hit.h.point.y } : null; },
    HATS, SHADES, lin,
    el: ren.domElement, set onload(f) { onload = f; }, get busy() { return waiting.size; },
    size(w, h) { ren.setPixelRatio(Math.min(2, devicePixelRatio || 1)); ren.setSize(w, h); },
    draw(views, H, t = 0) { ren.setScissorTest(false); ren.clear(); ren.setScissorTest(true);
      for (const v of views) { const st = stage(v.id), b = v.box; if (b.width < 2 || b.height < 2) continue;
        while (st.guys.length < v.crew.length) { const g = make(); st.guys.push(g); st.s.add(g); }
        st.guys.forEach((g, i) => { const w = v.crew[i]; g.visible = !!w; if (!w) return; dress(g, w); g.userData.ring.visible = !!w.ring; g.userData.m.material.color.setHex(w.dark ? 0x05080f : 0xffffff); g.userData.m.material.emissive.setHex(w.dark ? w.dark : 0); g.position.set(w.x || 0, w.up || 0, w.z || 0); g.rotation.y = w.turn || 0; const br = 1 + .006 * Math.sin(t * 1.9 + i * 2); g.userData.m.scale.set(1, br, 1); if (g.userData.extra) g.userData.extra.scale.set(1, br, 1); });
        const c = st.cam; c.fov = 24; c.aspect = b.width / b.height; const need = Math.max(v.h, (v.w || 0) / c.aspect), D = need / 2 / Math.tan(12 * Math.PI / 180); c.position.set(0, v.y + (v.lift || 0), D); c.lookAt(0, v.y, 0); c.updateProjectionMatrix();
        ren.setViewport(b.left, H - b.top - b.height, b.width, b.height); ren.setScissor(b.left, H - b.top - b.height, b.width, b.height); ren.render(st.s, c); } },
  };
})();
