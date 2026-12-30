const S=require('./serve.js');const A=[];const ok=(n,c)=>{A.push((c?'ok   ':'BAD  ')+n)};
const go=async(f)=>{const{b,pg}=await S.open(null,390,844,1,{hasTouch:true,isMobile:true});pg.on('pageerror',e=>A.push('BAD '+e.message));await pg.waitForTimeout(500);try{await f(pg)}catch(e){A.push('BAD '+e.message.slice(0,300))}await b.close()};
(async()=>{await Promise.all([
go(async p=>{await p.click('[data-n=locker]');await p.waitForTimeout(500);await p.click('[data-chip=Emote]');await p.waitForTimeout(3500);const em=()=>p.evaluate(()=>MOCK.me.emos.join());
 // tap, then a spot
 await p.click('[data-emt=mower]');await p.waitForTimeout(150);await p.click('[data-espot="0"]');ok('tap then spot: '+await em(),await em()==='mower,sprinkler,airguitar,swim');
 // move an equipped one: they trade
 await p.click('[data-emt=swim]');await p.waitForTimeout(100);await p.click('[data-espot="1"]');ok('trade: '+await em(),await em()==='mower,swim,airguitar,sprinkler');
 // drag with a finger
 const T=await p.context().newCDPSession(p),c=async s=>p.evaluate(s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]},s),t=(type,P)=>T.send('Input.dispatchTouchEvent',{type,touchPoints:P?[{x:P[0],y:P[1]}]:[]});
 await p.evaluate(()=>document.querySelector('.emown').scrollLeft=0);const a=await c('[data-emt=wave]'),z=await c('[data-espot="2"]');await t('touchStart',a);for(let i=1;i<=8;i++){await t('touchMove',[a[0]+(z[0]-a[0])*i/8,a[1]+(z[1]+34-a[1])*i/8]);await p.waitForTimeout(25)}await p.screenshot({path:'out/e2-drag.png'});await t('touchEnd');await p.waitForTimeout(150);ok('finger drag: '+await em(),await em()==='mower,swim,wave,sprinkler');ok('ghost gone',!await p.$('#eg'));
 // sideways scrolls instead
 const b=await c('[data-emt=mower]');await t('touchStart',b);for(let i=1;i<=6;i++){await t('touchMove',[b[0]-i*15,b[1]]);await p.waitForTimeout(25)}await t('touchEnd');await p.waitForTimeout(200);ok('sideways changes nothing: '+await em(),await em()==='mower,swim,wave,sprinkler');ok('row scrolled',await p.evaluate(()=>document.querySelector('.emown').scrollLeft)>20);
 // swap still reachable
 await p.click('.swp');ok('Swap shows four guys',await p.$$eval('[data-guy]',e=>e.length)===4);
 await p.evaluate(()=>MOCK.match());await p.waitForTimeout(400);await p.click('[data-do=chat]');ok('menu: 8 lines, mute, 4 emotes',await p.$$eval('[data-say]',e=>e.length)===8&&await p.$$eval('.lines [data-emo]',e=>e.map(x=>x.dataset.emo).join())==='mower,swim,wave,sprinkler');const r=await p.evaluate(()=>{const r=document.querySelector('.lines').getBoundingClientRect();return[r.width,r.height]});ok('size '+r,r[1]<225);ok('no words cut',await p.$$eval('.lines button',e=>e.every(b=>b.scrollWidth<=b.clientWidth+1||b.dataset.emo)));
 await p.click('[data-emo=swim]');await p.waitForTimeout(200)}),
go(async p=>{await p.click('[data-n=locker]');await p.waitForTimeout(500);await p.click('[data-chip=Emote]');await p.click('[data-do=emnew]');await p.evaluate(()=>{MOCK.me.gold=500});await p.evaluate(()=>MOCK.match());await p.click('[data-do=chat]');ok('new player: one emote',await p.$$eval('.lines [data-emo]',e=>e.length)===1);await p.waitForTimeout(3000);await p.screenshot({path:'out/e2-new.png'});
 await p.evaluate(()=>MOCK.end(true));await p.waitForTimeout(500);ok('win emotes: '+await p.$$eval('[data-wemo]',e=>e.map(x=>x.dataset.wemo).join()),await p.$$eval('[data-wemo]',e=>e.length)===6)}),
...[[5,1],[14,2],[25,3],[34,4],[47,5]].map(([l,i])=>go(async p=>{await p.addStyleTag({content:':root,html,body,*{--st:59px!important;--sb:34px!important}#cm{position:fixed;inset:0;z-index:999;pointer-events:none;border-radius:55px;box-shadow:0 0 0 60px #000}'});await p.evaluate(l=>{const d=document.createElement('div');d.id='cm';document.body.append(d);MOCK.me.lvl=l;MOCK.me.ban=['picnic','luau','camo','sunset','race'][l%5];MOCK.versus()},l);await p.waitForTimeout(1800);await p.screenshot({path:`out/e2-v${i}.png`})}))]);console.log(A.join('\n'))})()
