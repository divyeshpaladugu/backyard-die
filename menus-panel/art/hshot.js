const S=require('./serve.js');(async()=>{const W=+process.argv[2]||390,H=+process.argv[3]||844,T=process.argv[4]||'h',sc=+process.argv[5]||1;const{b,pg}=await S.open(null,W,H,sc,{hasTouch:true,isMobile:true});pg.on('pageerror',e=>console.log('ERR',e.message));
const n=[],s=async k=>{n.push(k);await pg.screenshot({path:`out/${T}-${k}.png`})};const ok=()=>pg.waitForFunction(()=>![...document.querySelectorAll('[data-bust]')].some(e=>!e.src.startsWith('data')),null,{timeout:40000}).catch(()=>console.log('busts late'));
await pg.evaluate(()=>{MOCK.me.rules=1;MOCK.me.team[0].hat='straw'});await pg.click('[data-n=house]');await pg.waitForTimeout(600);await pg.evaluate(()=>{MOCK.soc('House')});await ok();await s('chat');await pg.click('#p-house [data-h=people]');await pg.waitForTimeout(500);await ok();await s('list');
await pg.click('#sheet [data-h="who|nia"]');await pg.waitForTimeout(2500);await s('nia');await pg.click('#sheet .x');await pg.waitForTimeout(400);await pg.click('#p-house [data-h=people]');await pg.click('#sheet [data-h="who|moe"]');await pg.waitForTimeout(2500);await s('moe');await pg.click('#sheet .x');await pg.waitForTimeout(300);await pg.click('#p-house .warb');await pg.waitForTimeout(600);await pg.evaluate(()=>document.querySelector('#p-house .sb').scrollTop=430);await pg.waitForTimeout(300);await s('war');await b.close();
require('child_process').execFileSync('/tmp/m/v/bin/python',['-c',`from PIL import Image
n='${n.join(',')}'.split(',')
o=Image.new('RGB',(len(n)*${(W+8)*sc},${H*sc}))
for i,k in enumerate(n):o.paste(Image.open(f'out/${T}-{k}.png').convert('RGB'),(i*${(W+8)*sc},0))
o.save('out/${T}-s0.png')`])})()
