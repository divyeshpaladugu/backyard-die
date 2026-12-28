// node pages.js OUT WxH place[,place] page[,page] [plain]  -> the real pages, with the proposed code changes patched in on the fly
const fs=require('fs'),S=require('/tmp/m/r2/serve.js'),D='/tmp/bg/final/',R='/tmp/m/r2/site/';
const [,,out,wh,pl,pgs,plain]=process.argv,[w,h]=wh.split('x').map(Number),TRO={'backyard':120,'frat-house':420,'tailgate':900,'beach':1500,'rooftop':2100};
const css=fs.readFileSync(D+'style.css','utf8').replace(/url\(([\w.-]+\.(jpg|webp))\)/g,(m,f,e)=>`url(data:image/${e=='jpg'?'jpeg':e};base64,${fs.readFileSync(D+f).toString('base64')})`)+'#optb,.optb,#opt{display:none!important}';
let g=fs.readFileSync(R+'guys.js','utf8'),a=fs.readFileSync(R+'app.js','utf8');const rep=(s,x,y)=>{if(!s.includes(x))throw Error('no '+x.slice(0,50));return s.replace(x,y)};
if(!plain){g=fs.readFileSync(D+'lights.js','utf8')+g;
g=rep(g,'return stages[id] = { s, cam, guys: [] };','const edge = new THREE.DirectionalLight(0, 0); edge.position.set(-6, 4, -6); s.add(edge); return stages[id] = { s, cam, guys: [], L: [s.children[0], sun, rim, edge] };');
g=rep(g,'const c = st.cam; c.fov','if (v.light) { const [h, k, e] = v.light, [H_, S_, R_, E_] = st.L; H_.color.setHex(h[0]); H_.groundColor.setHex(h[1]); H_.intensity = h[2]; S_.color.setHex(k[0]); S_.intensity = k[1]; for (const q of [R_, E_]) { q.color.setHex(e[0]); q.intensity = e[1]; } } const c = st.cam; c.fov');
a=rep(a,"Math.max(4.35, 4.35 / (q.width / q.height)); add('p', q, { y","Math.max(4.35, 4.62 / (q.width / q.height)); add('p', q, { light: PLAY_LIGHT[arenaOf(me.tro).n], y");
a=rep(a,"[{ x: -1.06, turn: .22 }, { x: 1.06, turn: -.22, z: -.3 }]) }); }","[{ x: -1.07, turn: .22 }, { x: 1.03, turn: -.22, z: -.3 }]) }); }");}
const go={play:[],cards:['[data-tab="2"]','[data-seg=Cards]'],guys:['[data-tab="2"]','[data-seg=Guys]'],style:['[data-tab="2"]','[data-seg=Style]'],shop:['[data-tab="0"]'],friends:['[data-do=friends]']};
(async()=>{for(const p of pl.split(','))for(const k of pgs.split(',')){const{b,pg}=await S.open(null,w,h,+(process.env.DPR||1),{hasTouch:true,isMobile:true});
await pg.route('**/guys.js',r=>r.fulfill({contentType:'text/javascript',body:g}));await pg.route('**/app.js',r=>r.fulfill({contentType:'text/javascript',body:a}));await pg.waitForTimeout(300);
await pg.evaluate(t=>{MOCK.me.tro=t;localStorage.setItem('die-menus-10',JSON.stringify(MOCK.me))},TRO[p]);await pg.reload();await pg.addStyleTag({content:css});await pg.waitForTimeout(1000);await pg.waitForFunction(()=>!MOCK.busy);
for(const q of go[k]){await pg.click(q,{timeout:4000});await pg.waitForTimeout(600)}if(process.env.SCROLL)await pg.evaluate(y=>document.querySelectorAll('#p-shop .scroll').forEach(e=>e.scrollTop=y),+process.env.SCROLL);await pg.waitForTimeout(400);await pg.screenshot({path:`${D}${out}-${p}-${k}.png`});await b.close()}})().catch(e=>{console.log(e.message.slice(0,300));process.exit(1)})
