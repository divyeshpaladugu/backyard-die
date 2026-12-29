const S=require('./serve.js');const W=+process.argv[2]||390,H=+process.argv[3]||844;(async()=>{const{b,pg}=await S.open(null,W,H,1,{hasTouch:true,isMobile:true});await pg.waitForTimeout(400);await pg.evaluate(()=>{MOCK.me.saw=1});await pg.click('[data-ss=open]');await pg.waitForTimeout(500);const N=5;await pg.waitForTimeout(5000);for(let i=0;i<N;i++){await pg.evaluate(([i,N])=>{const e=document.querySelector('.pool .sb');e.scrollTop=(e.scrollHeight-e.clientHeight)*(1-i/(N-1))},[i,N]);await pg.waitForTimeout(350);await pg.screenshot({path:`out/ps${i}.png`})}await b.close();
require('child_process').execSync(`/tmp/m/v/bin/python -c "
from PIL import Image
i=Image.new('RGB',(${W}*5+40,${H}))
for k in range(5):i.paste(Image.open(f'out/ps{k}.png').convert('RGB'),(k*(${W}+10),0))
i.save('out/ps-${W}.png')"`)})()
