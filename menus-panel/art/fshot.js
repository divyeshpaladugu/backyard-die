const S=require('./serve.js');(async()=>{const W=+process.argv[2]||390,H=+process.argv[3]||844,SC=+process.argv[4]||1,T=process.argv[5]||'f';const{b,pg}=await S.open(null,W,H,SC,{hasTouch:true,isMobile:true});pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>m.type()==='error'&&console.log(m.text()));const n=[],s=async k=>{n.push(k);await pg.screenshot({path:`out/${T}-${k}.png`})};
await pg.click('[data-do=find]');for(const v of[1,2,3]){await pg.click(`[data-find="v|${v}"]`);await pg.waitForFunction(()=>!MOCK.busy);await pg.evaluate(()=>{MOCK.F.need=1e9});await pg.waitForTimeout(v===1?2900:v===2?900:900);if(v===3){await pg.evaluate(()=>MOCK.flick(-22,-160,95));await pg.waitForTimeout(550)}await s(v+'a');await pg.waitForTimeout(700);if(v===3)await s('3s');await pg.click('[data-find=found]');await pg.waitForTimeout(v===2?700:900);await s(v+'b');if(v===1){await pg.waitForTimeout(1400);await s('vs')}else await pg.waitForTimeout(1200);await pg.evaluate(()=>{document.querySelector('#vsf')?.remove();MOCK.home()});await pg.waitForTimeout(300);if(v<3)await pg.click('[data-do=find]')}
await b.close();require('child_process').execFileSync('/tmp/m/v/bin/python',['-c',`from PIL import Image
n='${n.join(',')}'.split(',')
w,h=${W*SC},${H*SC}
o=Image.new('RGB',(len(n)*(w+8),h),'white')
for i,k in enumerate(n):o.paste(Image.open(f'out/${T}-{k}.png').convert('RGB'),(i*(w+8),0))
o.save('out/${T}-s0.png')`])})()
