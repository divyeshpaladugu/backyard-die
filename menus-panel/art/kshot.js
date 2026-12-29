const S=require('./serve.js');(async()=>{const W=+process.argv[2]||390,H=+process.argv[3]||844,sc=+process.argv[4]||1,T=process.argv[5]||'k';const J=[];for(const v of[1,2,3,4,5])for(const w of[process.argv[6]||'page'])J.push([v,w]);await Promise.all([0,1,2].map(async()=>{let j;while(j=J.shift()){const[v,w]=j;const{b,pg}=await S.open(null,W,H,sc,{hasTouch:true,isMobile:true});await pg.waitForTimeout(500);await pg.evaluate(v=>{MOCK.me.opt.stk=v},v);await pg.evaluate(v=>{localStorage.setItem('die-menus-25',JSON.stringify(MOCK.me))},v);await pg.reload();await pg.waitForTimeout(600);await pg.click('[data-n=cards]');await pg.waitForTimeout(400);if(w==='low')await pg.evaluate(()=>{const s=document.querySelector('#p-cards .scroll');s.scrollTop=9999});if(w==='up')await pg.click('.onc [data-card=pots]');if(w==='no')await pg.evaluate(()=>document.querySelector('.sheet1 [data-card=tramp]').click());await pg.waitForTimeout(500);await pg.screenshot({path:`out/${T}-${v}${w}.png`});await b.close()}}));
require('child_process').execSync(`/tmp/m/v/bin/python -c "
from PIL import Image
W1='${process.argv[6]||'page'}'
L=[Image.open(f'out/${T}-{v}{w}.png').convert('RGB') for w in (W1,) for v in (1,2,3,4,5)];a,h=L[0].size
for q in (0,):
    im=Image.new('RGB',((a+10)*5,h));[im.paste(x,(i*(a+10),0)) for i,x in enumerate(L)];im.save(f'out/${T}-s{q}.png')"`)})()
