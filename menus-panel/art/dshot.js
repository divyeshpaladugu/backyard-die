const S=require('./serve.js');(async()=>{const W=+process.argv[2]||390,H=+process.argv[3]||844,T=process.argv[4]||'d',sc=+process.argv[5]||1;const{b,pg}=await S.open(null,W,H,sc,{hasTouch:true,isMobile:true});
const go=async o=>{await pg.evaluate(o=>{const m=JSON.parse(JSON.stringify(MOCK.me));Object.assign(m.opt,o.opt||{});delete o.opt;Object.assign(m,o);localStorage.setItem('die-menus-22',JSON.stringify(m))},o);await pg.reload();await pg.waitForTimeout(1000);await pg.waitForFunction(()=>!MOCK.busy)};const n=[],s=async k=>{n.push(k);await pg.screenshot({path:`out/${T}-${k}.png`})};
await pg.waitForTimeout(500);
await go({opt:{daily:'todo'}});await s('play');await pg.click('.dayb');await pg.waitForTimeout(500);await s('todo');
await go({step:2,opt:{daily:'ready'}});await pg.evaluate(()=>MOCK.day_());await pg.waitForTimeout(500);await s('ready');await pg.click('.dcp');await pg.waitForTimeout(430);await s('mid');await pg.waitForTimeout(1300);await s('got');
await go({step:6,saw:1,opt:{daily:'ready'}});await pg.evaluate(()=>MOCK.day_());await pg.waitForTimeout(500);await s('seven');await pg.keyboard.press('Escape');
await pg.click('[data-ss=open]');await pg.waitForTimeout(700);await s('season');for(const[k,y]of[['top',0],['bottom',99999]]){await pg.evaluate(y=>document.querySelector('#sheet .sb').scrollTop=y,y);await pg.waitForTimeout(150);await s(k)}
await go({opt:{pass:'yes',daily:'got'},pts:1830});await pg.click('[data-ss=open]');await pg.waitForTimeout(700);await s('full');await b.close();
require('child_process').execFileSync('/tmp/m/v/bin/python',['-c',`from PIL import Image
n='${n.join(',')}'.split(',')
for p in range(0,len(n),5):
    o=Image.new('RGB',(5*${(W+8)*sc},${H*sc}))
    for i,k in enumerate(n[p:p+5]):o.paste(Image.open(f'out/${T}-{k}.png').convert('RGB'),(i*${(W+8)*sc},0))
    o.save(f'out/${T}-s{p//5}.png')`])})()
