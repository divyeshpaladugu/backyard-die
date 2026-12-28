{
const $ = s => document.querySelector(s), app = $('#app'), pages = $('#pages'), over = $('#over'), sheet = $('#sheet');
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`), num = n => n.toLocaleString('en-US');
const raw = (n, c = '', s = '') => `<img class="${c}" src="it/${n}.webp" alt="" draggable="false"${s && ` style="${s}"`}>`;
// money pictures follow whatever is picked under Options
const cash = () => { const m = MONEY[me.opt.money]; return { coins: m[0], coin: m[1] || me.opt.coin, gold: m[2], goldPic: m[3] }; };
const PILE = [[[25, 12, 50]], [[8, 30, 42], [50, 32, 42], [29, 4, 42]], [[2, 42, 36], [32, 46, 36], [62, 42, 36], [17, 17, 36], [47, 17, 36], [32, -7, 36]], [[-2, 50, 32], [23, 54, 32], [48, 54, 32], [73, 50, 32], [10, 28, 32], [36, 31, 32], [61, 28, 32], [23, 6, 32], [48, 6, 32], [36, -15, 32]]];
const pile = (n, k, c) => `<span class="pile ${c}">${PILE[k].map(([x, y, w], i) => raw(n + '-s', '', `left:${x}%;top:${y}%;width:${w}%;height:${w * 1.5}%;transform:rotate(${(i * 37) % 25 - 12}deg)`)).join('')}</span>`;
const it = (n, c = '') => { const m = cash(); return n === 'coin' ? raw(m.coin, c) : n === 'gold' ? raw(m.goldPic, c) : n === 'coins' ? pile(m.coin, 2, c) : /^pack\d/.test(n) ? pile(m.goldPic, n[4] - 1, c) : raw(CARDS[n] ? 'c-' + n : n, c); };
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const CUP = '<svg class="tro" viewBox="0 0 24 24" aria-label="trophies"><path d="M6 2h12v3h4c0 5-2 7-5 7.500-1 2-2 2.500-3.500 3V19H17v3H7v-3h3.500v-3.500C9 15 8 14.500 7 12.500 4 12 2 10 2 5h4z"/></svg>';
const GEAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 1h4l.6 3 2 .9L19.200 3.200 22 6l-1.700 2.500.8 2 2.900.500v4l-3 .6-.8 2L22 20l-2.800 2.800-2.600-1.700-2 .8L14 25h-4l-.6-3-2-.9-2.500 1.700L2 20l1.700-2.500-.8-2L0 15v-4l3-.6.8-2L2 6l2.800-2.800 2.600 1.700 2-.9zM12 9a4 4 0 100 8 4 4 0 000-8z" transform="translate(0 -1) scale(.96)"/></svg>';
const CHAT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3h20v14H11l-5 5v-5H2z"/></svg>';

// what you own and wear; kept on this phone only
const KEY = 'die-menus-2';
const FRESH = () => ({ opt: { play: 'a', money: 0, coin: 'coin_five', hud: 1, shop: 't_stall' }, name: 'Your name', ban: 'picnic', die: 'white', coins: 2340, gold: 85, tro: 246, lvl: 6, day: 0, mode: 'Ranked', toss: 'fireball', def: 'slowmo', cards: Object.fromEntries(Object.entries(CARDS).map(([k, c]) => [k, [c.lv, c.have || 0]])),
  own: {}, team: [{ guy: 'mullet', outfit: 'classic', hat: '', shades: '' }, { guy: 'bearded', outfit: 'luau', hat: '', shades: '' }], set: { Music: 1, 'Sound effects': 1, Vibration: 1, 'Left-handed': 0 } });
let me = FRESH(); try { const s = JSON.parse(localStorage.getItem(KEY)); if (s && s.team) me = { ...me, ...s, opt: { ...me.opt, ...s.opt } }; } catch (e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(me)); } catch (e) {} };
const them = { name: 'Tuck', ban: 'chair', tro: 301, lvl: 7, toss: 'pots', def: 'hands', team: [{ guy: 'backwards-hat', outfit: 'tiedye', hat: '', shades: '' }, { guy: 'blond', outfit: 'rugby', hat: 'cowboy', shades: '' }] };
let page = 1, seg = 'Guys', chip = 'Guy', who = 0, tryOn = null, spin = 0, scene = null;

const KIND = { Outfit: ['outfit', OUTFITS], Hat: ['hat', HATS], Glasses: ['shades', SHADES], Banner: ['ban', BANNERS], Dice: ['die', DICE] };
const has = (k, id) => KIND[k][1][id].own || me.own[k + id];
const price = x => x.gold ? it('gold') + num(x.gold) : it('coin') + num(x.coins);
const pic = (k, id) => k === 'Outfit' ? it(me.team[who].guy + '-' + id, 'p') : k === 'Hat' ? it(id ? 'hat-' + id : 'face-' + me.team[who].guy, 'p') : k === 'Glasses' ? it(id ? 'shades-' + id : 'face-' + me.team[who].guy, 'p') : k === 'Dice' ? it('die-' + id, 'p') : ban({ name: me.name, ban: id });
const pat = id => { const b = BANNERS[id]; return `--p:${esc(b.p)};--ps:${b.s || 'auto'}`; };
const ban = (p, o = {}) => `<span class="ban ${o.c || ''}" style="${pat(p.ban)}">${o.lvl ? `<em class="lvl" style="font-style:normal">${p.lvl}</em>` : ''}<span class="np"><b>${esc(p.name)}</b>${o.tro ? `<small>${CUP} ${num(p.tro)}</small>` : ''}</span></span>`;
const card = (k, o = {}) => { const c = CARDS[k], lv = o.lv ?? me.cards[k][0], t = o.tag || 'button'; return `<${t} class="card ${lv >= 8 ? 'b8' : lv >= 4 ? 'b4' : ''} ${lv ? '' : 'lock'} ${o.c || ''}" style="--k:${c.slot === 'toss' ? T : D}" ${o.a || ''}><span class="im">${it(k)}</span>${o.nolv || !lv ? '' : `<em title="Level ${lv}">${lv}</em>`}<b${c.n.length > 11 ? ' class="l"' : ''}>${c.n}</b></${t}>`; };
const arenaOf = t => ARENAS.filter(a => t >= a.at).pop();
const toast = t => { const e = $('#toast'); e.textContent = t; e.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => e.classList.remove('on'), 2200); };

/* ---------- screens ---------- */
function top_() { $('#top').innerHTML = `<button class="me" data-go="banner" aria-label="Your banner and name">${ban(me, { lvl: 1, tro: 1, c: 'lv' })}</button><button class="money" data-go="coins" aria-label="${num(me.coins)} ${cash().coins}">${it('coin')}${num(me.coins)}</button><button class="money" data-go="gold" aria-label="${num(me.gold)} ${cash().gold}">${it('gold')}${num(me.gold)}</button><button class="gear" data-do="settings" aria-label="Settings">${GEAR}</button>`; }
function tabs() { $('#opt').className = page === 1 && me.opt.play === 'b' ? 'low' : ''; $('#tabs').innerHTML = [['Shop', me.opt.shop], ['Play', 't_cupdie'], ['Locker', 't_shirt']].map(([n, i], k) => `<button data-tab="${k}" aria-current="${k === page}">${it(i)}<span>${n}</span></button>`).join(''); }
function play() { const a = arenaOf(me.tro), nx = ARENAS[ARENAS.indexOf(a) + 1], v = me.opt.play, P = $('#p-play'), sub = { Ranked: 'Ranked 1v1, to 11', Arcade: 'No trophies at stake', Plain: 'Real die, no cards', Friends: 'With a code' }[me.mode];
  const bar = `<span class="bar">${nx ? `<i style="width:${(me.tro - a.at) / (nx.at - a.at) * 100}%"></i><span>${num(me.tro)} / ${num(nx.at)} to ${nx.n}</span>` : `<i style="right:0"></i><span>${num(me.tro)}</span>`}</span>`;
  const toss = card(me.toss, { a: 'data-go="cards" aria-label="Toss card, tap to change"' }), def = card(me.def, { a: 'data-go="cards" aria-label="Defense card, tap to change"' }), sign = `<button class="arena tape" data-do="arenas"><h1>${a.n}</h1>${bar}</button>`, stage = '<div class="stage" id="s-play" data-go="guys"></div>';
  const mode = `<div class="mode" role="group" aria-label="Kind of match">${['Ranked', 'Arcade', 'Plain', 'Friends'].map(m => `<button data-mode="${m}" aria-pressed="${m === me.mode}">${m}</button>`).join('')}</div>`, cup = c => `<button class="cup ${c}" data-do="find"><span>Play</span><small>${sub}</small></button>`;
  const snap = (x, s) => `<div class="snap" style="${s}"><img src="${x.img}" alt=""><b>${x.n}</b></div>`;
  P.className = 'page v-' + v;
  $('#pp').className = 'plate' + (v === 'c' || v === 'd' ? ' paint' + (v === 'd' ? ' r' : '') : '');
  $('#pp').innerHTML = v === 'c' ? (nx ? snap(nx, 'right:-34%;width:84%;top:calc(80px + var(--st));height:27%;transform:rotate(5deg)') : '') + snap(a, 'left:5%;width:84%;top:calc(76px + var(--st));height:29%;transform:rotate(-2deg)') : v === 'd' ? '<div class="shout">Play</div>' : `<img src="img/yard.jpg" alt=""${v === 'b' ? ' style="transform:scale(1.5);transform-origin:50% 38%"' : ''}>`;
  P.innerHTML = v === 'b' ? `${sign}<div class="two">${toss}${def}</div>${stage}<div class="dock paint">${cup('wide')}${mode}</div>`
    : v === 'c' ? `<button data-do="arenas" aria-label="See every place you can reach" style="position:absolute;inset:calc(64px + var(--st)) 0 auto;height:27%;width:100%"></button>${stage}<div class="dock"><button class="prog" data-do="arenas" style="display:block;width:100%">${bar}</button><div class="go">${toss}${cup('')}${def}</div>${mode}</div>`
    : v === 'd' ? `${stage}<button class="tap" data-do="find" aria-label="Play, ${sub}"></button><div class="dock"><div class="go">${toss}<button class="where tape" data-do="arenas"><h1>${a.n}</h1>${bar}</button>${def}</div>${mode}</div>`
    : `${sign}${stage}<div class="dock paint"><div class="go">${toss}${cup('')}${def}</div>${mode}</div>`; }
const tile = (k, id) => { const x = KIND[k][1][id], f = KIND[k][0], worn = k === 'Banner' || k === 'Dice' ? me[f] : me.team[who][f], sel = tryOn && tryOn.k === k ? tryOn.id === id : worn === id;
  return `<button class="tile" data-item="${k}|${id}" aria-pressed="${sel}">${pic(k, id)}${x.n}<span class="pr ${worn === id ? 'on' : has(k, id) ? 'have' : ''}">${worn === id ? 'On' : has(k, id) ? 'Yours' : price(x)}</span></button>`; };
let at = ''; function locker() { const P = $('#p-locker'), keep = at === seg + chip ? P.querySelector('.scroll')?.scrollTop || 0 : 0; at = seg + chip; let b = '', tall = seg !== 'Guys';
  if (seg === 'Guys') { const mine = me.team[who];
    b = `<div class="scroll"><div class="grid">` +
      (chip === 'Guy' ? Object.keys(GUYS).map(g => `<button class="tile" data-guy="${g}" aria-pressed="${mine.guy === g}">${it('face-' + g, 'p')}${GUYS[g]}<span class="pr ${mine.guy === g ? 'on' : 'have'}">${mine.guy === g ? 'On' : me.team[1 - who].guy === g ? 'Swap' : 'Yours'}</span></button>`).join('')
        : Object.keys(KIND[chip][1]).filter(id => !(chip === 'Glasses' && id && mine.guy === 'backwards-hat')).map(id => tile(chip, id)).join('')) + `</div>${chip === 'Glasses' && mine.guy === 'backwards-hat' ? '<p class="note">Shades never takes his off.</p>' : ''}</div>`; }
  if (seg === 'Cards') { const s = (t, h) => `<h2 class="t">${h}<small>Bring one</small></h2><div class="grid four">${Object.keys(CARDS).filter(k => CARDS[k].slot === t).map(k => { const c = CARDS[k], [lv, have] = me.cards[k], need = NEED[lv + 1]; return `<div>${card(k, { a: `data-card="${k}"` })}<span class="st ${me[t] === k || (lv && have >= need) ? 'a' : ''}">${!lv ? 'Level ' + c.at : me[t] === k ? 'Bringing' : have >= need ? 'Upgrade' : have + '/' + need}</span></div>`; }).join('')}</div>`;
    b = `<div class="scroll"><div class="pair">${['toss', 'def'].map(t => `<div>${card(me[t], { a: `data-card="${me[t]}"` })}${t === 'toss' ? 'On your toss' : 'On defense'}</div>`).join('')}</div>${s('toss', 'Toss cards')}${s('def', 'Defense cards')}<p class="note">In ranked, everyone’s cards count as the same level. Copies only come from playing.</p></div>`; }
  if (seg === 'Banner') b = `<div class="scroll"><div style="display:grid;gap:10px">${ban({ ...me, ban: tryOn?.k === 'Banner' ? tryOn.id : me.ban }, { tro: 1, c: 'xl' })}<label style="font-size:16px">Name<input class="nm" id="nm" maxlength="12" autocomplete="off" value="${esc(me.name)}"></label></div><h2 class="t">Banners</h2><div class="grid two">${Object.keys(BANNERS).map(id => tile('Banner', id)).join('')}</div></div>`;
  if (seg === 'Dice') b = `<div class="scroll">${it('die-' + (tryOn?.k === 'Dice' ? tryOn.id : me.die), 'show')}<div class="grid">${Object.keys(DICE).map(id => tile('Dice', id)).join('')}</div><p class="note">Every die is the same size and just as easy to see in the air.</p></div>`;
  let bar = ''; if (tryOn) { const x = KIND[tryOn.k][1][tryOn.id]; bar = `<div class="buy"><div>${x.n}<small>${tryOn.k === 'Banner' || tryOn.k === 'Dice' ? 'Not yours yet' : 'Trying it on'}${x.gold ? `, $${(x.gold / 100 - .01).toFixed(2)}` : ''}</small></div><button class="btn gold" data-do="buy">${price(x)}</button></div>`; }
  P.innerHTML = `${seg === 'Guys' ? `<div class="stage" id="s-locker"><div class="names">${me.team.map((g, i) => `<button data-who="${i}" aria-pressed="${i === who}"><span>${GUYS[g.guy]}</span></button>`).join('')}</div></div>` : ''}<div class="panel paint ${tall ? 'tall' : ''}"><div class="seg" role="group" aria-label="Locker sections">${['Guy', 'Outfit', 'Hat', 'Glasses'].map(c => `<button data-chip="${c}" aria-pressed="${seg === 'Guys' && c === chip}">${c}</button>`).join('')}${['Cards', 'Banner', 'Dice'].map(s => `<button data-seg="${s}" aria-pressed="${s === seg}">${s}</button>`).join('')}</div>${b}${bar}</div>`;
  P.querySelector('.scroll').scrollTop = keep; }
function shop() { const P = $('#p-shop'), keep = P.querySelector('.scroll')?.scrollTop || 0, sh = (k, id) => { const x = KIND[k][1][id]; return `<button class="tile" data-shop="${k}|${id}">${k === 'Outfit' ? it('blond-' + id, 'p') : pic(k, id)}${x.n}<span class="pr ${has(k, id) ? 'have' : ''}">${has(k, id) ? 'Yours' : price(x)}</span></button>`; };
  P.innerHTML = `<div class="hd"></div><div class="scroll"><h2 class="t">Yard sale<small>New stuff in 11 h</small></h2>
  <button class="feat" data-shop="Outfit|tiedye"><span class="ph">${it('feature', 'g')}<p class="tape">Fits all your guys</p></span><h2>Tie-dye outfit</h2><span class="pr">${has('Outfit', 'tiedye') ? 'Yours' : it('gold') + '500'}</span></button>
  <div class="grid">${sh('Hat', 'cowboy')}${sh('Dice', 'melon')}${sh('Outfit', 'rugby')}${sh('Hat', 'straw')}${sh('Dice', 'wood')}${sh('Glasses', 'wrap')}</div>
  <h2 class="t">Banners</h2><div class="grid two">${['sunset', 'lights', 'luau', 'race'].map(b => sh('Banner', b)).join('')}</div>
  <h2 class="t" id="gold">${cash().gold}</h2><div class="grid two">${PACKS.map(([n, p, i], k) => `<button class="tile" data-pack="${k}">${it(i, 'p')}<span class="n">${num(n)}</span><span class="cash">${p}</span></button>`).join('')}</div>
  <p class="note">Win your first match each day for 5 free, and play 20 in a week for 25 more.</p>
  <h2 class="t" id="coins">${cash().coins}</h2><div class="grid two">${SW.map(([g, c], k) => `<button class="tile" data-swap="${k}">${it('coins', 'p')}<span class="n">${num(c)}</span><span class="pr">${it('gold')}${g}</span></button>`).join('')}</div></div>`;
  P.querySelector('.scroll').scrollTop = keep; }
// long names shrink until they fit their banner
const fit = () => document.querySelectorAll('.ban b').forEach(b => { if (b.dataset.f || !b.offsetParent) return; b.dataset.f = 1; let z = parseFloat(getComputedStyle(b).fontSize); while (b.scrollWidth > b.clientWidth && z > 8) b.style.fontSize = (z -= .5) + 'px'; });
new MutationObserver(fit).observe(app, { childList: true, subtree: true }); document.fonts?.ready.then(() => { document.querySelectorAll('.ban b').forEach(b => { delete b.dataset.f; }); fit(); });
const all = () => { top_(); tabs(); play(); locker(); shop(); wake(); };

/* ---------- moving between screens ---------- */
const go = (i, smooth = true) => pages.scrollTo({ left: i * pages.clientWidth, behavior: smooth && !calm.matches ? 'smooth' : 'instant' });
const onScroll = () => { const x = pages.scrollLeft, w = pages.clientWidth || 1; $('#plates').style.transform = `translateX(${-(x - 0) + 0}px)`; const p = Math.round(x / w); if (p !== page) { page = p; tabs(); if (tryOn) { tryOn = null; locker(); } } wake(); };
pages.addEventListener('scroll', onScroll, { passive: true });
const plates = document.querySelectorAll('.plate'); plates.forEach((p, i) => { p.style.left = i * 100 + '%'; p.style.right = -i * 100 + '%'; });

/* ---------- 3D guys ---------- */
$('#gl').append(Guys.el); let W = 0, H = 0, raf = 0, until = 0, last = 0;
const size = () => { const p = page; W = app.clientWidth; H = app.clientHeight; Guys.size(W, H); go(p, false); onScroll(); };
const pair = (t, o) => t.map((g, i) => ({ ...g, ...o[i] }));
const looks = () => me.team.map((g, i) => tryOn && i === who && ['Outfit', 'Hat', 'Glasses'].includes(tryOn.k) ? { ...g, [KIND[tryOn.k][0]]: tryOn.id } : g);
function views() { const R = app.getBoundingClientRect(), box = id => { const r = $(id)?.getBoundingClientRect(); return r && r.right > R.left && r.left < R.right ? { left: r.left - R.left, top: r.top - R.top, width: r.width, height: r.height } : null; }, v = [], add = (id, b, o) => b && v.push({ id, box: b, ...o });
  if (scene === 'vs') { add('t', box('#s-them'), { y: 3.55, h: 4.7, crew: pair(them.team, [{ x: -.35, turn: .3 }, { x: 1.75, turn: -.15, z: -.4 }]) }); add('m', box('#s-me'), { y: 3.0, h: 5, crew: pair(me.team, [{ x: -1.75, turn: .2 }, { x: .4, turn: -.25, z: -.4 }]) }); }
  else if (scene === 'end') add('e', box('#s-end'), { y: 2.75, h: 6.4, w: 5.4, crew: pair(me.team, [{ x: -1.3, turn: .25 }, { x: 1.3, turn: -.25 }]) });
  else if (!scene) { { const near = me.opt.play === 'b'; add('p', box('#s-play'), { ...(near ? { y: 3.95, h: 4.3 } : { y: 2.7, h: 6.2, w: 5.2 }), crew: pair(me.team, near ? [{ x: -1.2, turn: .3 }, { x: 1.15, turn: -.3, z: -.5 }] : [{ x: -1.35, turn: .22 }, { x: 1.35, turn: -.22 }]) }); }
    add('l', box('#s-locker'), { y: 2.45, h: 7.2, crew: looks().map((g, i) => ({ ...g, x: i === who ? 0 : (who ? -1 : 1) * 2.15, z: i === who ? 1 : -2.6, turn: i === who ? spin : (who ? .3 : -.3) })) }); }
  return v; }
const frame = t => { raf = 0; if (document.hidden) return; if (t - last > 30 || t < last) { last = t; Guys.draw(views(), H, calm.matches ? 0 : t / 1000); } const live = (!scene && page > 0) || scene === 'vs' || scene === 'end'; if ((live && !calm.matches && sheet.hidden) || t < until) raf = requestAnimationFrame(frame); };
const wake = () => { until = performance.now() + 250; if (!raf) raf = requestAnimationFrame(frame); };
Guys.onload = wake; document.addEventListener('visibilitychange', wake); addEventListener('resize', size);
let drag = null; pages.addEventListener('pointerdown', e => { if (e.target.closest('#s-locker') && !e.target.closest('button')) { drag = { x: e.clientX, s: spin }; e.target.setPointerCapture(e.pointerId); } });
pages.addEventListener('pointermove', e => { if (drag) { spin = drag.s + (e.clientX - drag.x) * .014; wake(); } }); for (const n of ['pointerup', 'pointercancel']) pages.addEventListener(n, () => drag = null);

/* ---------- sheets ---------- */
let back = null; const open = (h, t) => { back = back || document.activeElement; sheet.innerHTML = `<div class="sh" role="dialog" aria-modal="true" aria-label="${esc(t)}"><h2>${esc(t)}</h2><button class="x" data-do="close" aria-label="Close">×</button>${h}</div>`; sheet.hidden = false; sheet.querySelector('.x').focus({ preventScroll: true }); };
const close = () => { sheet.hidden = true; sheet.innerHTML = ''; back?.isConnected && back.focus({ preventScroll: true }); back = null; wake(); };
const cardSheet = k => { const c = CARDS[k], [lv, have] = me.cards[k], need = NEED[lv + 1], cost = COST[lv + 1], on = me[c.slot] === k;
  open(`<div class="cs">${card(k, { tag: 'div', c: 'big' })}<div><p>${c.d}</p><p>${c.a}</p>${lv && lv < 8 ? `<span class="bar"><i style="width:${Math.min(1, have / need) * 100}%"></i><span>${have} / ${need} copies</span></span>` : ''}</div></div>
  <div class="stack">${!lv ? `<button class="btn" disabled>Unlocks at player level ${c.at}</button>` : `${on ? '<button class="btn light" disabled>In your two cards</button>' : `<button class="btn" data-bring="${k}">Bring this as your ${c.slot === 'toss' ? 'toss' : 'defense'} card</button>`}${lv < 8 ? `<button class="btn gold" data-up="${k}" ${have < need ? 'disabled' : ''}>${have < need ? `${need - have} more copies to level ${lv + 1}` : `Upgrade to level ${lv + 1} ${it('coin')}${num(cost)}`}</button>` : ''}`}</div>`, c.n); };
const settings = inM => open(Object.keys(me.set).map(k => `<div class="row"><span>${k}</span><button class="tog" role="switch" aria-label="${k}" aria-checked="${!!me.set[k]}" data-set="${k}"></button></div>`).join('') + `<div class="stack">${inM ? '<button class="btn dark" data-do="forfeit">Forfeit match</button><p class="note" style="margin:0;text-align:center">The match keeps going while this is open.</p>' : '<button class="btn light" data-do="fresh">Start the mock-up over</button>'}</div>`, 'Settings');
const short = (kind, n) => { const p = PACKS.findIndex(x => x[0] >= n), k = p < 0 ? 3 : p; open(kind === 'gold' ? `<p class="note">You need ${num(n)} more.</p><button class="btn gold" data-pack="${k}">${it('gold')}${num(PACKS[k][0])} for ${PACKS[k][1]}</button>` : `<p class="note">You need ${num(n)} more. A win pays 120.</p><button class="btn gold" data-go="coins">See ${cash().coins} in the shop</button>`, 'Not enough ' + (kind === 'gold' ? cash().gold : cash().coins)); };
const buy = (k, id) => { const x = KIND[k][1][id], c = x.gold ? 'gold' : 'coins', n = x.gold || x.coins; if (me[c] < n) return short(c, n - me[c]); me[c] -= n; me.own[k + id] = 1; wear_(k, id); tryOn = null; save(); close(); all(); toast(x.n + ' is yours, and it’s on'); };
const wear_ = (k, id) => { const f = KIND[k][0]; if (k === 'Banner' || k === 'Dice') me[f] = id; else me.team[who][f] = id; };

/* ---------- a match, start to finish ---------- */
let timers = []; const later = (f, t) => timers.push(setTimeout(f, t)), clear = () => { timers.forEach(clearTimeout); timers = []; };
const show = (s, h, bg = '') => { clear(); scene = s; over.hidden = false; over.style.backgroundImage = bg && `url(${bg})`; over.innerHTML = h; $('#gl').style.zIndex = s === 'vs' || s === 'end' ? 8 : ''; if (s === 'vs' || s === 'end') over.after($('#gl')); else $('#plates').after($('#gl')); $('#tabs').hidden = $('#top').hidden = $('#opt').hidden = true; pages.inert = true; wake(); };
const home = () => { clear(); scene = null; over.hidden = true; over.innerHTML = ''; $('#gl').style.zIndex = ''; $('#plates').after($('#gl')); $('#tabs').hidden = $('#top').hidden = $('#opt').hidden = false; pages.inert = false; all(); go(1, false); };
const cardsOn = () => me.mode !== 'Plain';
const find = () => { if (me.mode === 'Friends') return friends(); show('find', `<div class="dim"></div><div class="mid">${it('die-' + me.die, 'roll')}<h1>Finding a match</h1><p>${me.mode === 'Ranked' ? `Someone near ${num(me.tro)} trophies` : me.mode}</p><button class="btn light" data-do="home" style="max-width:200px;margin:auto">Cancel</button></div>`, 'img/yard.jpg'); later(versus, 1900); };
const friends = () => open(`<div class="stack"><button class="btn" data-do="host">Make a code</button><label style="font-size:15px">Or type theirs<input class="nm" id="code" maxlength="4" autocomplete="off" autocapitalize="characters" placeholder="ABCD" style="text-transform:uppercase"></label><button class="btn dark" data-do="join">Join</button></div><p class="note">Friend matches never move your trophies.</p>`, 'Play a friend');
const versus = () => { const two = p => cardsOn() ? `<div class="two">${card(p.toss, { tag: 'div', lv: p === me ? undefined : 4, nolv: me.mode === 'Ranked' })}${card(p.def, { tag: 'div', lv: p === me ? undefined : 3, nolv: me.mode === 'Ranked' })}</div>` : '';
  show('vs', `<button data-do="match" aria-label="Start the match" style="position:absolute;inset:0;width:100%;z-index:4"></button><div class="half b paint"><div class="stage" id="s-me"></div></div><div class="half a paint r"><div class="stage" id="s-them"></div></div>`);
  let f = $('#vsf'); f?.remove(); f = document.createElement('div'); f.id = 'vsf'; f.style.cssText = 'position:absolute;inset:0;z-index:9;pointer-events:none'; f.innerHTML = `<div class="half a" style="clip-path:none">${ban(them, { tro: me.mode === 'Ranked', c: 'xl flip' })}${two(them)}</div><div class="half b">${ban(me, { tro: me.mode === 'Ranked', c: 'xl' })}${two(me)}</div><div class="vs">vs</div>`; app.append(f); later(match, 4200); };
let M = null;
const match = () => { $('#vsf')?.remove(); M = { a: 6, b: 5, mine: true, plays: 2, rdy: true, chat: false }; hud(); };
// four ways to show the score, picked under Options
const scoreBar = (m, k) => { const A = m.mine ? 'go1' : '', B = m.mine ? '' : 'go1', nm = p => esc(p.name);
  return k == 2 ? `<div class="h2"><span class="nm2">${nm(me)}</span><div class="sc"><b class="d ${A}">${m.a}</b><b class="d ${B}">${m.b}</b></div><span class="nm2">${nm(them)}</span></div>`
    : k == 3 ? `<div class="h3">${[[me, m.a, A], [them, m.b, B]].map(([p, n, c]) => `<div class="${c}"><i style="${pat(p.ban)}"></i><span>${nm(p)}</span><b>${n}</b></div>`).join('')}</div>`
    : k == 4 ? `<div class="h4"><i style="${pat(me.ban)}"></i><span>${nm(me)}</span><b class="${A}">${m.a}</b><b class="${B}">${m.b}</b><span>${nm(them)}</span><i style="${pat(them.ban)}"></i></div>`
    : `<div class="h1">${ban(me)}<div class="sc"><b class="d ${A}">${m.a}</b><b class="d ${B}">${m.b}</b></div>${ban(them, { c: 'flip' })}</div>`; };
const hud = () => { const m = M; show('match', `<div class="hud k${me.opt.hud}" aria-label="Score, you ${m.a}, them ${m.b}">${scoreBar(m, me.opt.hud)}${cardsOn() && m.mine ? `<div class="pips" aria-label="${m.plays} of 3 plays toward a card">${[0, 1, 2].map(i => `<i class="${i < m.plays ? 'f' : ''}"></i>`).join('')}</div>` : ''}</div>
  <div class="side"><button class="ic" data-do="msettings" aria-label="Settings and forfeit">${GEAR}</button><button class="ic" data-do="chat" aria-label="Quick chat">${CHAT}</button></div>
  ${cardsOn() ? `<div class="pw">${card(me.toss, { nolv: 1, a: 'data-use="toss"', c: m.mine && m.rdy ? 'rdy' : 'off' })}${card(me.def, { nolv: 1, a: 'data-use="def"', c: !m.mine && m.rdy ? 'rdy' : 'off' })}</div>` : ''}
  <div class="joy" aria-hidden="true"></div><div class="tip tape">${m.mine ? 'Your toss' : 'Tuck is tossing'}</div>
  <div class="demo"><button class="btn light" data-do="next">${m.mine ? 'See their toss' : 'See your toss'}</button><button class="btn light" data-do="end">See the end</button><button class="btn gold" data-do="score">Score style</button></div>
  ${m.chat ? `<div class="lines">${['Nice toss', 'Lucky!', 'Nice catch', 'Too easy', 'So close', 'Butterfingers', 'Good game', 'Run it back'].map(l => `<button data-say="${l}">${l}</button>`).join('')}</div>` : ''}`, m.mine ? 'img/toss.jpg' : 'img/match.jpg'); };
const end = won => { const R = me.mode === 'Ranked', first = won && !me.day, dt = R ? won ? 31 : -Math.min(me.tro, 10) : 0, was = arenaOf(me.tro), co = won ? 120 : 80, cp = won ? 8 : 4;
  me.tro += dt; me.coins += co; if (first) { me.gold += 5; me.day = 1; } if (cardsOn()) for (const s of ['toss', 'def']) me.cards[me[s]][1] += cp / 4; if (cardsOn()) me.cards.hands[1] += cp / 2; const now = arenaOf(me.tro), up = now.at > was.at; save();
  show('end', `<div class="${won ? 'paint r' : 'paint'}" style="position:absolute;inset:0"></div><div class="res"><h1>${won ? 'You win' : 'You lose'}</h1><div class="stage" id="s-end"></div></div>`, 'img/yard.jpg');
  const g = document.createElement('div'); g.id = 'vsf'; g.style.cssText = 'position:absolute;inset:auto 14px calc(14px + var(--sb));z-index:9'; g.innerHTML = `<div class="got">${R ? `<div style="font:900 38px/1 var(--big)">${dt < 0 ? '−' : '+'}${Math.abs(dt)} trophies</div>${up ? `<div style="font-size:17px;margin-top:4px;color:var(--red)">You reached ${now.n}</div>` : ''}` : '<div style="font-size:16px">No trophies in this mode</div>'}<div class="line"><span>${it('coin')}+${co}</span>${cardsOn() ? `<span>+${cp} card copies</span>` : ''}${first ? `<span>${it('gold')}+5</span>` : ''}</div><div style="display:grid;grid-template-columns:1fr 1.5fr;gap:9px"><button class="btn dark" data-do="home">Home</button><button class="btn" data-do="again">Play again</button></div></div>`; app.append(g);
  $('#s-end').style.marginBottom = g.offsetHeight - 6 + 'px'; wake(); };

/* ---------- taps ---------- */
const options = () => { const o = me.opt, set = (k, v, h, l) => `<button data-opt="${k}|${v}" aria-pressed="${String(o[k]) === String(v)}">${h || ''}${l}</button>`;
  open(`<h3 style="margin-top:0">Play page</h3><div class="ops">${Object.entries(PLAYS).map(([k, n]) => set('play', k, '', n)).join('')}</div>
  <h3>The two currencies</h3><div class="ops w">${MONEY.map((m, i) => set('money', i, `<div>${raw(m[1] || o.coin)}${raw(m[3])}</div>`, `${m[0]} and ${m[2]}`)).join('')}</div>
  <h3>Yellow coin</h3><div class="ops">${Object.entries(COINS).map(([k, n]) => set('coin', k, raw(k), n)).join('')}</div>
  <h3>Shop tab</h3><div class="ops" style="grid-template-columns:repeat(3,1fr)">${Object.entries(SHOPS).map(([k, n]) => set('shop', k, raw(k), n)).join('')}</div>
  <h3>Score in a match</h3><div class="ops w">${Object.entries(HUDS).map(([k, n]) => set('hud', k, '', n)).join('')}</div>`, 'Options'); };
const DO = { options, score: () => { me.opt.hud = me.opt.hud % 4 + 1; save(); hud(); toast(HUDS[me.opt.hud]); }, settings: () => settings(false), msettings: () => settings(true), close, find, home: () => { $('#vsf')?.remove(); home(); }, again: () => { $('#vsf')?.remove(); find(); }, match, end: () => end(true), next: () => { M.mine = !M.mine; M.rdy = true; M.chat = false; hud(); }, chat: () => { M.chat = !M.chat; hud(); },
  forfeit: () => open('<p class="note">It counts as a loss.</p><div class="stack"><button class="btn" data-do="close">Keep playing</button><button class="btn dark" data-do="quit">Forfeit</button></div>', 'Forfeit?'), quit: () => { close(); end(false); },
  buy: () => buy(tryOn.k, tryOn.id), fresh: () => { me = FRESH(); tryOn = null; who = 0; save(); close(); all(); },
  host: () => open('<div style="font:900 74px/1 var(--big);letter-spacing:8px;text-align:center;padding:12px 0">QKTB</div><div class="stack"><button class="btn" data-do="fr">Your friend joined</button></div>', 'Your code'), fr: () => { close(); versus(); }, join: () => { if ($('#code').value.trim().length < 4) return toast('Codes have 4 letters'); close(); versus(); },
  arenas: () => open([...ARENAS].reverse().map(a => `<div class="ar" style="${me.tro < a.at ? 'filter:saturate(.35) brightness(.7)' : ''}"><img src="${a.img}" alt=""><div class="tape">${a.n}</div><span>${a === arenaOf(me.tro) ? 'You are here' : `${CUP} ${num(a.at)}`}</span></div>`).join('') + '<p class="note">Once you reach a place, you keep it. The scenery changes, never the table.</p>', 'The climb') };
const GO = { banner: () => { seg = 'Banner'; tryOn = null; locker(); go(2); }, cards: () => { seg = 'Cards'; tryOn = null; locker(); go(2); }, guys: () => { seg = 'Guys'; locker(); go(2); }, coins: () => jump('#coins'), gold: () => jump('#gold') };
const jump = id => { go(0); const s = $('#p-shop .scroll'); s.scrollTo({ top: $(id).offsetTop - 70, behavior: calm.matches ? 'instant' : 'smooth' }); };
app.addEventListener('click', e => { if (e.target === sheet) return close(); const b = e.target.closest('[data-do],[data-go],[data-tab],[data-mode],[data-seg],[data-chip],[data-who],[data-guy],[data-item],[data-shop],[data-card],[data-bring],[data-up],[data-pack],[data-swap],[data-set],[data-use],[data-say],[data-opt]'); if (!b || b.disabled) return; const d = b.dataset;
  if (d.opt) { const [k, v] = d.opt.split('|'), y = sheet.querySelector('.sh').scrollTop; me.opt[k] = isNaN(v) ? v : +v; save(); if (scene === 'match') hud(); else all(); options(); sheet.querySelector('.sh').scrollTop = y; sheet.querySelector(`[data-opt="${d.opt}"]`).focus({ preventScroll: true }); return; }
  if (d.go) { if (!sheet.hidden) close(); return GO[d.go](); } if (d.do) return DO[d.do]();
  if (d.tab) return go(+d.tab); if (d.mode) { me.mode = d.mode; save(); play(); return wake(); }
  if (d.seg) { seg = d.seg; tryOn = null; } else if (d.chip) { seg = 'Guys'; chip = d.chip; tryOn = null; } else if (d.who) { who = +d.who; tryOn = null; spin = 0; }
  else if (d.guy) { const o = me.team[1 - who]; if (o.guy === d.guy) { o.guy = me.team[who].guy; if (o.guy === 'backwards-hat') o.shades = ''; } me.team[who].guy = d.guy; if (d.guy === 'backwards-hat') me.team[who].shades = ''; spin = 0; save(); }
  else if (d.item) { const [k, id] = d.item.split('|'); if (has(k, id)) { wear_(k, id); tryOn = null; save(); } else tryOn = { k, id }; }
  else if (d.shop) { const [k, id] = d.shop.split('|'); seg = k === 'Banner' || k === 'Dice' ? k : 'Guys'; if (seg === 'Guys') chip = k; if (k === 'Glasses' && me.team[who].guy === 'backwards-hat') who = 1 - who; locker(); go(2); const keep = has(k, id) ? null : { k, id }; setTimeout(() => { tryOn = keep; locker(); wake(); }, calm.matches ? 60 : 480); return; }
  else if (d.card) return cardSheet(d.card); else if (d.bring) { me[CARDS[d.bring].slot] = d.bring; save(); close(); }
  else if (d.up) { const c = me.cards[d.up], n = c[0] + 1; if (me.coins < COST[n]) return short('coins', COST[n] - me.coins); me.coins -= COST[n]; c[1] -= NEED[n]; c[0] = n; save(); all(); cardSheet(d.up); return toast(`${CARDS[d.up].n} is level ${n}${n === 4 ? ', with a new border' : ''}`); }
  else if (d.pack) { const p = PACKS[d.pack]; me.gold += p[0]; save(); close(); all(); return toast(`Apple’s purchase screen would open here. Added ${num(p[0])} for the mock-up`); }
  else if (d.swap) { const [g, c] = SW[d.swap]; if (me.gold < g) return short('gold', g - me.gold); me.gold -= g; me.coins += c; save(); all(); return toast(`${num(c)} ${cash().coins} added`); }
  else if (d.set) { me.set[d.set] = me.set[d.set] ? 0 : 1; b.setAttribute('aria-checked', !!me.set[d.set]); return save(); }
  else if (d.use) { const ok = (d.use === 'toss') === M.mine && M.rdy; if (!ok) return toast(d.use === 'toss' ? 'Toss cards work on your toss' : 'Defense cards work on theirs'); M.rdy = false; const n = CARDS[me[d.use]].n; hud(); return toast(n + ' is on for this toss'); }
  else if (d.say) { M.chat = false; hud(); const u = document.createElement('div'); u.className = 'bub tape'; u.textContent = d.say; over.append(u); later(() => u.remove(), 1800); return; }
  top_(); play(); locker(); shop(); wake(); });
app.addEventListener('input', e => { if (e.target.id !== 'nm') return; me.name = e.target.value.trim() || 'Your name'; save(); { const b = $('#p-locker .ban.xl b'); b.textContent = me.name; b.style.fontSize = ''; delete b.dataset.f; fit(); } top_(); });
app.addEventListener('change', e => { if (e.target.id === 'nm') { locker(); shop(); } });
addEventListener('keydown', e => { if (e.key === 'Escape' && !sheet.hidden) close(); if (scene || !sheet.hidden || e.target.matches('input')) return; if (e.key === 'ArrowLeft') go(Math.max(0, page - 1)); if (e.key === 'ArrowRight') go(Math.min(2, page + 1)); });
all(); page = 1; size();
window.claude?.hot?.snapshot?.(() => ({ page })); window.claude?.hot?.ready?.(d => { if (d && d.page >= 0) go(d.page, false); });
window.MOCK = { get me() { return me; }, get busy() { return Guys.busy; }, end, versus, match };
}
