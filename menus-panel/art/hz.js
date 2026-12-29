const S=require('./serve.js');const W=+process.argv[2]||390,H=+process.argv[3]||844,sc=+process.argv[4]||1;(async()=>{const J=[[1,10,0],[1,10,1],[1,1,0],[1,30,0],[1,30,1],[2,10,0],[2,30,0],[2,1,0],[3,10,0],[3,10,1],[3,30,1],[3,1,0]];await Promise.all([0,1,2].map(async()=>{let j;while(j=J.shift()){const[v,n,t]=j;const{b,pg}=await S.open(null,W,H,sc,{hasTouch:true,isMobile:true});await pg.waitForTimeout(300);await pg.evaluate(([v,n])=>{const m=MOCK.me;m.opt.hz=v;m.opt.ppl=n;m.rules=1;localStorage.setItem('die-menus-25',JSON.stringify(m))},[v,n]);await pg.reload();await pg.waitForTimeout(400);await pg.click('[data-n=house]');for(let i=0;i<60;i++){await pg.waitForTimeout(150);if(await pg.evaluate(()=>!document.querySelector('.hzp>img:not(.up)')))break}await pg.waitForTimeout(300);if(t)await pg.evaluate(()=>{const e=document.querySelector('.hzs');e.scrollTop-=e.clientHeight*.95});await pg.waitForTimeout(250);await pg.screenshot({path:`out/z${v}-${n}-${t}.png`});await b.close()}}));
require('child_process').execSync(`/tmp/m/v/bin/python -c "
from PIL import Image
L=['1-10-0','1-10-1','1-1-0','1-30-0','1-30-1','2-10-0','2-30-0','2-1-0','3-10-0','3-10-1','3-30-1','3-1-0']
i=Image.new('RGB',((${W}+10)*6*${sc},(${H}+10)*2*${sc}))
for k,n in enumerate(L):i.paste(Image.open(f'out/z{n}.png').convert('RGB'),(k%6*(${W}+10)*${sc},k//6*(${H}+10)*${sc}))
i.save('out/hz-${W}.png')"`)})()
