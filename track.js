// Anonymous play counts, sent to PostHog: visits, matches started and finished, and time played.
// The only thing that identifies a player is a random id kept in this browser. No names, room codes, chat or cookies.
// Counts only on the live site. Add ?me once on your own phone to leave it out (?me=0 undoes it), or ?from=tiktok to a link to see who came from it.
(()=>{
const KEY='phc_Dftuyqa9iTxnNdJsB5nQyhqffyVgAqwTyEztzX3Scnxt',TO='https://us.i.posthog.com/i/v0/e/?compression=base64'; // the project token is made to be public: it can add events, never read them
const AWAY=30*60e3,IDLE=60e3,EVERY=120; // a new visit starts after 30 minutes away; time stops after a minute without a touch; sent every 2 minutes
const get=k=>{try{return localStorage.getItem(k)}catch(e){return null}},put=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
const U=new URL(location.href),Q=U.searchParams,test=Q.get('track')==='test';
const from=(Q.get('from')||'').replace(/[^\w-]/g,'').slice(0,30);
if(Q.has('me')){const out=Q.get('me')!=='0';put('die-me',out?'1':'0');addEventListener('load',()=>{const m=document.getElementById('msg');if(m)m.textContent=out?'Done. This browser is no longer counted.':'Done. This browser is counted again.'})}
if(Q.has('me')||Q.has('from')){Q.delete('me');Q.delete('from');try{history.replaceState(null,'',U)}catch(e){}} // so an invite shared from here does not pass them on
window.track=()=>{};
if(!KEY||!test&&(location.hostname!=='divyeshpaladugu.github.io'||navigator.webdriver||get('die-me')==='1'))return;

const today=()=>{const d=new Date();return Math.round(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5)}; // the player's own calendar day, as a number
const old=get('die-bots')!==null; // the game saved this before counting existed, so they are not new
let id=get('die-visitor');const fresh=!id;
if(fresh){id=Array.from(crypto.getRandomValues(new Uint8Array(16)),b=>b.toString(16).padStart(2,'0')).join('');put('die-visitor',id);put('die-day1',today());put('die-old',old?1:0);put('die-from',from||(Q.has('join')?'invite':'direct'))}
const n=k=>+get(k)||0,up=k=>{const v=n(k)+1;put(k,v);return v};
let visit=n('die-visits'),match=null,done=0,play=0,wide=0,open=0,touched=Date.now(),late=[];

function post(b){const body=btoa(unescape(encodeURIComponent(JSON.stringify(b))));
  fetch(TO,{method:'POST',headers:{'Content-Type':'text/plain'},body,keepalive:true}).then(r=>{if(r.status>=500)throw 0}).catch(()=>{if(late.length<50)late.push(b)})}
function send(event,p){const again=late;late=[];again.forEach(post);
  post({api_key:KEY,event,distinct_id:(test?'test-':'')+id,timestamp:new Date().toISOString(),properties:{...p,visit,day:today()-(n('die-day1')||today()),from:get('die-from')||'direct',before:get('die-old')==='1',test,$process_person_profile:false,$geoip_disable:true,$ip:'0.0.0.0'}})}
function arrive(){const last=n('die-seen');if(visit&&Date.now()-last<AWAY)return;
  visit=up('die-visits');done=0;put('die-seen',Date.now());
  send('visit',{first:visit===1,away_days:last?Math.round((Date.now()-last)/864e4)/10:null,phone:matchMedia('(pointer:coarse)').matches,saves:get('die-visitor')===id})}

const now=()=>{const g=window.dieGame,m=document.getElementById('menu');return g?{s:g.s,on:g.s.st!=='menu'&&(!!g.vs||m.hidden)}:{on:false}};
function flush(){if(play+open<1)return;const{s}=now(),p={play_s:play,far_s:wide,menu_s:open}; // far_s: how much of play_s was in the far view
  if(match&&s)Object.assign(p,match,{us:s.me,them:s.them,step:match.kind==='lesson'?s.step5+1:null});play=wide=open=0;send('time',p)}
setInterval(()=>{if(document.hidden||Date.now()-touched>IDLE)return;const g=now();if(g.on){play++;if(g.s.far)wide++}else open++;put('die-seen',Date.now());if(play+open>=EVERY)flush()},1000);
for(const k of['pointerdown','pointermove','keydown'])addEventListener(k,()=>{if(Date.now()-n('die-seen')>=AWAY)arrive();touched=Date.now()},{capture:true,passive:true});
document.addEventListener('visibilitychange',()=>{if(document.hidden)flush();else{touched=Date.now();arrive()}});addEventListener('pagehide',flush);

// The game calls this. start: a lesson, warm-up or match began. back: the same match carries on. finish: it was played to the end.
window.track=(what,p={})=>{try{
  if(what==='start'){flush();const real=p.kind!=='lesson'&&p.kind!=='catch';match={kind:p.kind,play_no:up('die-plays')};if(real)match.match_no=up('die-matches');send('start',{...p,...match,again:real&&done>0})}
  else if(what==='back')match={kind:p.kind,play_no:n('die-plays'),match_no:n('die-matches')};
  else if(what==='finish'){flush();if(match&&match.match_no)done++;send('finish',{...p,...match});match=null}
  else send(what,p)}catch(e){}};
arrive();
})();
