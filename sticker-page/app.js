// The stickers page, three ways. Everything is placed in points inside the 390 x 640 scene.
const K = {
  fireball: { n: 'Fireball', t: 'toss', c: 4, l: 6, p: .34, e: 'silver', d: 'Comes off the table twice as fast.' }, pots: { n: 'Pots', t: 'toss', c: 5, l: 3, p: 1, e: 'blue', d: 'Their cups turn into big kitchen pots.' },
  drop: { n: 'Drop shot', t: 'toss', c: 3, l: 2, p: .4, d: 'Lands soft and dribbles off the closest edge.' }, zigzag: { n: 'Zigzag', t: 'toss', c: 4, l: 1, p: .4, d: 'Swerves side to side after the bounce.' }, ghost: { n: 'Ghost die', t: 'toss', c: 3, l: 0, at: 6, d: 'Disappears at the top and comes back after the bounce.' },
  slowmo: { n: 'Slow-mo', t: 'def', c: 4, l: 4, p: .22, e: 'blue', d: 'Time slows down when the die bounces.' }, hands: { n: 'Foam hands', t: 'def', c: 4, l: 8, p: 0, e: 'holo', d: 'Giant foam fingers that catch from further away.' },
  dive: { n: 'Super dive', t: 'def', c: 3, l: 5, p: .55, e: 'silver', d: 'Dive twice as far, with a surer grab.' }, tramp: { n: 'Trampoline', t: 'def', c: 3, l: 7, p: .43, e: 'gold', d: 'The first drop bounces back up for a second try.' }, lids: { n: 'Lids', t: 'def', c: 5, l: 0, at: 7, d: 'Covers your cups, so nothing can sink.' } };
// xs: middle of each column. y: top of the first row. r: row height. s: art size. The cooler: lid words at ly, stickers at cy
const V = {
  fridge: { n: 'Cooler on the fridge', dw: 226, wx: [[8, 172], [210, 172]], xs: [[53, 138], [252, 337]], y: 260, r: 115, s: 78, ly: 64, cy: 96, cs: 82 },
  van: { n: 'Back of a van', dw: 33, wx: [[38, 144], [208, 144]], xs: [[67, 148], [241, 322]], y: 78, r: 119, s: 76, ly: 474, cy: 508, cs: 86 } };
const $ = q => document.querySelector(q), sc = $('#scene'), PIP = { 3: [[6, 6], [12, 12], [18, 18]], 4: [[6.5, 6.5], [17.5, 6.5], [6.5, 17.5], [17.5, 17.5]], 5: [[6, 6], [18, 6], [12, 12], [6, 18], [18, 18]] };
const cost = n => `<svg class="c" viewBox="0 0 24 24"><rect x=".7" y=".7" width="22.6" height="22.6" rx="5.5" fill="#fffdf6" stroke="#141c33" stroke-width="1.6"/>${PIP[n].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="2.7" fill="#141c33"/>`).join('')}</svg>`;
let v = V[location.hash.slice(1)] ? location.hash.slice(1) : 'fridge', on = ['fireball', 'pots', 'slowmo'], drag = null, arm = null, say = 0;
const LANE = { toss: ['fireball', 'pots', 'drop', 'zigzag', 'ghost'], def: ['slowmo', 'hands', 'dive', 'tramp', 'lids'] }, CX = [90, 195, 300];
const home = k => { const o = V[v], t = K[k].t, i = LANE[t].indexOf(k), side = t === 'toss' ? 0 : 1; const col = i % 2; return [o.xs[side][col], o.y + Math.floor(i / 2) * o.r + o.s / 2]; };
const slot = i => [CX[i], V[v].cy + V[v].cs / 2];
// which stickers on the cooler this one may replace: never the last of the other type
const legal = k => on.filter(o => { const s = on.map(q => q === o ? k : q).map(q => K[q].t); return s.includes('toss') && s.includes('def'); });
// toss on the left, defense on the right, whichever is second of its type in the middle
const sort = a => { const T = a.filter(k => K[k].t === 'toss'), D = a.filter(k => K[k].t === 'def'); return T.length > 1 ? [...T, ...D] : [...T, ...D]; };
const swap = (k, o) => { on = sort(on.map(q => q === o ? k : q)); localStorage.stk1 = 1; };
function build() {
  const o = V[v]; sc.className = v; sc.style.backgroundImage = `url(img/${v}.jpg)`;
  sc.innerHTML = ['Toss', 'Defense'].map((w, i) => v === 'fridge' ? '' : `<div class="dw" style="left:${o.wx[i][0]}px;width:${o.wx[i][1]}px;top:${o.dw}px">${w}</div>`).join('')
    + Object.keys(K).map(k => { const [x, y] = home(k), s = o.s, m = `--m:url(cards/${k}.webp)`, q = K[k]; return `<div class="hm" style="left:${x - s / 2}px;top:${y - s / 2}px;width:${s}px;height:${s}px;${m}" data-h="${k}">${q.l ? '<div class="ptch"></div>' : ''}</div><div class="lb" data-l="${k}" style="left:${x - 46}px;width:92px;top:${y + s / 2 + 3}px">${q.n}${q.l ? q.l < 8 ? `<i><u style="width:${q.p * 100}%"></u></i>` : '' : `<small>At level ${q.at}</small>`}</div>
    <div class="st ${q.e ? 'w' : ''} ${q.l ? '' : 'lk'} ${q.p === 1 ? 'up' : ''}" data-k="${k}" style="width:${s}px;height:${s}px;${m}">${q.l ? `<img class="a" src="cards/${k}${q.e ? '-' + q.e : ''}.webp" alt="${q.n}" draggable="false"><b class="n">${q.l}</b>` : '<div class="ptch"></div>'}</div>`; }).join('')
    + `<div class="lid" style="left:38px;width:314px;top:${o.ly - 10}px;height:26px"></div>` + [0, 1, 2].map(i => `<div class="cn" data-c="${i}" style="left:${CX[i] - 55}px;width:110px;top:${o.cy + o.cs + 3}px"></div>`).join('');
  $('#pick').innerHTML = Object.keys(V).map((k, i) => `<button data-v="${k}" aria-pressed="${k === v}">${i + 1}. ${V[k].n}</button>`).join(''); draw(); }
const at = (e, [x, y], z = 1) => { const s = V[v].s; e.style.transform = `translate(${x - s / 2}px,${y - s / 2}px) scale(${z})`; };
function draw() { const o = V[v], act = drag?.k || arm, L = act ? legal(act) : [];
  document.querySelectorAll('.st').forEach(e => { const k = e.dataset.k, i = on.indexOf(k); if (drag?.k === k && drag.live) return; e.classList.toggle('on', i >= 0); e.classList.toggle('ok', i >= 0 && !!act && L.includes(k)); e.classList.toggle('no', i >= 0 && !!act && !L.includes(k)); e.classList.toggle('hit', drag?.o === k); i < 0 ? at(e, home(k)) : at(e, slot(i), o.cs / o.s); });
  document.querySelectorAll('.lb').forEach(e => { const k = e.dataset.l; e.classList.toggle('q', !K[k].l || on.includes(k)); e.classList.toggle('up', K[k].p === 1); });
  document.querySelectorAll('.cn').forEach((e, i) => { const k = on[i]; e.innerHTML = cost(K[k].c) + K[k].n; e.classList.toggle('no', !!act && !L.includes(k)); });
  const bad = drag?.bad, w = bad ? full(drag.k) : say, l = $('.lid'); l.className = 'lid' + (w ? ` msg ${K[on[0]].t !== K[on[1]].t ? 'rt' : ''}` : ''); l.innerHTML = w ? `<span>${w}</span>` : '<span>Toss</span><span>Either</span><span>Defense</span>'; }
const full = k => `Only 2 ${K[k].t === 'toss' ? 'toss' : 'defense'} stickers fit`;
const tell = t => { say = t; draw(); clearTimeout(tell.t); tell.t = setTimeout(() => { say = 0; draw(); }, 2200); };
const shake = k => { const e = $(`.st[data-k=${k}]`); e.classList.remove('shk'); void e.offsetWidth; e.classList.add('shk'); setTimeout(() => e.classList.remove('shk'), 450); };
const pt = e => { const r = sc.getBoundingClientRect(), z = r.width / 390; return [(e.clientX - r.left) / z, (e.clientY - r.top) / z]; };
const over = (x, y) => { const o = V[v]; if (y < o.ly - 24 || y > o.cy + o.cs + 34) return null; return on[x < 142 ? 0 : x < 248 ? 1 : 2]; };
const tryOn = (k, o) => { if (legal(k).includes(o)) { swap(k, o); navigator.vibrate?.(12); return true; } tell(full(k)); setTimeout(() => shake(o)); return false; };
sc.addEventListener('pointerdown', e => { const s = e.target.closest('.st,.hm'), k = s?.dataset.k || s?.dataset.h; if (arm) { const [x, y] = pt(e), o = over(x, y), a = arm; if (o) { arm = null; if (!tryOn(a, o)) arm = null; } else arm = null; return draw(); } if (!k) return; drag = { k, s: pt(e), id: e.pointerId, live: false, o: null, up: e.pointerType === 'touch' ? 30 : 0 }; sc.setPointerCapture(e.pointerId); });
sc.addEventListener('pointermove', e => { if (!drag || e.pointerId !== drag.id) return; const [x, y] = pt(e), k = drag.k; if (!drag.live) { if (Math.hypot(x - drag.s[0], y - drag.s[1]) < 8 || !K[k].l || on.includes(k)) return; drag.live = true; $(`.st[data-k=${k}]`).classList.add('dr'); navigator.vibrate?.(8); }
  at($(`.st[data-k=${k}]`), [x, y - drag.up]); const o = over(x, y - drag.up); drag.o = o && legal(k).includes(o) ? o : null; drag.bad = !!o && !drag.o; draw(); });
const end = e => { if (!drag) return; const d = drag; drag = null; const el = $(`.st[data-k=${d.k}]`); if (!d.live) { draw(); if (e.type === 'pointerup') card(d.k); return; } el.classList.remove('dr'); el.classList.add('fly'); setTimeout(() => el.classList.remove('fly'), 350); void el.offsetWidth; const [x, y] = pt(e), o = e.type === 'pointerup' && over(x, y - d.up); if (o) tryOn(d.k, o); draw(); };
sc.addEventListener('pointerup', end); sc.addEventListener('pointercancel', end);
function card(k) { const q = K[k], s = $('#sheet'), i = on.includes(k); s.hidden = false; s.innerHTML = `<div class="card ${q.t}"><button class="x" aria-label="Close">×</button><img src="cards/${k}.webp" alt=""><h2>${q.n}</h2><p class="w">Works on ${q.t === 'toss' ? 'your' : 'their'} toss. Costs ${q.c} charge.</p><p>${q.d}</p><button class="go" ${i || !q.l ? 'disabled' : ''}>${!q.l ? `Unlocks at player level ${q.at}` : i ? 'On your cooler' : 'Put it on the cooler'}</button></div>`; s.onclick = e => { if (e.target.closest('.go') && !e.target.closest('.go').disabled) { s.hidden = true; arm = k; draw(); } else if (e.target === s || e.target.closest('.x')) s.hidden = true; }; }
$('#pick').onclick = e => { const b = e.target.closest('[data-v]'); if (b) { v = b.dataset.v; history.replaceState(0, '', '#' + v); arm = null; build(); } };
const se = /se/.test(location.search); if (se) document.body.classList.add('se');
const fit = () => { const z = Math.min(innerWidth / 390, (innerHeight - 52) / (se ? 694 : 844)); $('#fit').style.transform = `scale(${z}) translateX(-195px)`; }; addEventListener('resize', fit); fit(); build(); $('#tabs').innerHTML = '<img src="cards/fireball.webp" alt="">';
window.T = { get on() { return on; }, set on(a) { on = a; draw(); }, legal };
