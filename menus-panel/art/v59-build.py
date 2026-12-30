import json,shutil,re
from PIL import Image
S='/tmp/m/r2/site/';E='/mnt/project-files/unity-characters/'
for g in ['mullet','blond','bearded','backwards-hat']:
    r=json.load(open(S+f'rig/{g}.json'))
    for f in ('emotes','pool-emotes'):
        for k,c in json.load(open(E+f'emotes-v2/{f}-{g}.json'))['clips'].items():
            r['clips'][k]={q:c[q] for q in ('hips','rot','prop') if q in c}
    json.dump(r,open(S+f'rig/{g}.json','w'),separators=(',',':'))
    shutil.copy(E+f'emotes/pool-party/flamingo-{g}.bin',S+f'items/flamingo-{g}.bin')
shutil.copy(E+'emotes/pool-party/flamingo.jpg',S+'items/flamingo.jpg')
for n in ('swim','flamingo'):
    Image.open(E+f'emotes/pool-party/em-{n}.png').save(S+f'it/em-{n}.webp',quality=88)
g=open('/tmp/m/w/guys58.js').read()
def R(s,a,b,n=1):
    assert s.count(a)>=1,a[:70]
    return s.replace(a,b,n)
g=R(g,"    r.l.forEach((b, j) => { QA.fromArray","    prop(u, c, i, k);\n    r.l.forEach((b, j) => { QA.fromArray")
g=R(g,"  // sec: seconds into the move.","""  // the flamingo float: its place, turn and size for every frame come with the clip. Size 0 means it is not there
  const floats = {}, floatOf = n => floats[n] || (floats[n] = Promise.all([fetch(`items/flamingo-${n}.bin`).then(r => r.arrayBuffer()), new Promise((ok, no) => loader.load('items/flamingo.jpg', t => { t.encoding = THREE.sRGBEncoding; t.anisotropy = 4; ok(t); }, undefined, no))]).then(([b, map]) => { const h = new DataView(b).getUint32(0, true), K = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, h))), N = K.v, A = THREE.BufferAttribute; let o = 4 + h; const q = new THREE.BufferGeometry();
    q.setAttribute('position', new A(new Float32Array(b, o, N * 3), 3)); o += N * 12; q.setAttribute('normal', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(new Int8Array(b, o, N * 4), 4), 3, 0, true)); o += N * 16; q.setAttribute('uv', new A(new Uint16Array(b, o, N * 2), 2, true)); q.setIndex(new A(new Uint16Array(b, o + N * 4, K.i), 1)); return { q, m: new THREE.MeshPhongMaterial({ map, specular: 0x333333, shininess: 30, side: THREE.DoubleSide }) }; }));
  const prop = (u, c, i, k) => { const r = u.rig; if (!c.prop) { if (r.float) r.float.visible = false; return; } if (!r.float) { if (!r.fask) { r.fask = 1; waiting.add('float'); floatOf(r.n).then(F => { waiting.delete('float'); r.float = new THREE.Mesh(F.q, F.m); r.m.add(r.float); onload(); }).catch(() => waiting.delete('float')); } return; }
    const P = c.prop, at = j => { j = Math.min(j, P.pos.length - 1); return { pos: P.pos[j], rot: P.rot[j], scale: P.scale[j] }; }, a = at(i), z = at(i + 1), f = r.float, s = a.scale + (z.scale - a.scale) * k; f.visible = s > .01; f.position.set(...a.pos.map((v, j) => v + (z.pos[j] - v) * k)); f.quaternion.copy(QA.fromArray(a.rot)).slerp(QB.fromArray(z.rot), k); f.scale.setScalar(Math.max(s, .001)); };
  // sec: seconds into the move.""")
g=R(g,"{ if (u.rig) { u.rig.m.visible = false;","{ if (u.rig) { u.rig.m.visible = false; if (u.rig.float) u.rig.float.visible = false;")
g=R(g,"if (move(g, w) && g.userData.m.material.map) break;","if (move(g, w) && g.userData.m.material.map && !waiting.has('float') && !waiting.has(g.userData.key)) break;")
open(S+'guys.js','w').write(g)

d=open('/tmp/m/w/data58.js').read()
d=R(d,"spr: { p: 'em-new1', n: 'New emote', s: 'Season only', see: { i: 'Emote', id: 'bring_it' } }","spr: { p: 'em-swim', n: 'Swim', s: 'Emote', see: { i: 'Emote', id: 'swim' } }")
d=R(d,"mow: { p: 'em-new2', n: 'New emote', s: 'Season only', see: { i: 'Emote', id: 'clap' } }","mow: { p: 'em-flamingo', n: 'Flamingo float', s: 'Emote', see: { i: 'Emote', id: 'flamingo' } }")
d=R(d,"EMOTES.airguitar = {","EMOTES.wave = { n: 'Wave', own: 1 }; EMOTES.swim = { n: 'Swim', pass: 1 }; EMOTES.flamingo = { n: 'Flamingo float', pass: 1 }; EMOTES.airguitar = {")
LV={'sam':23,'jules':8,'rob':41,'nia':34,'duke':14,'casey':6,'moe':12,'wade':9,'lou':21}
for k,v in LV.items(): d=d.replace("{ id: '%s',"%k,"{ id: '%s', lvl: %d,"%(k,v))
open(S+'data.js','w').write(d)

a=open('/tmp/m/w/app58.js').read()
# levels: a color every ten, same order as the sticker edges
a=R(a,"const ban = (p, o = {}) => `<span class=\"ban ${o.c || ''}\"","""// a player's color changes every 10 levels, in the same order as the sticker edges. It is only for show
const LVC = ['White', 'Blue', 'Silver', 'Gold', 'Rainbow'], lvt_ = l => Math.min(4, l / 10 | 0), lvN = p => p.lvl || 5 + (p.tro || 0) % 7, lvb_ = (l, c = '') => `<em class="lbdg lq${lvt_(l)} ${c}" aria-label="Level ${l}">${l}</em>`;
const ban = (p, o = {}) => `<span class="ban ${o.c || ''} ${p.team || p.lvl ? 'rim lq' + lvt_(lvN(p)) : ''}\"""")
a=R(a,"""<em class="lvl" style="font-style:normal">${p.lvl}</em>""","""<em class="lvl" style="font-style:normal">${lvN(p)}</em>""")
a=R(a,"const MOVE = { shrug: ['shrug', .9], dust: ['dust', 1], clap: ['clap', 1.3], bring_it: ['bring_it', 1], bow: ['bow', 1], wave: ['wave', .9], sprinkler: ['sprinkler', 1.4], mower: ['lawnmower', 1.8], airguitar: ['air_guitar', 1.5], backflip: ['backflip', 1] }","const MOVE = { shrug: ['shrug', .9], dust: ['dust', 1], clap: ['clap', 1.3], bring_it: ['bring_it', 1], bow: ['bow', 1.2], wave: ['wave', 1.6, -.5], sprinkler: ['sprinkler', 1.2, -.5], mower: ['lawnmower', .7], airguitar: ['air_guitar', 2.2], backflip: ['backflip', 1.15, 1.2], swim: ['swim', 3.2], flamingo: ['flamingo', 2.6] }")
a=R(a,"backflip: 'Backflip' }, lookOf","backflip: 'Backflip', swim: 'Swim', flamingo: 'Flamingo float' }, lookOf")
a=R(a,"sec: MOVE[id][1], turn: .4 }","sec: MOVE[id][1], turn: MOVE[id][2] || .4 }")
# the four emotes you bring
a=R(a,"const more = k =>","""// Five moves belong to voice lines and always come with them. Every other emote is one you own, and you bring four of them
const SAYS = ['Nice toss', 'Lucky!', 'Nice catch', 'Too easy', 'So close', 'Butterfingers', 'Good game', 'Run it back'], LMOVE = ['shrug', 'dust', 'clap', 'bring_it', 'bow'];
const emOwn = () => Object.keys(EMOTES).filter(e => EMOTES[e].own || has('Emote', e) || me.opt.ems !== 'new'), emos = () => { const O = emOwn(); return [0, 1, 2, 3].map(i => O.includes(me.emos[i]) ? me.emos[i] : ''); }, emUse = () => emos().filter(Boolean);
// what your guy is doing in the Locker, and the emote waiting for a spot
let le = null, epick = '', ed = null;
const doEmo = id => { le = { id, t: performance.now(), who }; Guys.length(me.team[who].guy, MOVE[id][0])?.then(n => { if (le) le.len = n; }); wake(); };
const setEmo = (id, i) => { const E = emos(), j = E.indexOf(id), o = E[i]; if (j === i) return; E[i] = id; if (j >= 0) E[j] = o; me.emos = E; epick = ''; save(); const y = $('.emown')?.scrollLeft; locker(); if ($('.emown')) $('.emown').scrollLeft = y; if (!calm.matches) document.querySelector(`[data-espot="${i}"] img`)?.animate([{ scale: 1.4, opacity: .5 }, { scale: .92, opacity: 1, offset: .55 }, { scale: 1 }], { duration: 260 }); };
const emTray = () => { const E = emos(), full_ = E.every(Boolean); return `<div class="emsp" role="group" aria-label="The four emotes you bring">${E.map((e, i) => `<button data-espot="${i}" data-e="${e}" class="${e ? '' : 'mt'} ${epick ? 'rdy' : ''}" aria-label="Spot ${i + 1}${e ? ', ' + EMOTES[e].n : ', empty'}">${e ? still(e) : '<b>+</b>'}</button>`).join('')}</div><p class="emh" role="status">${epick ? E.includes(epick) ? `Tap another spot to move ${EMOTES[epick].n}` : `Tap a spot for ${EMOTES[epick].n}` : 'These four are under the chat button in a match'}</p><div class="emown">${emOwn().map(e => `<button class="tile" data-emt="${e}" aria-pressed="${epick === e}"><span class="ep">${still(e)}${E.includes(e) ? '<i>On</i>' : ''}</span>${EMOTES[e].n}</button>`).join('')}${more('Emote')}</div>`; };
const more = k =>""")
a=R(a,"fav: 'bring_it',","fav: 'bring_it', emos: ['wave', 'sprinkler', 'airguitar', 'swim'],")
a=R(a,"const MINE = ['Banner', 'Dice', 'Cup', 'Boom'], PARTS = { Outfit: 'Outfit', Hat: 'Hat', Glasses: 'Glasses', Guy: 'Swap', Banner","const MINE = ['Banner', 'Dice', 'Cup', 'Boom'], PARTS = { Outfit: 'Outfit', Hat: 'Hat', Glasses: 'Glasses', Emote: 'Emotes', Banner")
a=R(a,"c === 'Guy' ? raw('face-' + m.guy) : c === 'Banner'","c === 'Emote' ? raw('em-swim') : c === 'Banner'")
a=R(a,"      ${chip === 'Boom' ? `<button class=\"spf\"","      ${chip === 'Boom' ? '' : `<button class=\"swp\" data-chip=\"Guy\" aria-pressed=\"${chip === 'Guy'}\" aria-label=\"Swap ${GUYS[mine.guy]} for another guy\">${raw('face-' + mine.guy)}<b>Swap</b></button>`}${chip === 'Emote' ? `<div class=\"wv emv\" aria-label=\"Mock-up only\"><small>mock-up</small><button data-do=\"emnew\" aria-pressed=\"${me.opt.ems === 'new'}\">New player</button><button data-do=\"emall\" aria-pressed=\"${me.opt.ems !== 'new'}\">Owns all</button></div>` : ''}\n      ${chip === 'Boom' ? `<button class=\"spf\"")
a=R(a,"</div><div class=\"scroll row1 r-${chip}\">` +\n      (chip === 'Guy'","</div><div class=\"scroll ${chip === 'Emote' ? 'emx' : 'row1'} r-${chip}\">` +\n      (chip === 'Emote' ? emTray() : chip === 'Guy'")
a=R(a,"P.innerHTML = seg === 'Cards' ? `<div class=\"room paint\">","P.classList.toggle('emo_', chip === 'Emote'); P.innerHTML = seg === 'Cards' ? `<div class=\"room paint\">")
# the guy doing it on the locker stage
a=R(a,"    add('l', lq, { things:","    const es = le && lq && chip === 'Emote' && !calm.matches ? (n - le.t) / 1000 : -1, el = le?.len || 3; if (le && es > el) le = null; const ez = es >= 0 && le?.id === 'backflip' ? Math.max(0, Math.min(1, es / .3, (el - es) / .3)) : 0;\n    add('l', lq, { things:")
a=R(a,"y: 2.62, h: 6.5, w: 5.6, lift: .9, crew: looks().map((g, i) => ({ ...g,","y: 2.62 + ez * 1.1, h: 6.5 + ez * 2.2, w: 5.6, lift: .9, crew: looks().map((g, i) => ({ ...g, ...(es >= 0 && le && le.who === i ? { move: MOVE[le.id][0], sec: Math.min(es, el - .04) } : {}),")
a=R(a,"  if (d.seg) { seg = d.seg;","  if (d.chip !== undefined && d.chip !== 'Emote') { le = null; epick = ''; } if (d.emt) { const e_ = emos(), f_ = e_.indexOf(''); if (epick === d.emt) epick = ''; else { epick = d.emt; doEmo(d.emt); if (f_ >= 0 && !e_.includes(d.emt)) { setEmo(d.emt, f_); return; } } const x_ = $('.emown').scrollLeft; locker(); $('.emown').scrollLeft = x_; return wake(); } if (d.espot) { if (epick) return setEmo(epick, +d.espot); const e_ = emos()[d.espot]; if (e_) doEmo(e_); return; }\n  if (d.seg) { seg = d.seg;")
a=R(a,"[data-say],[data-emo],","[data-say],[data-emo],[data-emt],[data-espot],")
a=R(a,"const DO = { level,","const DO = { level, emnew: () => { me.opt.ems = 'new'; me.emos = ['wave', '', '', '']; epick = ''; save(); locker(); }, emall: () => { me.opt.ems = 'all'; me.emos = ['wave', 'sprinkler', 'airguitar', 'swim']; epick = ''; save(); locker(); }, mute: () => { M.mute = !M.mute; M.chat = false; hud(); toast(M.mute ? `You won’t see chat or emotes from ${foe().name}` : `${foe().name} is back on`); },")
a=R(a,"me.own[k + id] = 1; if (!WORN.includes(k)) wear_(k, id);","me.own[k + id] = 1; if (k === 'Emote') { const E = emos(), i = E.indexOf(''); if (i >= 0) { E[i] = id; me.emos = E; } } else if (!WORN.includes(k)) wear_(k, id);")
a=R(a,"'It’s under the chat button in a match.'","emos().includes(id) ? 'It’s under the chat button in a match.' : 'Your four spots are full. Swap it in from your Locker.'")
# the chat menu in a match
i=a.index("  ${m.chat ? `<div class=\"lines\">");j=a.index(": ''}`, m.mine ? 'img/toss.jpg'",i)
a=a[:i]+"  ${m.chat ? `<div class=\"lines\" role=\"group\" aria-label=\"Quick chat\">${SAYS.map(l => `<button data-say=\"${l}\">${l}</button>`).join('')}<button class=\"mu\" data-do=\"mute\">${m.mute ? 'Unmute' : 'Mute'}</button>${emUse().length ? `<div class=\"emo n${emUse().length}\">${emUse().map(e => `<button data-emo=\"${e}\" aria-label=\"${EMO[e]}\">${still(e)}</button>`).join('')}</div>` : ''}</div>` "+a[j:]
a=R(a,"emoB = () => Object.keys(EMO).filter(e => !EMOTES[e] || has('Emote', e)).map(","emoB = () => [...emUse(), ...LMOVE].map(")
# versus, friends, level pop-up
a=R(a,"${ban(Q[2])}${ban(Q[3])}</div></div><div class=\"half b\"><div class=\"bans\">${ban(me)}${ban(Q[1])}","${ban(Q[2], { lvl: 1 })}${ban(Q[3], { lvl: 1 })}</div></div><div class=\"half b\"><div class=\"bans\">${ban(me, { lvl: 1 })}${ban(Q[1], { lvl: 1 })}")
a=R(a,"${ban(F, { tro: ranked(), c: 'xl flip' })}","${ban(F, { tro: ranked(), lvl: 1, c: 'xl flip' })}")
a=R(a,"${ban(me, { tro: ranked(), c: 'xl' })}${two(me)}","${ban(me, { tro: ranked(), lvl: 1, c: 'xl' })}${two(me)}")
a=R(a,"<span class=\"who\"><b>${f.name}</b><small>${CUP}","<span class=\"who\"><b>${lvb_(lvN(f))}${f.name}</b><small>${CUP}")
a=R(a,"lvl: m.lvl || 5 + m.tro % 7 }","lvl: lvN(m) }")
a=R(a,"open(`<div class=\"lvt\"><em>${n}</em>","open(`<div class=\"lvt\">${lvb_(n)}")
a=R(a,"<h3>After that</h3>${row(n + 2)}${row(n + 3)}`","<h3>Your color</h3><div class=\"lvcs\">${LVC.map((c, i) => `<button data-lvto=\"${i ? i * 10 : 5}\" aria-pressed=\"${i === lvt_(n)}\">${lvb_(i ? i * 10 : 1)}<span>${c}</span></button>`).join('')}</div><p class=\"note lvno\">Your badge and the edge of your banner change every 10 levels. Tap one to try it (mock-up only).</p>`")
a=R(a,"const DO = { level,","app.addEventListener('click', e => { const b = e.target.closest('[data-lvto]'); if (!b) return; me.lvl = +b.dataset.lvto; me.lx = me.lvl * .6 | 0; save(); all(); level(); });\nconst DO = { level,")
open(S+'app.js','w').write(a)

c=open('/tmp/m/w/style58.css').read()
c+='''
/* ---------- v59: level colors, four emotes, smaller chat menu ---------- */
/* hard stripes, never fades, so they read as foil the way the sticker edges do */
.lq0{--lc:#fffaf0;--ln:#141c33;--le:#fffaf0}.lq1{--lc:#1f6dff;--ln:#fff;--le:#1f6dff}
.lq2{--lc:#c9d1dd;--ln:#141c33;--le:repeating-linear-gradient(115deg,#b4bfd0 0 52px,#f4f7fb 52px 66px,#8f9db3 66px 98px,#c9d1dd 98px 128px,#f4f7fb 128px 134px)}
.lq3{--lc:#ffc814;--ln:#141c33;--le:repeating-linear-gradient(115deg,#ffc814 0 52px,#fff0a8 52px 66px,#e39a00 66px 98px,#ffb70a 98px 128px,#fff0a8 128px 134px)}
.lq4{--lc:#141c33;--ln:#fff;--le:repeating-linear-gradient(115deg,#ff4d6d 0 12px,#ff9f1c 12px 24px,#ffe14d 24px 36px,#3ddc84 36px 48px,#35b6ff 48px 60px,#a66bff 60px 72px)}
.ban.rim .lvl{background:var(--lc);color:var(--ln)}.ban.rim::after{content:"";position:absolute;inset:0;padding:3px;background:var(--le);-webkit-mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);pointer-events:none;border-radius:2px}
.ban.rim.xl::after{padding:4px}.h1 .ban.rim::after{padding:2px}.ban.rim{box-shadow:0 0 0 1px #141c33,0 3px 0 #141c3366}.h1 .ban.rim{box-shadow:0 0 0 1px #141c33}
.ban.flip .lvl{order:2}.lbdg{position:relative;font-style:normal;display:inline-grid;place-items:center;background:var(--lc);color:var(--ln);box-shadow:0 0 0 1px #141c33}.lbdg.lq4::after{content:"";position:absolute;inset:0;padding:3px;background:var(--le);-webkit-mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.who .lbdg{min-width:27px;height:23px;padding:1px 4px 0;font:900 18px/1 var(--big);margin-right:8px;vertical-align:2px}.who .lbdg.lq4::after{padding:2px}
.lvt .lbdg{display:grid;background:var(--lc);color:var(--ln)}.lvt .lbdg.lq4::after{padding:6px}
.lvcs{display:grid;grid-template-columns:repeat(5,1fr);gap:7px}.lvcs button{display:grid;justify-items:center;gap:7px;padding:9px 0 7px;background:#e3e8f4;font:800 16px/1 var(--txt);color:var(--ink)}.lvcs [aria-pressed=true]{box-shadow:inset 0 0 0 3px var(--ink)}.lvcs .lbdg{width:42px;height:42px;font:900 27px/1 var(--big)}.lvno{margin:10px 0 0}
.half .ban{width:min(calc(100% - 200px),310px)}.half.a>.ban{right:14px}.half.b>.ban{left:14px}.half .ban.xl .lvl{width:42px;font-size:30px}.half .ban.xl .np{width:auto;flex:0 1 64%;padding-left:10px;padding-right:24px}.half .ban.xl.flip .np{padding:0 10px 0 24px}.half .ban.xl b{font-size:27px}.half .ban.xl{height:72px}.half .bans .ban{width:100%}
.lines{width:294px;grid-template-columns:repeat(3,1fr);gap:5px;padding:6px}.lines button{min-height:39px;font-size:16.500px;padding:0 2px;white-space:nowrap}.lines .mu{background:#3a4766;color:#fff}.lines .emo{grid-column:1/4;display:grid;grid-template-columns:repeat(4,1fr);gap:5px;overflow:visible}.lines .emo button{width:auto;height:70px;background:#2b3757;padding:3px}.lines .emo button{overflow:hidden;padding:4px 2px 0;align-items:start;display:grid;justify-items:center}.lines .emo img{width:auto;max-width:none;height:88px;object-fit:contain}.lines{top:calc(66px + var(--st))}.lines .emo [data-emo=backflip] img{height:64px}
.lvs .lvt{display:flex!important}.lvs .lvno{white-space:normal}.half.b .two.n3{bottom:calc(26px + var(--sb));right:14px}.half.a .two.n3{left:14px}
.swp{position:absolute;left:8px;top:calc(142px + var(--st));z-index:3;width:50px;height:62px;background:var(--white);border-radius:2px;box-shadow:0 2px 0 #141c3366;display:grid;justify-items:center;align-content:center;gap:1px;font:800 15px/1 var(--big);color:var(--ink)}.swp img{width:36px;height:38px;object-fit:contain}.swp[aria-pressed=true]{background:var(--sun)}
#p-locker .kinds.k7{grid-template-columns:50fr 36fr 54fr 52fr 50fr 38fr 36fr 48fr}
.wv.emv{z-index:4;left:0;top:calc(214px + var(--st));gap:2px;justify-items:start}.wv.emv button{width:auto;padding:0 7px;height:28px;font-size:15px;border-radius:0}.emv small{font:800 12px/20px var(--txt);color:#fff;background:var(--ink);padding:0 5px}
#p-locker .tray .scroll.emx{height:246px;padding:0;overflow:hidden;display:flex;flex-direction:column}
.emsp{flex:none;display:grid;grid-template-columns:repeat(4,minmax(0,92px));justify-content:center;gap:9px;padding:9px 10px 0}.emsp button{height:76px;background:#fffaf0;border-radius:3px;box-shadow:0 3px 0 #0a183a66;display:grid;place-items:center;padding:4px;min-width:0}.emsp img,.emsp .p{width:100%;height:70px;object-fit:contain;aspect-ratio:auto;margin:0;pointer-events:none}.emsp .mt{background:none;box-shadow:none;border:3px dashed #8fb0ee;color:#d3e0fa}.emsp .mt b{font:900 34px/1 var(--big)}.emsp .rdy,.emsp .ovr{box-shadow:0 0 0 4px var(--sun)}.emsp .ovr{background:var(--sun)}
.emh{flex:none;margin:7px 10px 0;text-align:center;font:700 15px/1.2 var(--txt);color:#d3e0fa}
.emown{flex:1;min-height:0;display:flex;gap:4px;overflow-x:auto;overflow-y:hidden;padding:8px 10px 0;scrollbar-width:none}.emown::after{content:"";flex:0 0 6px}.emown .tile{flex:0 0 78px;font-size:15px;line-height:1.05;white-space:nowrap;touch-action:pan-x;user-select:none;-webkit-user-select:none}.emown .tile::before{display:none!important}.emown .ep{display:grid;place-items:center;height:72px;width:70px;margin:0 auto 4px;border-radius:3px}.emown .ep .p{width:100%;height:69px;aspect-ratio:auto;object-fit:contain;transform:none!important;margin:0;pointer-events:none}.emown [aria-pressed=true] .ep{background:#fffaf0;box-shadow:0 0 0 3px var(--sun)}.emown .moret .p{height:56px;width:70px;margin:0 auto 4px}.emown .ep{position:relative}.emown .ep i{position:absolute;right:-3px;top:-2px;background:var(--sun);color:var(--ink);font:900 14px/1 var(--big);font-style:normal;padding:3px 5px 2px;border-radius:2px}.emsp button{overflow:hidden;align-items:start}.emsp .mt{align-items:center}.emsp img,.emsp .p{height:112px!important;width:auto!important;max-width:none}.emsp [data-e=backflip] img{height:68px!important}.lvno{white-space:normal!important}.emown .held{opacity:.35}
#eg{position:absolute;left:0;top:0;z-index:30;pointer-events:none}#eg img{position:absolute;width:84px;height:104px;left:-42px;top:-60px;object-fit:contain;filter:drop-shadow(0 8px 6px #0a183a88);transform:rotate(-5deg)}
@media(max-height:700px){#p-locker .tray .scroll.emx{height:212px;padding:0}.emsp{padding-top:7px}.emsp button{height:62px}.emsp img,.emsp .p{height:92px!important}.emsp [data-e=backflip] img{height:54px!important}.emh{margin-top:5px;font-size:14px}.emown{padding-top:5px}.emown .ep{height:62px}.emown .ep .p{height:60px}.emown .moret .p{height:50px}.swp{top:calc(116px + var(--st))}.wv.emv{top:calc(184px + var(--st))}}
.ero{overflow-x:auto;scrollbar-width:none}.b2 .ero{align-items:center}.b2 .ero button{flex:0 0 54px;height:58px}.b2 .ero img{height:54px;width:100%;object-fit:contain}
'''
open(S+'style.css','w').write(c)
# dragging an emote into a spot
a=open(S+'app.js').read()
a=R(a,"over.addEventListener('pointerup', e => { if (scene === 'inv'","""/* ---------- dragging an emote into one of the four spots ---------- */
// Drag up out of the row, or hold, and it lifts off. Moving sideways scrolls the row instead
const eOver = () => { const y = ed.y - (ed.touch ? 34 : 0); return [...document.querySelectorAll('.emsp button')].findIndex(b => { const r = b.getBoundingClientRect(); return ed.x > r.left - 5 && ed.x < r.right + 5 && y > r.top - 24 && y < r.bottom + 12; }); };
const eMove = () => { const R = app.getBoundingClientRect(); ed.g.style.transform = `translate(${ed.x - R.left}px,${ed.y - R.top - (ed.touch ? 34 : 0)}px)`; ed.i = eOver(); document.querySelectorAll('.emsp button').forEach((b, i) => b.classList.toggle('ovr', i === ed.i)); };
const eLift = () => { if (!ed || ed.g) return; clearTimeout(ed.t); const g = document.createElement('div'); g.id = 'eg'; g.innerHTML = `<img src="${ed.el.querySelector('img')?.src || ''}" alt="">`; app.append(g); ed.g = g; ed.el.classList.add('held'); try { pages.setPointerCapture(ed.id); } catch (e) {} navigator.vibrate?.(12); eMove(); };
const eDrop = ok => { if (!ed) return; const { g, el, i, k, t } = ed; clearTimeout(t); ed = null; if (!g) return; noTap = performance.now(); g.remove(); el.classList.remove('held'); document.querySelectorAll('.ovr').forEach(b => b.classList.remove('ovr')); if (ok && i >= 0) { setEmo(k, i); doEmo(k); } };
pages.addEventListener('pointerdown', e => { const el = e.target.closest('[data-emt],[data-espot]:not(.mt)'); if (!el || ed) return; ed = { k: el.dataset.emt || emos()[el.dataset.espot], el, id: e.pointerId, x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, touch: e.pointerType === 'touch', i: -1 }; ed.t = setTimeout(eLift, ed.touch ? 220 : 400); });
pages.addEventListener('pointermove', e => { if (!ed || e.pointerId !== ed.id) return; ed.x = e.clientX; ed.y = e.clientY; if (ed.g) return eMove(); const dx = Math.abs(ed.x - ed.sx), dy = Math.abs(ed.y - ed.sy); if (Math.hypot(dx, dy) > 8) { if (ed.touch && dx > dy && ed.el.dataset.emt) { clearTimeout(ed.t); ed = null; } else eLift(); } });
pages.addEventListener('pointerup', e => { if (ed && e.pointerId === ed.id) eDrop(true); }); pages.addEventListener('pointercancel', e => { if (ed && e.pointerId === ed.id) eDrop(false); });
pages.addEventListener('touchmove', e => { if (ed?.g) e.preventDefault(); }, { passive: false }); pages.addEventListener('contextmenu', e => { if (e.target.closest('[data-emt],[data-espot]')) e.preventDefault(); });

over.addEventListener('pointerup', e => { if (scene === 'inv'""")
a=R(a,"if (/^#shop/.test(location.hash))","if (/^#emotes/.test(location.hash)) setTimeout(() => { chip = 'Emote'; seg = 'Guys'; all(); go('locker', false); }, 350);\nif (/^#chat/.test(location.hash)) setTimeout(() => { match(); M.chat = true; hud(); }, 350);\nif (/^#level/.test(location.hash)) setTimeout(() => { if (+location.hash.slice(6)) me.lvl = +location.hash.slice(6); all(); level(); }, 350);\nif (/^#versus/.test(location.hash)) setTimeout(() => versus(), 350);\nif (/^#shop/.test(location.hash))")
open(S+'app.js','w').write(a)
a=open(S+'app.js').read().replace('window.MOCK = { ','window.MOCK = { ban, BANNERS, ',1);open(S+'app.js','w').write(a)

a=open(S+'app.js').read().replace("tro: 301, lvl: 7,","tro: 301, lvl: 12,",1);open(S+'app.js','w').write(a)
