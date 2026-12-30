S='/tmp/m/r2/site/'
def R(s,a,b):
    assert a in s,a[:80]; return s.replace(a,b,1)
a=open('/tmp/m/w/app59.js').read()
a=R(a,"<span class=\"who\"><b>${r.name}</b>","<span class=\"who\"><b>${lvb_(lvN(r))}${r.name}</b>")
a=R(a,"<span class=\"nt ${side}\">${f.here ? esc(f.name)","<span class=\"nt ${side}\">${lvb_(lvN(f))}${f.here ? esc(f.name)")
a=R(a,"`<span class=\"nt l\">${esc(me.name)}</span>`","`<span class=\"nt l\">${lvb_(me.lvl)}${esc(me.name)}</span>`")
a=R(a,"`<span class=\"nt c\">${esc(me.name)}</span>`","`<span class=\"nt c\">${lvb_(me.lvl)}${esc(me.name)}</span>`")
i=a.index("fp: d => {");j=a.index("}, soon: d =>",i)
a=a[:i]+"""fp: d => { const f = FRIENDS.find(x => x.id === d.fp), into = L && scene === 'lobby' ? 0 : ''; open(`<div class="pfs"><div class="stage" id="s-prof"></div>${ban(f, { tro: 1, lvl: 1, c: 'xl lv' })}</div><p class="pfl"><b>Friend</b><span>${f.st === 'off' ? `Last on ${f.ago}` : ST[f.st]}</span></p><div class="stack">${f.st === 'on' ? `<button class="btn" data-invite="${f.id}|${into}">Invite to a match</button>` : f.st === 'lobby' ? `<button class="btn gold" data-join="${f.id}">Join</button>` : ''}<div class="tb2 tb3_"><button class="btn light" data-do="soon" data-t="Removed from your friends">Remove</button><button class="btn light" data-do="soon" data-t="Blocked. They can’t invite you or play you">Block</button><button class="btn light" data-do="soon" data-t="Reported. We’ll look at it">Report</button></div><button class="btn dark" data-do="friends">Back</button></div>`, f.name); sheet.querySelector('.sh').classList.add('pfsh'); PROF_(f); """+a[j:]
# win screen: the level slip is your badge, and a new color gets its own moment
a=R(a,"S.push(sl(`${u ? raw('c-' + u) : it('coins')}<b>Level ${w.lv}</b>`, 'lvv'))","S.push(sl(`${lvb_(w.lv)}<b>${u ? CARDS[u].n : 'Level up'}</b>`, 'lvv'))")
a=R(a,"<h1>${big}</h1><p>${sc}</p></div>` }[v];","<h1>${big}</h1><p>${sc}</p>${w.lv && w.lv % 10 === 0 && w.lv <= 40 ? `<div class=\"nwc\" role=\"status\"><div>${ban({ ...me, lvl: w.lv - 1 }, { lvl: 1, tro: 1, c: 'xl was_' })}${ban(me, { lvl: 1, tro: 1, c: 'xl now_' })}<b>New color</b></div></div>` : ''}</div>` }[v];")
a=R(a,"if (/^#versus/","if (/^#newcolor/.test(location.hash)) setTimeout(() => { const n = +location.hash.slice(9) || 20; me.lvl = n - 1; me.lx = n - 2; end(true); }, 350);\nif (/^#lobby/.test(location.hash)) setTimeout(() => { L = { with: true, pal: { ...pals('nia'), here: true }, foes: [{ ...pals('rob'), here: true }, null], cards: true }; lobby(); }, 350);\nif (/^#friend/.test(location.hash)) setTimeout(() => /=/.test(location.hash) ? DO.fp({ fp: location.hash.split('=')[1] }) : friends(), 350);\nif (/^#versus/")
# reuse the housemate profile's stage
k=a.index("const profile = id =>");seg=a[k:a.index("\n",k)]
print(seg[-420:])
a=a[:k]+"const PROF_ = m => { prof = m; sheet.after($('#gl')); $('#gl').style.zIndex = 11; wake(); };\n"+a[k:]
open(S+'app.js','w').write(a)
d=open('/tmp/m/w/data59.js').read()
d=R(d,"name: 'Tuck', tro: 301, how","name: 'Tuck', lvl: 12, tro: 301, how");d=R(d,"name: 'Ray', tro: 255, how","name: 'Ray', lvl: 8, tro: 255, how");open(S+'data.js','w').write(d)
c=open('/tmp/m/w/style59.css').read()+'''
/* ---------- v60: level colors in more places ---------- */
.nt .lbdg{min-width:25px;height:24px;padding:1px 4px 0;font:900 18px/1 var(--big);margin:-3px 8px -3px -4px;vertical-align:1px}.nt .lbdg.lq4::after{padding:2px}
.tb3_ .btn{font-size:18px;padding-left:4px;padding-right:4px}
.slp .lbdg{width:52px;height:52px;font:900 35px/1 var(--big);margin-right:8px}.slp .lbdg.lq4::after{padding:5px}
.nwc{position:relative;width:min(270px,70vw);margin:12px auto 0;animation:nwin .35s .9s backwards cubic-bezier(.3,1.5,.5,1)}.nwc>div{position:relative;height:66px}.nwc .ban.xl{position:absolute;inset:0;height:66px}.nwc .ban b{font-size:26px}.nwc>div>b{position:absolute;right:-9px;top:-9px;transform:rotate(3deg);background:var(--sun);color:var(--ink);font:900 18px/1 var(--big);padding:5px 9px 4px;animation:nwt .3s 2s backwards}
.nwc .now_{animation:nwc_ .5s 1.7s backwards steps(8)}@keyframes nwin{0%{transform:translateY(-30px) scale(.7);opacity:0}}@keyframes nwc_{0%{clip-path:inset(-4px 100% -4px -4px)}100%{clip-path:inset(-4px -4px -4px -4px)}}@keyframes nwt{0%{opacity:0;transform:scale(.8)}}
@media(max-height:820px){.nwc{margin-top:3px}.nwc>div,.nwc .ban.xl{height:50px}.nwc .ban b{font-size:22px}.nwc .ban small{font-size:14px}}
@media(max-height:700px){.nwc{margin-top:6px;width:210px}.nwc>div,.nwc .ban.xl{height:52px}.nwc .ban b{font-size:21px}.nwc .ban small{font-size:14px}.nwc>div>b{font-size:15px}}
@media(prefers-reduced-motion:reduce){.nwc,.nwc *{animation:none!important}}
'''
open(S+'style.css','w').write(c)
