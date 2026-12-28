{
const $ = s => document.querySelector(s), app = $('#app'), pages = $('#pages'), over = $('#over'), sheet = $('#sheet');
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`), num = n => n.toLocaleString('en-US');
const raw = (n, c = '', s = '') => `<img class="${c}" src="it/${n}.webp" alt="" draggable="false"${s && ` style="${s}"`}>`;
// money pictures follow whatever is picked under Options
const cash = () => { const m = MONEY[me.opt.money]; return { coins: m[0], coin: m[1] || me.opt.coin, gold: m[2], goldPic: m[3] }; };
const PILE = [[[25, 12, 50]], [[8, 30, 42], [50, 32, 42], [29, 4, 42]], [[2, 42, 36], [32, 46, 36], [62, 42, 36], [17, 17, 36], [47, 17, 36], [32, -7, 36]], [[-2, 50, 32], [23, 54, 32], [48, 54, 32], [73, 50, 32], [10, 28, 32], [36, 31, 32], [61, 28, 32], [23, 6, 32], [48, 6, 32], [36, -15, 32]]];
const pile = (n, k, c) => `<span class="pile ${c}">${PILE[k].map(([x, y, w], i) => raw(n + '-s', '', `left:${x}%;top:${y}%;width:${w}%;height:${w * 1.5}%;transform:rotate(${(i * 37) % 25 - 12}deg)`)).join('')}</span>`;
const it = (n, c = '') => { const m = cash(); return n === 'coin' ? raw(m.coin, c) : n === 'gold' ? raw(m.goldPic, c) : n === 'coins' ? (/coin_/.test(m.coin) ? raw('coin_pile', c) : pile(m.coin, 2, c)) : /^pack\d/.test(n) ? pile(m.goldPic, n[4] - 1, c) : raw(CARDS[n] ? 'c-' + n : n, c); };
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const CUP = '<svg class="tro" viewBox="0 0 24 24" aria-label="trophies"><path d="M6 2h12v3h4c0 5-2 7-5 7.500-1 2-2 2.500-3.500 3V19H17v3H7v-3h3.500v-3.500C9 15 8 14.500 7 12.500 4 12 2 10 2 5h4z"/></svg>';
const GEAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 1h4l.6 3 2 .9L19.200 3.200 22 6l-1.700 2.500.8 2 2.900.500v4l-3 .6-.8 2L22 20l-2.800 2.800-2.600-1.700-2 .8L14 25h-4l-.6-3-2-.9-2.500 1.700L2 20l1.700-2.500-.8-2L0 15v-4l3-.6.8-2L2 6l2.800-2.800 2.600 1.700 2-.9zM12 9a4 4 0 100 8 4 4 0 000-8z" transform="translate(0 -1) scale(.96)"/></svg>';
const PALS = '<svg viewBox="0 0 30 24" aria-hidden="true"><path d="M10 11.500a5 5 0 100-10 5 5 0 000 10zM1 22c0-6 4-8.500 9-8.500s9 2.500 9 8.500zM21 11.500a4.300 4.300 0 10-1.500-8.300c1 2 1 4.600-.400 6.500.5.900 1.200 1.500 1.900 1.800zM21.500 22H29c0-5-3-7.500-7.500-7.500-.6 0-1.200 0-1.700.1 1.200 1.800 1.800 4.200 1.700 7.400z"/></svg>';
const CHAT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3h20v14H11l-5 5v-5H2z"/></svg>';

// what you own and wear; kept on this phone only
const KEY = 'die-menus-4';
const FRESH = () => ({ opt: { play: 'b', press: 'dice', cards: 'down', money: 0, coin: 'coin_stack', hud: 1, shop: 't_stall' }, name: 'Your name', ban: 'picnic', die: 'white', coins: 2340, gold: 85, tro: 246, lvl: 6, day: 0, added: {}, mode: 'Ranked', toss: 'fireball', def: 'slowmo', cards: Object.fromEntries(Object.entries(CARDS).map(([k, c]) => [k, [c.lv, c.have || 0]])),
  own: {}, team: [{ guy: 'mullet', outfit: 'classic', hat: '', shades: '' }, { guy: 'bearded', outfit: 'luau', hat: '', shades: '' }], set: { Music: 1, 'Sound effects': 1, Vibration: 1, 'Left-handed': 0 } });
let me = FRESH(); try { const s = JSON.parse(localStorage.getItem(KEY)); if (s && s.team) me = { ...me, ...s, opt: { ...me.opt, ...s.opt } }; } catch (e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(me)); } catch (e) {} };
const them = { name: 'Tuck', ban: 'chair', tro: 301, lvl: 7, toss: 'pots', def: 'hands', team: [{ guy: 'backwards-hat', outfit: 'tiedye', hat: '', shades: '' }, { guy: 'blond', outfit: 'rugby', hat: 'cowboy', shades: '' }] };
let page = 1, seg = 'Cards', chip = 'Outfit', who = 0, tryOn = null, spin = 0, scene = null;

const KIND = { Outfit: ['outfit', OUTFITS], Hat: ['hat', HATS], Glasses: ['shades', SHADES], Banner: ['ban', BANNERS], Dice: ['die', DICE] };
const has = (k, id) => KIND[k][1][id].own || me.own[k + id];
const price = x => x.gold ? it('gold') + num(x.gold) : it('coin') + num(x.coins);
const shirt = (id, g) => 'sh-' + (id === 'classic' ? g === 'mullet' ? 'stripe' : 'red' : id);
const pic = (k, id) => k === 'Outfit' ? it(shirt(id, me.team[who].guy), 'p') : k === 'Hat' ? it(id ? 'hat-' + id : 'face-' + me.team[who].guy, 'p') : k === 'Glasses' ? it(id ? 'shades-' + id : 'face-' + me.team[who].guy, 'p') : k === 'Dice' ? it('die-' + id, 'p') : ban({ name: me.name, ban: id });
const pat = id => { const b = BANNERS[id]; return `--p:${esc(b.p)};--ps:${b.s || 'auto'}`; };
const ban = (p, o = {}) => `<span class="ban ${o.c || ''}" style="${pat(p.ban)}">${o.lvl ? `<em class="lvl" style="font-style:normal">${p.lvl}</em>` : ''}<span class="np"><b>${esc(p.name)}</b>${o.tro ? `<small>${CUP} ${num(p.tro)}</small>` : ''}</span></span>`;
const card = (k, o = {}) => { const c = CARDS[k], lv = o.lv ?? me.cards[k][0], t = o.tag || 'button'; return `<${t} class="card ${lv >= 8 ? 'b8' : lv >= 4 ? 'b4' : ''} ${lv ? '' : 'lock'} ${o.c || ''}" style="--k:${c.slot === 'toss' ? T : D}" ${o.a || ''}><span class="im">${it(k)}</span>${o.nolv || !lv ? '' : `<em title="Level ${lv}">${lv}</em>`}<b${c.n.length > 11 ? ' class="l"' : ''}>${c.n}</b></${t}>`; };
const full = (k, o = {}) => { const [lv, have] = me.cards[k], need = NEED[lv + 1], up = lv && lv < 8 && have >= need; return `<div class="cw ${o.c || ''}">${card(k, { a: `data-card="${k}"` })}${!lv ? `<span class="cb no">Level ${CARDS[k].at}</span>` : lv > 7 ? '<span class="cb up">Top level</span>' : `<span class="cb ${up ? 'up' : ''}"><i style="width:${Math.min(1, have / need) * 100}%"></i><span>${up ? `Upgrade ${it('coin')}${num(COST[lv + 1])}` : `${have} / ${need}`}</span></span>`}</div>`; };
const online = () => FRIENDS.filter(f => f.st !== 'off').length;
const arenaOf = t => ARENAS.filter(a => t >= a.at).pop();
const toast = t => { const e = $('#toast'); e.textContent = t; e.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => e.classList.remove('on'), 2200); };

/* ---------- screens ---------- */
function top_() { $('#top').innerHTML = `<button class="me" data-go="banner" aria-label="Your banner and name">${ban(me, { lvl: 1, tro: 1, c: 'lv' })}</button><button class="money" data-go="coins" aria-label="${num(me.coins)} ${cash().coins}">${it('coin')}${num(me.coins)}</button><button class="money" data-go="gold" aria-label="${num(me.gold)} ${cash().gold}">${it('gold')}${num(me.gold)}</button><button class="pals" data-do="friends" aria-label="Friends, ${online()} online">${PALS}<em>${online()}</em></button>`; }
function tabs() { $('#tabs').innerHTML = [['Shop', me.opt.shop], ['Play', 't_cupdie'], ['Locker', 't_shirt']].map(([n, i], k) => `<button data-tab="${k}" aria-current="${k === page}">${it(i)}<span>${n}</span></button>`).join(''); }
const LETTERS = 'play'.split('');
// the ways to press Play; every one of them is a full-width button at the bottom
const PRESS = { word: () => '<b>Play</b>', dice: () => LETTERS.map(l => raw('pl-' + l)).join(''), slab: () => '<b>Play</b>', tape: () => '<b>Play</b>', cup: () => raw('cupdie') + '<b>Play</b>' };
function play() { const a = arenaOf(me.tro), i = ARENAS.indexOf(a), nx = ARENAS[i + 1], was = ARENAS[i - 1], { play: v, press, cards } = me.opt, P = $('#p-play'), sub = MODES[me.mode].n;
  const bar = `<span class="bar">${nx ? `<i style="width:${(me.tro - a.at) / (nx.at - a.at) * 100}%"></i><span>${num(me.tro)} / ${num(nx.at)} to ${nx.n}</span>` : `<i style="right:0"></i><span>${num(me.tro)}</span>`}</span>`;
  const toss = card(me.toss, { a: 'data-go="cards" aria-label="Toss card, tap to change"' }), def = card(me.def, { a: 'data-go="cards" aria-label="Defense card, tap to change"' }), down = cards === 'down';
  const pill = `<button class="pill" data-do="modes" aria-label="Kind of match, ${sub}. Tap to change"><span class="tape">${sub}<svg viewBox="0 0 12 8"><path d="M1 1h10L6 7z"/></svg></span></button>`, gear = `<button class="gear" data-do="settings" aria-label="Settings">${GEAR}</button>`, opt = '<button id="opt" data-do="options"><span>Options</span></button>';
  const go_ = `<button class="pb ${press}" data-do="drop" aria-label="Play ${sub}">${PRESS[press]()}</button>`, row = down ? `<div class="row3">${toss}<div>${pill}<span class="duo2">${opt}${gear}</span></div>${def}</div>` : `<div class="row3 up">${opt}${pill}${gear}</div>`;
  P.className = `page v-${v} ${down ? 'kdn' : 'kup'}`;
  P.innerHTML = `<div class="bod"><div class="frame"><div class="stage" id="s-play" role="button" tabindex="0" aria-label="Your two guys. Tap one to dress him"></div><button class="ft" data-do="arenas" aria-label="${a.n}. See every place you can reach">${v === 'b' ? '' : `<h1>${a.n}</h1>`}${bar}</button>${down ? '' : `<div class="two">${toss}${def}</div>`}</div>${v === 'a' ? go_ + row : row + go_}</div>`;
  const side = (x, c) => x ? `<div class="ph ${c}"><img src="${x.img}" alt=""></div>` : '';
  $('#pp').className = 'plate paint' + (v === 'a' || v === 'b' ? ' r' : '');
  $('#pp').innerHTML = `${v === 'b' ? `<div class="big">${a.n}</div>` : ''}${v === 'd' ? side(was, 'was') + side(nx, 'nx') : ''}<div class="ph ${v === 'a' ? 'r1' : ''}">${`<img src="${a.img}" alt="" style="object-position:${a.x}% 50%">`}</div>`;
  place(); moved.disconnect(); ['#p-play .frame', '#pp .big', '#p-play .row3'].forEach(q => $(q) && moved.observe($(q))); $('#top').className = v === 'c' ? 'onpic' : ''; }
// letters that load late change every size on the page, so the photo and the big name are laid out again
const moved = new ResizeObserver(() => { place(); wake(); });
// the photo sits behind the 3D guys and its caption in front, so both are laid out from the same box
function place() { const f = $('#p-play .frame'); if (!f) return; const t = f.offsetTop + f.parentNode.offsetTop, l = f.offsetLeft, w = f.offsetWidth, h = f.offsetHeight;
  $('#pp').querySelectorAll('.ph').forEach(e => { e.style.cssText = `left:${l}px;top:${t}px;width:${w}px;height:${h}px`; });
  const g = $('#pp .big'); if (!g) f.style.marginTop = ''; if (g) { g.style.fontSize = '100px'; const z = Math.min((app.clientWidth - 18) / g.offsetWidth * 100, 190); g.style.fontSize = z + 'px'; const top = $('#p-play .bod').offsetTop + 4; g.style.top = top + 'px'; const want = z * .8 + 8; if (Math.abs(parseFloat(f.style.marginTop || 0) - want) > 1) { f.style.marginTop = want + 'px'; place(); } } }
const tile = (k, id) => { const x = KIND[k][1][id], f = KIND[k][0], worn = k === 'Banner' || k === 'Dice' ? me[f] : me.team[who][f], sel = tryOn && tryOn.k === k ? tryOn.id === id : worn === id;
  return `<button class="tile" data-item="${k}|${id}" aria-pressed="${sel}">${pic(k, id)}${x.n}<span class="pr ${worn === id ? 'on' : has(k, id) ? 'have' : ''}">${worn === id ? 'On' : has(k, id) ? 'Yours' : price(x)}</span></button>`; };
const SEGS = [['Cards', 'Cards', () => 'c-' + me.toss], ['Guys', 'Guys', () => 'face-' + me.team[0].guy], ['Style', 'Name & dice', () => 'die-' + me.die]];
let at = ''; function locker() { const P = $('#p-locker'), keep = at === seg + chip ? P.querySelector('.scroll')?.scrollTop || 0 : 0; at = seg + chip; let b = '';
  if (seg === 'Cards') { const lane = (t, h) => `<h2 class="t">${h}</h2><div class="grid">${Object.keys(CARDS).filter(k => CARDS[k].slot === t && k !== me[t]).map(k => full(k)).join('')}</div>`;
    b = `<div class="scroll cards"><div class="pair"><div><p class="lane r">On your toss</p>${full(me.toss, { c: 'big' })}</div><div><p class="lane b">On defense</p>${full(me.def, { c: 'big' })}</div></div>${lane('toss', 'More toss cards')}${lane('def', 'More defense cards')}<p class="note">In Ranked and 2v2, everyone’s cards count as the same level. Copies only come from playing.</p></div>`; }
  if (seg === 'Guys') { const mine = me.team[who];
    b = `<div class="stage" id="s-locker" role="group" aria-label="Your two guys. Tap one to dress him, drag to turn him">${me.team.map((g, i) => `<button class="sr" data-who="${i}" aria-pressed="${i === who}">Dress ${GUYS[g.guy]}</button>`).join('')}</div>
      <div class="tray paint"><div class="kinds" role="group" aria-label="What to change on ${GUYS[mine.guy]}">${['Outfit', 'Hat', 'Glasses', 'Guy'].map(c => `<button data-chip="${c}" aria-pressed="${c === chip}">${c === 'Guy' ? 'Swap guy' : c}</button>`).join('')}</div><div class="scroll row1">` +
      (chip === 'Guy' ? Object.keys(GUYS).map(g => `<button class="tile" data-guy="${g}" aria-pressed="${mine.guy === g}">${it('face-' + g, 'p')}${GUYS[g]}<span class="pr ${mine.guy === g ? 'on' : 'have'}">${mine.guy === g ? 'On' : me.team[1 - who].guy === g ? 'Swap' : 'Yours'}</span></button>`).join('')
        : chip === 'Glasses' && mine.guy === 'backwards-hat' ? '<p class="note">Shades never takes his off.</p>' : Object.keys(KIND[chip][1]).map(id => tile(chip, id)).join('')) + '</div></div>'; }
  if (seg === 'Style') b = `<div class="scroll"><div style="display:grid;gap:10px">${ban({ ...me, ban: tryOn?.k === 'Banner' ? tryOn.id : me.ban }, { tro: 1, c: 'xl' })}<label style="font-size:16px">Name<input class="nm" id="nm" maxlength="12" autocomplete="off" value="${esc(me.name)}"></label></div><h2 class="t">Dice</h2><div class="grid">${Object.keys(DICE).map(id => tile('Dice', id)).join('')}</div><h2 class="t">Banners</h2><div class="grid two">${Object.keys(BANNERS).map(id => tile('Banner', id)).join('')}</div></div>`;
  let bar = ''; if (tryOn) { const x = KIND[tryOn.k][1][tryOn.id]; bar = `<div class="buy"><div>${x.n}<small>${tryOn.k === 'Banner' || tryOn.k === 'Dice' ? 'Not yours yet' : 'Trying it on'}</small></div><button class="btn gold" data-do="buy" aria-label="Buy ${x.n}">${price(x)}</button></div>`; }
  P.innerHTML = `<div class="room ${seg === 'Guys' ? '' : 'paint'}">${seg === 'Guys' ? '' : '<div class="hd"></div>'}${b}${bar}<div class="three" role="group" aria-label="Locker sections">${SEGS.map(([k, n, i]) => `<button data-seg="${k}" aria-pressed="${k === seg}">${raw(i())}<span>${n}</span></button>`).join('')}</div></div>`;
  P.querySelector('.scroll').scrollTop = keep; }
function shop() { const P = $('#p-shop'), keep = P.querySelector('.scroll')?.scrollTop || 0, sh = (k, id) => { const x = KIND[k][1][id]; return `<button class="tile" data-shop="${k}|${id}">${pic(k, id)}${x.n}<span class="pr ${has(k, id) ? 'have' : ''}">${has(k, id) ? 'Yours' : price(x)}</span></button>`; };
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
const size = () => { const p = page; W = app.clientWidth; H = app.clientHeight; Guys.size(W, H); place(); go(p, false); onScroll(); };
const pair = (t, o) => t.map((g, i) => ({ ...g, ...o[i] }));
const looks = () => me.team.map((g, i) => tryOn && i === who && ['Outfit', 'Hat', 'Glasses'].includes(tryOn.k) ? { ...g, [KIND[tryOn.k][0]]: tryOn.id } : g);
function views() { const R = app.getBoundingClientRect(), box = id => { const r = $(id)?.getBoundingClientRect(); return r && r.right > R.left && r.left < R.right ? { left: r.left - R.left, top: r.top - R.top, width: r.width, height: r.height } : null; }, v = [], add = (id, b, o) => b && v.push({ id, box: b, ...o });
  const duo = (a, b) => [{ ...a, x: -1.25, turn: .22 }, { ...b, x: 1.25, turn: -.22 }];
  if (scene === 'vs' && me.mode === '2v2') { const [a, b, c, d] = four(); add('t', box('#s-them'), { y: 3.6, h: 4.5, crew: duo(c.team[0], d.team[0]) }); add('m', box('#s-me'), { y: 3.0, h: 5, crew: duo(a.team[0], b.team[0]) }); }
  else if (scene === 'vs') { add('t', box('#s-them'), { y: 3.55, h: 4.7, crew: pair(foe().team, [{ x: -.35, turn: .3 }, { x: 1.75, turn: -.15, z: -.4 }]) }); add('m', box('#s-me'), { y: 3.0, h: 5, crew: pair(me.team, [{ x: -1.75, turn: .2 }, { x: .4, turn: -.25, z: -.4 }]) }); }
  else if (scene === 'lobby') { const ghost = (g, n) => ({ guy: g, outfit: 'classic', hat: '', shades: '', dark: n }), slot = (f, g, n) => f && f.here ? f.team[0] : ghost(g, n), t = L.with;
    add('t', box('#s-them'), { y: 3.5, h: 5, crew: t ? duo(slot(L.foes[0], 'mullet', 0x4a0a05), slot(L.foes[1], 'blond', 0x4a0a05)) : L.pal?.here ? duo(...L.pal.team) : duo(ghost('mullet', 0x4a0a05), ghost('blond', 0x4a0a05)) });
    add('m', box('#s-me'), { y: 3.25, h: 5, crew: t ? duo(me.team[0], slot(L.pal, 'bearded', 0x0b2350)) : duo(...me.team) }); }
  else if (scene === 'end') add('e', box('#s-end'), { y: 2.75, h: 6.4, w: 5.4, crew: pair(me.mode === '2v2' ? [me.team[0], four()[1].team[0]] : me.team, [{ x: -1.3, turn: .25 }, { x: 1.3, turn: -.25 }]) });
  else if (!scene) { const q = box('#s-play'); if (q) { const need = Math.max(4.35, 4.35 / (q.width / q.height)); add('p', q, { y: 1.25 + need / 2, h: need, crew: pair(me.team, [{ x: -1.06, turn: .22 }, { x: 1.06, turn: -.22, z: -.3 }]) }); }
    add('l', box('#s-locker'), { y: 2.62, h: 6.5, w: 5.6, lift: .9, crew: looks().map((g, i) => ({ ...g, x: (i ? 1 : -1) * 1.4, z: i === who ? .9 : -.5, ring: i === who, turn: i === who ? spin + (i ? -.16 : .16) : i ? -.3 : .3 })) }); }
  return v; }
const frame = t => { raf = 0; if (document.hidden) return; if (t - last > 30 || t < last) { last = t; Guys.draw(views(), H, calm.matches ? 0 : t / 1000); } const live = (!scene && page > 0) || scene === 'vs' || scene === 'end' || scene === 'lobby'; if ((live && !calm.matches && sheet.hidden) || t < until) raf = requestAnimationFrame(frame); };
const wake = () => { until = performance.now() + 250; if (!raf) raf = requestAnimationFrame(frame); };
Guys.onload = wake; document.addEventListener('visibilitychange', wake); addEventListener('resize', size);
// Tap a guy to pick him. Tap his hat, face or shirt to open that row. Drag to turn him.
let drag = null; const spot = (el, e) => { const r = el.getBoundingClientRect(); return Guys.pick(el.id === 's-play' ? 'p' : 'l', r, e.clientX - r.left, e.clientY - r.top); };
const choose = (i, up) => { const same = i === who; if (!same) { who = i; spin = 0; tryOn = null; } if (up != null && (same || page === 1)) { const c = up > 4.95 ? 'Hat' : up > 4.45 ? 'Glasses' : up > 2.5 ? 'Outfit' : chip; if (c !== chip) tryOn = null; chip = c; } seg = 'Guys'; locker(); wake(); };
pages.addEventListener('pointerdown', e => { const el = e.target.closest('.stage'); if (el) drag = { x: e.clientX, y: e.clientY, s: spin, el, far: 0 }; if (el && el.id === 's-locker') el.setPointerCapture(e.pointerId); });
pages.addEventListener('pointermove', e => { if (!drag) return; drag.far = Math.max(drag.far, Math.hypot(e.clientX - drag.x, e.clientY - drag.y)); if (drag.el.id === 's-locker' && drag.far > 7) { spin = drag.s + (e.clientX - drag.x) * .014; wake(); } });
pages.addEventListener('pointercancel', () => drag = null);
pages.addEventListener('pointerup', e => { const d = drag; drag = null; if (!d || d.far > 7) return; const h = spot(d.el, e); if (!h) return; choose(h.i, h.up); if (d.el.id === 's-play') go(2); });
pages.addEventListener('keydown', e => { if (e.target.id === 's-play' && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); GO.guys(); } });

/* ---------- sheets ---------- */
let back = null; const open = (h, t) => { back = back || document.activeElement; sheet.innerHTML = `<div class="sh" role="dialog" aria-modal="true" aria-label="${esc(t)}"><h2>${esc(t)}</h2><button class="x" data-do="close" aria-label="Close">×</button>${h}</div>`; sheet.hidden = false; sheet.querySelector('.x').focus({ preventScroll: true }); };
const close = () => { sheet.hidden = true; sheet.innerHTML = ''; back?.isConnected && back.focus({ preventScroll: true }); back = null; wake(); };
const grow = (k, l) => { const g = GROW[k]; return (g[1] + (g[2] - g[1]) * (l - 1) / 7).toFixed(g[3]) + g[4]; };
const cardSheet = k => { const c = CARDS[k], [lv, have] = me.cards[k], need = NEED[lv + 1], cost = COST[lv + 1], on = me[c.slot] === k;
  open(`<div class="cs">${card(k, { tag: 'div', c: 'big' })}<div><p>${c.d}</p><p>${c.a}</p>${lv && GROW[k] ? `<p class="grow">${GROW[k][0]}<b>${grow(k, lv)}</b>${lv < 8 ? `<span>Level ${lv + 1}: ${grow(k, lv + 1)}</span>` : ''}</p>` : ''}${lv && lv < 8 ? `<span class="bar"><i style="width:${Math.min(1, have / need) * 100}%"></i><span>${have} / ${need} copies</span></span>` : ''}</div></div>
  <div class="stack">${!lv ? `<button class="btn" disabled>Unlocks at player level ${c.at}</button>` : `${on ? '<button class="btn light" disabled>In your two cards</button>' : `<button class="btn" data-bring="${k}">Bring this as your ${c.slot === 'toss' ? 'toss' : 'defense'} card</button>`}${lv < 8 ? `<button class="btn gold" data-up="${k}" ${have < need ? 'disabled' : ''}>${have < need ? `${need - have} more copies to level ${lv + 1}` : `Upgrade to level ${lv + 1} ${it('coin')}${num(cost)}`}</button>` : ''}`}</div>`, c.n); };
const settings = inM => open(Object.keys(me.set).map(k => `<div class="row"><span>${k}</span><button class="tog" role="switch" aria-label="${k}" aria-checked="${!!me.set[k]}" data-set="${k}"></button></div>`).join('') + `<div class="stack">${inM ? '<button class="btn dark" data-do="forfeit">Forfeit match</button><p class="note" style="margin:0;text-align:center">The match keeps going while this is open.</p>' : '<button class="btn light" data-do="fresh">Start the mock-up over</button>'}</div>`, 'Settings');
const short = (kind, n) => { const p = PACKS.findIndex(x => x[0] >= n), k = p < 0 ? 3 : p; open(kind === 'gold' ? `<p class="note">You need ${num(n)} more.</p><button class="btn gold" data-pack="${k}">${it('gold')}${num(PACKS[k][0])} for ${PACKS[k][1]}</button>` : `<p class="note">You need ${num(n)} more. A win pays 120.</p><button class="btn gold" data-go="coins">See ${cash().coins} in the shop</button>`, 'Not enough ' + (kind === 'gold' ? cash().gold : cash().coins)); };
const buy = (k, id) => { const x = KIND[k][1][id], c = x.gold ? 'gold' : 'coins', n = x.gold || x.coins; if (me[c] < n) return short(c, n - me[c]); me[c] -= n; me.own[k + id] = 1; wear_(k, id); tryOn = null; save(); close(); all(); toast(x.n + ' is yours, and it’s on'); };
const wear_ = (k, id) => { const f = KIND[k][0]; if (k === 'Banner' || k === 'Dice') me[f] = id; else me.team[who][f] = id; };

/* ---------- a match, start to finish ---------- */
let timers = []; const later = (f, t) => timers.push(setTimeout(f, t)), clear = () => { timers.forEach(clearTimeout); timers = []; };
const show = (s, h, bg = '') => { clear(); scene = s; over.hidden = false; over.style.backgroundImage = bg && `url(${bg})`; over.innerHTML = h; const up = ['vs', 'end', 'lobby'].includes(s); $('#gl').style.zIndex = up ? 8 : ''; if (up) over.after($('#gl')); else $('#plates').after($('#gl')); $('#tabs').hidden = $('#top').hidden = true; pages.inert = true; wake(); };
const home = () => { clear(); scene = null; over.hidden = true; over.innerHTML = ''; $('#gl').style.zIndex = ''; $('#plates').after($('#gl')); $('#tabs').hidden = $('#top').hidden = false; pages.inert = false; all(); go(1, false); };
const cardsOn = () => L ? L.cards : me.mode !== 'Plain', ranked = () => me.mode === 'Ranked' && !L;
const find = () => { if (me.mode === '2v2' && !L) { L = { with: true, pal: null, foes: [null, null], cards: true }; return lobby(); } show('find', `<div class="dim"></div><div class="mid">${it('die-' + me.die, 'roll')}<h1>Finding a match</h1><p>${me.mode === 'Ranked' && !L ? `Someone near ${num(me.tro)} trophies` : L ? L.pal ? 'Two people for you and ' + L.pal.name : 'A teammate and two people to play' : MODES[me.mode].n}</p><button class="btn light" data-do="home" style="max-width:200px;margin:auto">Cancel</button></div>`, 'img/yard.jpg'); later(versus, 1900); };
const modes = () => open(Object.entries(MODES).map(([k, m]) => `<button class="md" data-mode="${k}" aria-pressed="${k === me.mode}">${m.at === 'face2' ? `<span class="duo">${raw('face-' + me.team[0].guy)}${raw('face-' + FRIENDS[0].team[0].guy)}</span>` : raw(m.at, /^c-/.test(m.at) ? 'sq' : '')}<span><b>${m.n}</b>${m.d}</span></button>`).join(''), 'Pick a match');
const ST = { on: 'Online', match: 'In a match', lobby: 'In a lobby', off: '' };
const face = f => `<span class="fc">${raw('face-' + f.team[0].guy)}<i class="${f.st}"></i></span>`;
const friends = (into = '') => { const n = online(), row = f => { const b = L && scene === 'lobby' && [L.pal, ...L.foes].some(x => x?.id === f.id) ? '<span class="soft">In your lobby</span>' : f.st === 'on' ? `<button class="btn" data-invite="${f.id}|${into}">Invite</button>` : f.st === 'lobby' ? `<button class="btn gold" data-join="${f.id}">Join</button>` : ''; return `<div class="fr">${face(f)}<span class="who"><b>${f.name}</b><small>${CUP} ${num(f.tro)}<span>${f.st === 'off' ? f.ago : ST[f.st]}</span></small></span>${b}</div>`; };
  open(`<div class="find"><input class="nm" id="fq" placeholder="Find a player by name" autocomplete="off" aria-label="Find a player by name"><button class="btn dark" data-do="link">Send a link</button></div>
  <h3>Online<small>${n}</small></h3>${FRIENDS.filter(f => f.st !== 'off').map(row).join('')}<h3>Offline</h3>${FRIENDS.filter(f => f.st === 'off').map(row).join('')}
  <h3>Played lately</h3>${RECENT.map(r => `<div class="fr"><span class="who"><b>${r.name}</b><small>${CUP} ${num(r.tro)}<span>${r.how}</span></small></span>${me.added[r.id] ? '<span class="soft">Asked</span>' : `<button class="btn light" data-add="${r.id}">Add</button>`}</div>`).join('')}`, 'Friends'); };
// one lobby for every match with friends: a spot next to you, and the spots across the table
let L = null; const pals = id => ({ ...FRIENDS.find(f => f.id === id), here: false });
const four = () => [me, L?.with && L.pal?.here ? L.pal : { ...them, name: 'Drew', ban: 'sunset', team: [{ guy: 'bearded', outfit: 'picnic', hat: '', shades: '' }] }, L?.with && L.foes[0]?.here ? L.foes[0] : them, L?.with && L.foes[1]?.here ? L.foes[1] : { name: 'Ray', ban: 'race', tro: 255, team: [them.team[1]] }];
const foe = () => L && !L.with && L.pal?.here ? L.pal : them;
const lobby = () => { const w = L.with, p = L.pal, tag = (f, side, i) => f ? `<span class="nt ${side}">${f.here ? esc(f.name) : `Waiting for ${f.name}`}</span>` : `<button class="nt ask ${side}" data-do="${i}">+ Invite</button>`, ready = p?.here || (w && !p), foes = L.foes.filter(Boolean).length;
  show('lobby', `<div class="half b lo paint"><div class="stage" id="s-me"></div></div><div class="half a lo paint r"><div class="stage" id="s-them"></div></div>`);
  let f = $('#vsf'); f?.remove(); f = document.createElement('div'); f.id = 'vsf'; f.className = 'lob';
  f.innerHTML = `<button class="leave" data-do="leave">Leave</button><div class="tags a">${w ? tag(L.foes[0], 'l', 'inv1') + tag(L.foes[1], 'r', 'inv2') : tag(p, 'c', 'inv0')}</div>
  <div class="sw" role="group" aria-label="Same team or against each other"><button data-side="0" aria-pressed="${!w}">Against</button><button data-side="1" aria-pressed="${w}">Same team</button></div>
  <div class="tags b">${w ? `<span class="nt l">${esc(me.name)}</span>` + tag(p, 'r', 'inv0') : `<span class="nt c">${esc(me.name)}</span>`}</div>
  <div class="foot paint"><p>${w ? foes ? 'Four friends, one guy each. No trophies.' : 'Leave the red spots empty to play new people.' : 'You each play both guys. No trophies.'}</p><div class="fb"><button class="cd" data-do="cards" role="switch" aria-checked="${L.cards}">Cards ${L.cards ? 'on' : 'off'}</button><button class="btn" data-do="start" ${ready && L.foes.every(x => !x || x.here) ? '' : 'disabled'}>${p && !p.here ? `Waiting for ${p.name}` : !w && !p ? 'Invite someone first' : 'Start'}</button></div></div>`; app.append(f); };
const arrive = x => later2(() => { if (scene !== 'lobby' || !x) return; x.here = true; lobby(); }, 1500);
const invite = (id, into) => { const f = pals(id); close(); if (!L) L = { with: me.mode === '2v2', pal: null, foes: [null, null], cards: true }; if (into === '1' || into === '2') L.foes[into - 1] = f; else L.pal = f; lobby(); arrive(f); };
const leave = () => { L = null; timers2.forEach(clearTimeout); timers2 = []; $('#vsf')?.remove(); home(); };
let timers2 = []; const later2 = (f, t) => timers2.push(setTimeout(f, t));
const versus = () => { const T2 = me.mode === '2v2', even = me.mode !== 'Arcade' || !!L, two = p => cardsOn() ? `<div class="two">${card(p.toss || 'pots', { tag: 'div', lv: p === me ? undefined : 4, nolv: even })}${card(p.def || 'hands', { tag: 'div', lv: p === me ? undefined : 3, nolv: even })}</div>` : '';
  show('vs', `<button data-do="match" aria-label="Start the match" style="position:absolute;inset:0;width:100%;z-index:4"></button><div class="half b paint"><div class="stage" id="s-me"></div></div><div class="half a paint r"><div class="stage" id="s-them"></div></div>`);
  let f = $('#vsf'); f?.remove(); f = document.createElement('div'); f.id = 'vsf'; f.style.cssText = 'position:absolute;inset:0;z-index:9;pointer-events:none'; const Q = four(), F = foe();
  f.innerHTML = T2 ? `<div class="half a" style="clip-path:none"><div class="bans">${ban(Q[2])}${ban(Q[3])}</div></div><div class="half b"><div class="bans">${ban(me)}${ban(Q[1])}</div></div><div class="vs">vs</div>` : `<div class="half a" style="clip-path:none">${ban(F, { tro: ranked(), c: 'xl flip' })}${two(F)}</div><div class="half b">${ban(me, { tro: ranked(), c: 'xl' })}${two(me)}</div><div class="vs">vs</div>`; app.append(f); later(match, 4200); };
let M = null;
const match = () => { $('#vsf')?.remove(); M = { a: 6, b: 5, mine: true, plays: 2, rdy: true, chat: false }; hud(); };
// four ways to show the score, picked under Options
const scoreBar = (m, k) => { const A = m.mine ? 'go1' : '', B = m.mine ? '' : 'go1', T2 = me.mode === '2v2', Q = four(), us = T2 ? { ...me, name: 'You & ' + Q[1].name } : me, them = T2 ? { ...Q[2], name: Q[2].name + ' & ' + Q[3].name } : foe(), nm = p => esc(p.name);
  return k == 2 ? `<div class="h2"><span class="nm2">${nm(us)}</span><div class="sc"><b class="d ${A}">${m.a}</b><b class="d ${B}">${m.b}</b></div><span class="nm2">${nm(them)}</span></div>`
    : k == 3 ? `<div class="h3">${[[us, m.a, A], [them, m.b, B]].map(([p, n, c]) => `<div class="${c}"><i style="${pat(p.ban)}"></i><span>${nm(p)}</span><b>${n}</b></div>`).join('')}</div>`
    : k == 4 ? `<div class="h4"><i style="${pat(me.ban)}"></i><span>${nm(us)}</span><b class="${A}">${m.a}</b><b class="${B}">${m.b}</b><span>${nm(them)}</span><i style="${pat(them.ban)}"></i></div>`
    : `<div class="h1">${ban(us)}<div class="sc"><b class="d ${A}">${m.a}</b><b class="d ${B}">${m.b}</b></div>${ban(them, { c: 'flip' })}</div>`; };
const hud = () => { const m = M; show('match', `<div class="hud k${me.opt.hud}" aria-label="Score, you ${m.a}, them ${m.b}">${scoreBar(m, me.opt.hud)}${cardsOn() && m.mine ? `<div class="pips" aria-label="${m.plays} of 3 plays toward a card">${[0, 1, 2].map(i => `<i class="${i < m.plays ? 'f' : ''}"></i>`).join('')}</div>` : ''}</div>
  <div class="side"><button class="ic" data-do="msettings" aria-label="Settings and forfeit">${GEAR}</button><button class="ic" data-do="chat" aria-label="Quick chat">${CHAT}</button></div>
  ${cardsOn() ? `<div class="pw">${card(me.toss, { nolv: 1, a: 'data-use="toss"', c: m.mine && m.rdy ? 'rdy' : 'off' })}${card(me.def, { nolv: 1, a: 'data-use="def"', c: !m.mine && m.rdy ? 'rdy' : 'off' })}</div>` : ''}
  <div class="joy" aria-hidden="true"></div><div class="tip tape">${m.mine ? 'Your toss' : (me.mode === '2v2' ? four()[2] : foe()).name + ' is tossing'}</div>
  <div class="demo"><button class="btn light" data-do="next">${m.mine ? 'See their toss' : 'See your toss'}</button><button class="btn light" data-do="end">See the end</button><button class="btn gold" data-do="score">Score style</button></div>
  ${m.chat ? `<div class="lines">${['Nice toss', 'Lucky!', 'Nice catch', 'Too easy', 'So close', 'Butterfingers', 'Good game', 'Run it back'].map(l => `<button data-say="${l}">${l}</button>`).join('')}</div>` : ''}`, m.mine ? 'img/toss.jpg' : 'img/match.jpg'); };
const end = won => { const R = ranked(), first = won && !me.day, dt = R ? won ? 31 : -Math.min(me.tro, 10) : 0, was = arenaOf(me.tro), co = won ? 120 : 80, cp = won ? 8 : 4;
  me.tro += dt; me.coins += co; if (first) { me.gold += 5; me.day = 1; } if (cardsOn()) for (const s of ['toss', 'def']) me.cards[me[s]][1] += cp / 4; if (cardsOn()) me.cards.hands[1] += cp / 2; const now = arenaOf(me.tro), up = now.at > was.at; save();
  show('end', `<div class="${won ? 'paint r' : 'paint'}" style="position:absolute;inset:0"></div><div class="res"><h1>${won ? 'You win' : 'You lose'}</h1><div class="stage" id="s-end"></div></div>`, 'img/yard.jpg');
  const g = document.createElement('div'); g.id = 'vsf'; g.style.cssText = 'position:absolute;inset:auto 14px calc(14px + var(--sb));z-index:9'; g.innerHTML = `<div class="got">${R ? `<div style="font:900 38px/1 var(--big)">${dt < 0 ? '−' : '+'}${Math.abs(dt)} trophies</div>${up ? `<div style="font-size:17px;margin-top:4px;color:var(--red)">You reached ${now.n}</div>` : ''}` : '<div style="font-size:16px">No trophies in this mode</div>'}<div class="line"><span>${it('coin')}+${co}</span>${cardsOn() ? `<span>+${cp} card copies</span>` : ''}${first ? `<span>${it('gold')}+5</span>` : ''}</div><div style="display:grid;grid-template-columns:1fr 1.5fr;gap:9px"><button class="btn dark" data-do="home">Home</button><button class="btn" data-do="again">Play again</button></div></div>`; app.append(g);
  $('#s-end').style.marginBottom = g.offsetHeight - 6 + 'px'; wake(); };

/* ---------- taps ---------- */
const options = () => { const o = me.opt, set = (k, v, h, l) => `<button data-opt="${k}|${v}" aria-pressed="${String(o[k]) === String(v)}">${h || ''}${l}</button>`;
  open(`<h3 style="margin-top:0">Play page</h3><div class="ops w">${Object.entries(PLAYS).map(([k, n]) => set('play', k, '', n[0])).join('')}</div>
  <h3>Play button</h3><div class="ops" style="grid-template-columns:repeat(5,1fr)">${Object.entries(PRESSES).map(([k, n]) => set('press', k, '', n)).join('')}</div>
  <h3>Your two cards</h3><div class="ops w">${set('cards', 'down', '', 'At the bottom')}${set('cards', 'up', '', 'Up top')}</div>
  <h3>The two currencies</h3><div class="ops w">${MONEY.map((m, i) => set('money', i, `<div>${raw(m[1] || o.coin)}${raw(m[3])}</div>`, `${m[0]} and ${m[2]}`)).join('')}</div>
  <h3>Yellow coin</h3><div class="ops" style="grid-template-columns:repeat(3,1fr)">${Object.entries(COINS).map(([k, n]) => set('coin', k, raw(k), n)).join('')}</div>
  <h3>Shop tab</h3><div class="ops" style="grid-template-columns:repeat(3,1fr)">${Object.entries(SHOPS).map(([k, n]) => set('shop', k, raw(k), n)).join('')}</div>
  <h3>Score in a match</h3><div class="ops w">${Object.entries(HUDS).map(([k, n]) => set('hud', k, '', n)).join('')}</div>`, 'Options'); };
const DO = { options, score: () => { me.opt.hud = me.opt.hud % 4 + 1; save(); hud(); toast(HUDS[me.opt.hud]); }, settings: () => settings(false), msettings: () => settings(true), close, find, home: () => { if (scene === 'find' && L) return lobby(); L = null; $('#vsf')?.remove(); home(); }, again: () => { $('#vsf')?.remove(); L ? lobby() : find(); }, drop: () => { const c = $('.pb'); if (c.classList.contains('go')) return; if (calm.matches || !c.matches('.dice,.cup')) return find(); c.classList.add('go'); setTimeout(find, 560); }, modes, friends: () => friends(), leave, inv0: () => friends('0'), inv1: () => friends('1'), inv2: () => friends('2'), cards: () => { L.cards = !L.cards; lobby(); }, start: () => { timers2.forEach(clearTimeout); $('#vsf')?.remove(); me.mode = L.with ? '2v2' : me.mode === '2v2' ? 'Arcade' : me.mode; L.with && !L.foes.every(Boolean) ? find() : versus(); }, link: () => { close(); toast('Your phone’s share menu would open here'); }, match, end: () => end(true), next: () => { M.mine = !M.mine; M.rdy = true; M.chat = false; hud(); }, chat: () => { M.chat = !M.chat; hud(); },
  forfeit: () => open('<p class="note">It counts as a loss.</p><div class="stack"><button class="btn" data-do="close">Keep playing</button><button class="btn dark" data-do="quit">Forfeit</button></div>', 'Forfeit?'), quit: () => { close(); end(false); },
  buy: () => buy(tryOn.k, tryOn.id), fresh: () => { me = FRESH(); tryOn = null; who = 0; save(); close(); all(); },
  arenas: () => open([...ARENAS].reverse().map(a => `<div class="ar" style="${me.tro < a.at ? 'filter:saturate(.35) brightness(.7)' : ''}"><img src="${a.img}" alt=""><div class="tape">${a.n}</div><span>${a === arenaOf(me.tro) ? 'You are here' : `${CUP} ${num(a.at)}`}</span></div>`).join('') + '<p class="note">Once you reach a place, you keep it. The scenery changes, never the table.</p>', 'The climb') };
const GO = { banner: () => { seg = 'Style'; tryOn = null; locker(); go(2); }, cards: () => { seg = 'Cards'; tryOn = null; locker(); go(2); }, guys: () => { seg = 'Guys'; locker(); go(2); }, coins: () => jump('#coins'), gold: () => jump('#gold') };
const jump = id => { go(0); const s = $('#p-shop .scroll'); s.scrollTo({ top: $(id).offsetTop - 70, behavior: calm.matches ? 'instant' : 'smooth' }); };
app.addEventListener('click', e => { if (e.target === sheet) return close(); const b = e.target.closest('[data-do],[data-go],[data-tab],[data-mode],[data-seg],[data-chip],[data-who],[data-guy],[data-item],[data-shop],[data-card],[data-bring],[data-up],[data-pack],[data-swap],[data-set],[data-use],[data-say],[data-opt],[data-invite],[data-join],[data-add],[data-side]'); if (!b || b.disabled) return; const d = b.dataset;
  if (d.invite) { const [id, into] = d.invite.split('|'); return invite(id, into); } if (d.join) { const f = pals(d.join); L = { with: true, pal: { ...f, here: true }, foes: [null, null], cards: true }; close(); return lobby(); }
  if (d.add) { me.added[d.add] = 1; save(); const y = sheet.querySelector('.sh').scrollTop; friends(); sheet.querySelector('.sh').scrollTop = y; return; } if (d.side) { L.with = d.side === '1'; return lobby(); }
  if (d.opt) { const [k, v] = d.opt.split('|'), y = sheet.querySelector('.sh').scrollTop; me.opt[k] = isNaN(v) ? v : +v; if (k === 'play') [, me.opt.press, me.opt.cards] = PLAYS[v]; save(); if (scene === 'match') hud(); else all(); options(); sheet.querySelector('.sh').scrollTop = y; sheet.querySelector(`[data-opt="${d.opt}"]`).focus({ preventScroll: true }); return; }
  if (d.go) { if (!sheet.hidden) close(); return GO[d.go](); } if (d.do) return DO[d.do]();
  if (d.tab) return go(+d.tab); if (d.mode) { me.mode = d.mode; save(); close(); play(); return wake(); }
  if (d.seg) { seg = d.seg; tryOn = null; } else if (d.chip) { seg = 'Guys'; chip = d.chip; tryOn = null; } else if (d.who) { who = +d.who; tryOn = null; spin = 0; }
  else if (d.guy) { const o = me.team[1 - who]; if (o.guy === d.guy) { o.guy = me.team[who].guy; if (o.guy === 'backwards-hat') o.shades = ''; } me.team[who].guy = d.guy; if (d.guy === 'backwards-hat') me.team[who].shades = ''; spin = 0; save(); }
  else if (d.item) { const [k, id] = d.item.split('|'); if (has(k, id)) { wear_(k, id); tryOn = null; save(); } else tryOn = { k, id }; }
  else if (d.shop) { const [k, id] = d.shop.split('|'); seg = k === 'Banner' || k === 'Dice' ? 'Style' : 'Guys'; if (seg === 'Guys') chip = k; if (k === 'Glasses' && me.team[who].guy === 'backwards-hat') who = 1 - who; locker(); go(2); const keep = has(k, id) ? null : { k, id }; setTimeout(() => { tryOn = keep; locker(); wake(); }, calm.matches ? 60 : 480); return; }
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
window.MOCK = { get me() { return me; }, get L() { return L; }, get who() { return who; }, get chip() { return chip; }, get busy() { return Guys.busy; }, end, versus, match };
}
