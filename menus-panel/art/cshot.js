const S=require('./serve.js');(async()=>{const W=+process.argv[2]||390,H=+process.argv[3]||844,T=process.argv[4]||'c';const{b,pg}=await S.open(null,W,H,1,{hasTouch:true,isMobile:true});pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>m.type()==='error'&&console.log(m.text()));
const n=[],s=async k=>{n.push(k);await pg.screenshot({path:`out/${T}-${k}.png`})};
await pg.click('[data-n=shop]');await pg.waitForTimeout(500);for(const c of['stripes','gold','blue']){await pg.click(`[data-shop="Cup|${c}"]`);await pg.waitForFunction(()=>document.querySelector('.spx.on'),null,{timeout:60000});await pg.waitForTimeout(2500);await s(c);await pg.click('[data-do=untry]');await pg.waitForTimeout(400)}
await pg.click('[data-shop="Boom|watermelon"]');await pg.waitForTimeout(4200);await s('boom');await pg.click('[data-do=untry]');await pg.waitForTimeout(300);await pg.click('[data-n=locker]');await pg.waitForTimeout(700);await pg.click('.lcup');await pg.waitForTimeout(3500);await s('lock');await b.close();
require('child_process').execFileSync('/tmp/m/v/bin/python',['-c',`from PIL import Image
n='${n.join(',')}'.split(',')
o=Image.new('RGB',(5*${W+8},${H}))
for i,k in enumerate(n):o.paste(Image.open(f'out/${T}-{k}.png').convert('RGB'),(i*${W+8},0))
o.save('out/${T}-s0.png')`])})()
