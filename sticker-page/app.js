// The stickers page. Everything is placed in points inside the 390 x 640 space between the top bar and the tabs.
// The cooler, the magnets and the top of the doors stay put (0 to PIN). The rest of the fridge scrolls under them once a door has more than five stickers.
const K = {
  fireball: { n: 'Fireball', t: 'toss', c: 4, l: 6, p: .34, e: 'silver', d: 'Comes off the table twice as fast.' }, pots: { n: 'Pots', t: 'toss', c: 5, l: 3, p: 1, e: 'blue', d: 'Their cups turn into big kitchen pots.' },
  drop: { n: 'Drop shot', t: 'toss', c: 3, l: 2, p: .4, d: 'Lands soft and dribbles off the closest edge.' }, zigzag: { n: 'Zigzag', t: 'toss', c: 4, l: 1, p: .4, d: 'Swerves side to side after the bounce.' }, ghost: { n: 'Ghost die', t: 'toss', c: 3, l: 0, at: 6, d: 'Disappears at the top and comes back after the bounce.' },
  slowmo: { n: 'Slow-mo', t: 'def', c: 4, l: 4, p: .22, e: 'blue', d: 'Time slows down when the die bounces.' }, hands: { n: 'Foam hands', t: 'def', c: 4, l: 8, p: 0, e: 'holo', d: 'Giant foam fingers that catch from further away.' },
  dive: { n: 'Super dive', t: 'def', c: 3, l: 5, p: .55, e: 'silver', d: 'Dive twice as far, with a surer grab.' }, tramp: { n: 'Trampoline', t: 'def', c: 3, l: 7, p: .43, e: 'gold', d: 'The first drop bounces back up for a second try.' }, lids: { n: 'Lids', t: 'def', c: 5, l: 0, at: 7, d: 'Covers your cups, so nothing can sink.' } };
// xs: middle of each column. y: top of the first row. r: row height. s: art size. The cooler: lid words at ly, stickers at cy
const V = {
  now: { n: 'Today, 10 stickers' }, later: { n: 'Later, 20 stickers' } };
const O = { xs: [[53, 138], [252, 337]], y: 260, r: 115, s: 78, ly: 64, cy: 96, cs: 82 }, PIN = 256;
// stand-ins for stickers that don't exist yet, only to try a full fridge
const MORE = { toss: ['fireball', 'drop', 'zigzag', 'pots', 'ghost'], def: ['tramp', 'dive', 'hands', 'lids', 'slowmo'] };
for (const t in MORE) MORE[t].forEach((a, i) => { K[`${t}${i + 6}`] = { n: `New ${i + 1}`, t, art: a, test: 1, c: 3 + i % 3, l: i < 3 ? 3 - i : 0, p: .3 + i * .2, at: 8 + i, d: 'A stand-in, so you can try a full fridge.' }; });
const $ = q => document.querySelector(q), sc = $('#scene'), PIP = { 3: [[6, 6], [12, 12], [18, 18]], 4: [[6.5, 6.5], [17.5, 6.5], [6.5, 17.5], [17.5, 17.5]], 5: [[6, 6], [18, 6], [12, 12], [6, 18], [18, 18]] };
const cost = n => `<svg class="c" viewBox="0 0 24 24"><rect x=".7" y=".7" width="22.6" height="22.6" rx="5.5" fill="#fffdf6" stroke="#141c33" stroke-width="1.6"/>${PIP[n].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="2.7" fill="#141c33"/>`).join('')}</svg>`;
let v = V[location.hash.slice(1)] ? location.hash.slice(1) : 'now', top_ = 0, on = ['fireball', 'pots', 'slowmo'], drag = null, arm = null, say = 0;
const lane = t => Object.keys(K).filter(k => K[k].t === t && (v === 'later' || !K[k].test)), CX = [90, 195, 300], art = k => K[k].art || k;
// the water dispenser always has the inside spot in the last row of the toss door
const rows = () => Math.max(3, Math.ceil((lane('toss').length + 1) / 2), Math.ceil(lane('def').length / 2)), tall = () => 640 + (rows() - 3) * O.r, room = () => tall() - 640;
const home = k => { const o = O, t = K[k].t, i = lane(t).indexOf(k), side = t === 'toss' ? 0 : 1; const col = i % 2; return [o.xs[side][col], o.y + Math.floor(i / 2) * o.r + o.s / 2]; };
const slot = i => [CX[i], O.cy + O.cs / 2];
// which stickers on the cooler this one may replace: never the last of the other type
const legal = k => on.filter(o => { const s = on.map(q => q === o ? k : q).map(q => K[q].t); return s.includes('toss') && s.includes('def'); });
// toss on the left, defense on the right, whichever is second of its type in the middle
const sort = a => { const T = a.filter(k => K[k].t === 'toss'), D = a.filter(k => K[k].t === 'def'); return T.length > 1 ? [...T, ...D] : [...T, ...D]; };
const swap = (k, o) => { on = sort(on.map(q => q === o ? k : q));  };
function build() {
  const o = O, bg = `background-image:url(img/fridge-${rows()}.jpg)`; top_ = 0; on = ['fireball', 'pots', 'slowmo'];
  const at_ = (k, h) => { const [x, y] = home(k), s = o.s; return h(x, y, s, `--m:url(cards/${art(k)}.webp)`, K[k]); }, all = [...lane('toss'), ...lane('def')];
  sc.innerHTML = `<div id="win"><div id="roll" style="height:${tall()}px;${bg}">` + all.map(k => at_(k, (x, y, s, m, q) => `<div class="hm" style="left:${x - s / 2}px;top:${y - s / 2}px;width:${s}px;height:${s}px;${m}" data-h="${k}">${q.l ? '<div class="ptch"></div>' : ''}</div><div class="lb" data-l="${k}" style="left:${x - 46}px;width:92px;top:${y + s / 2 + 3}px">${q.n}${q.l ? q.l < 8 ? `<i><u style="width:${q.p * 100}%"></u></i>` : '' : `<small>At level ${q.at}</small>`}</div>`)).join('')
    + `</div></div><div id="cap" style="${bg}"></div>` + `<div class="lid" style="left:38px;width:314px;top:${o.ly - 10}px;height:26px"></div>` + [0, 1, 2].map(i => `<div class="cn" data-c="${i}" style="left:${CX[i] - 55}px;width:110px;top:${o.cy + o.cs + 3}px"></div>`).join('')
    + `<div id="over"></div>`;
  all.forEach(k => at_(k, (x, y, s, m, q) => { $('#roll').insertAdjacentHTML('beforeend', `<div class="st ${q.e ? 'w' : ''} ${q.l ? '' : 'lk'} ${q.p === 1 ? 'up' : ''}" data-k="${k}" style="width:${s}px;height:${s}px;${m}">${q.l ? `<img class="a" src="cards/${art(k)}${q.e ? '-' + q.e : ''}.webp" alt="${q.n}" draggable="false"><b class="n">${q.l}</b>` : '<div class="ptch"></div>'}</div>`); }));
  $('#pick').innerHTML = Object.keys(V).map((k, i) => `<button data-v="${k}" aria-pressed="${k === v}">${i + 1}. ${V[k].n}</button>`).join(''); draw(); }
// a sticker lives on the door that scrolls, or on the layer that stays put. Moving between them keeps it where it looks
const put = (e, up) => { const to = up ? $('#over') : $('#roll'); if (e.parentNode === to) return; const m = new DOMMatrix(getComputedStyle(e).transform), d = up ? -top_ : top_; e.style.transition = 'none'; to.append(e); e.style.transform = `translate(${m.e}px,${m.f + d}px) scale(${m.a})`; void e.offsetWidth; e.style.transition = ''; };
const roll = y => { top_ = Math.max(0, Math.min(room(), y)); $('#roll').style.transform = `translateY(${-top_}px)`; $("#cap").classList.toggle("dn", top_ > 0); };
const at = (e, [x, y], z = 1) => { const s = O.s; e.style.transform = `translate(${x - s / 2}px,${y - s / 2}px) scale(${z})`; };
function draw() { const o = O, act = drag?.k || arm, L = act ? legal(act) : [];
  document.querySelectorAll('.st').forEach(e => { const k = e.dataset.k, i = on.indexOf(k); if (drag?.k === k && drag.live) return; e.classList.toggle('on', i >= 0); e.classList.toggle('ok', i >= 0 && !!act && L.includes(k)); e.classList.toggle('no', i >= 0 && !!act && !L.includes(k)); e.classList.toggle('hit', drag?.o === k); if (i >= 0) { clearTimeout(e.back); put(e, true); at(e, slot(i), o.cs / o.s); } else if (e.parentNode.id === 'over') { const [x, y] = home(k); at(e, [x, y - top_]); clearTimeout(e.back); e.back = setTimeout(() => { put(e, false); at(e, home(k)); }, 340); } else at(e, home(k)); });
  document.querySelectorAll('.lb').forEach(e => { const k = e.dataset.l; e.classList.toggle('q', !K[k].l || on.includes(k)); e.classList.toggle('up', K[k].p === 1); });
  document.querySelectorAll('.cn').forEach((e, i) => { const k = on[i]; e.innerHTML = cost(K[k].c) + K[k].n; e.classList.toggle('no', !!act && !L.includes(k)); });
  const bad = drag?.bad, w = bad ? full(drag.k) : say, l = $('.lid'); l.className = 'lid' + (w ? ` msg ${K[on[0]].t !== K[on[1]].t ? 'rt' : ''}` : ''); l.innerHTML = w ? `<span>${w}</span>` : '<span>Toss</span><span>Either</span><span>Defense</span>'; }
const full = k => `Only 2 ${K[k].t === 'toss' ? 'toss' : 'defense'} stickers fit`;
const tell = t => { say = t; draw(); clearTimeout(tell.t); tell.t = setTimeout(() => { say = 0; draw(); }, 2200); };
const shake = k => { const e = $(`.st[data-k=${k}]`); e.classList.remove('shk'); void e.offsetWidth; e.classList.add('shk'); setTimeout(() => e.classList.remove('shk'), 450); };
const pt = e => { const r = sc.getBoundingClientRect(), z = r.width / 390; return [(e.clientX - r.left) / z, (e.clientY - r.top) / z]; };
const over = (x, y) => { const o = O; if (y < o.ly - 24 || y > o.cy + o.cs + 34) return null; return on[x < 142 ? 0 : x < 248 ? 1 : 2]; };
const tryOn = (k, o) => { if (legal(k).includes(o)) { swap(k, o); navigator.vibrate?.(12); return true; } tell(full(k)); setTimeout(() => shake(o)); return false; };
const el_ = k => $(`.st[data-k=${k}]`), HOLD = 170;
const lift = () => { const d = drag; if (!d || d.live || d.roll) return; d.live = true; const e = el_(d.k); clearTimeout(e.back); put(e, true); e.classList.add('dr'); navigator.vibrate?.(8); at(e, [d.x, d.y - d.up]); draw(); };
let glide = 0;
sc.addEventListener('pointerdown', e => { cancelAnimationFrame(glide); if (drag) return; const [x, y] = pt(e), s = e.target.closest('.st,.hm'), k = s?.dataset.k || s?.dataset.h; if (arm) { const o = over(x, y), a = arm; arm = null; if (o) tryOn(a, o); return draw(); }
  const can = k && K[k].l && !on.includes(k); drag = { k, can, s: [x, y], x, y, t0: top_, id: e.pointerId, live: false, o: null, up: e.pointerType === 'touch' ? 30 : 0, v: 0, at: e.timeStamp }; sc.setPointerCapture(e.pointerId); if (room() && can) drag.h = setTimeout(lift, HOLD); });
sc.addEventListener('pointermove', e => { if (!drag || e.pointerId !== drag.id) return; const [x, y] = pt(e), d = drag, far = Math.hypot(x - d.s[0], y - d.s[1]) > 8; d.v = (d.y - y) / Math.max(1, e.timeStamp - d.at); d.at = e.timeStamp; d.x = x; d.y = y;
  if (!d.live) { if (!far && !d.roll) return; if (room() && !(e.pointerType === 'mouse' && d.can)) { clearTimeout(d.h); if (d.s[1] > PIN || d.roll) { d.roll = true; roll(d.t0 + d.s[1] - y); } return; } if (!d.can) return; lift(); }
  at(el_(d.k), [x, y - d.up]); const o = over(x, y - d.up); d.o = o && legal(d.k).includes(o) ? o : null; d.bad = !!o && !d.o; draw(); });
const end = e => { if (!drag || e.pointerId !== drag.id) return; const d = drag; drag = null; clearTimeout(d.h); if (d.roll) { let v_ = e.timeStamp - d.at > 60 ? 0 : d.v, l = performance.now(); const go = n => { const dt = Math.min(32, n - l); l = n; roll(top_ + v_ * dt); v_ *= Math.pow(.996, dt); if (Math.abs(v_) > .02) glide = requestAnimationFrame(go); }; glide = requestAnimationFrame(go); return; }
  if (!d.live) { draw(); if (e.type === 'pointerup' && d.k && Math.hypot(d.x - d.s[0], d.y - d.s[1]) <= 8) card(d.k); return; }
  const el = el_(d.k); el.classList.remove('dr'); void el.offsetWidth; const o = e.type === 'pointerup' && over(d.x, d.y - d.up); if (o) tryOn(d.k, o); draw(); };
sc.addEventListener('pointerup', end); sc.addEventListener('pointercancel', end);
sc.addEventListener('wheel', e => { if (room()) { e.preventDefault(); roll(top_ + e.deltaY); } }, { passive: false });
function card(k) { const q = K[k], s = $('#sheet'), i = on.includes(k); s.hidden = false; s.innerHTML = `<div class="card ${q.t}"><button class="x" aria-label="Close">×</button><img src="cards/${art(k)}.webp" alt=""><h2>${q.n}</h2><p class="w">Works on ${q.t === 'toss' ? 'your' : 'their'} toss. Costs ${q.c} charge.</p><p>${q.d}</p><button class="go" ${i || !q.l ? 'disabled' : ''}>${!q.l ? `Unlocks at player level ${q.at}` : i ? 'On your cooler' : 'Put it on the cooler'}</button></div>`; s.onclick = e => { if (e.target.closest('.go') && !e.target.closest('.go').disabled) { s.hidden = true; arm = k; draw(); } else if (e.target === s || e.target.closest('.x')) s.hidden = true; }; }
$('#pick').onclick = e => { const b = e.target.closest('[data-v]'); if (b) { v = b.dataset.v; history.replaceState(0, '', '#' + v); arm = null; build(); } };
const se = /se/.test(location.search); if (se) document.body.classList.add('se');
const fit = () => { const z = Math.min(innerWidth / 390, (innerHeight - 52) / (se ? 694 : 844)); $('#fit').style.transform = `scale(${z}) translateX(-195px)`; }; addEventListener('resize', fit); fit(); build(); $('#tabs').innerHTML = '<img src="cards/fireball.webp" alt="">';
window.T = { get top() { return top_; }, roll, get on() { return on; }, set on(a) { on = a; draw(); }, legal };
