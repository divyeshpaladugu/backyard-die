const S=require('./serve.js');(async()=>{const J=[];for(const s of[[390,844],[360,640]])for(const v of[1,2,3])J.push([...s,v]);await Promise.all([0,1,2].map(async()=>{let j;while(j=J.shift()){const[W,H,v]=j;const{b,pg}=await S.open(null,W,H,1,{hasTouch:true,isMobile:true});await pg.waitForTimeout(600);await pg.click(`.pv [data-opt="pst|${v}"]`);await pg.waitForTimeout(1500);await pg.screenshot({path:`out/p${v}-${W}.png`});await b.close()}}));
require('child_process').execSync(`/tmp/m/v/bin/python -c "
from PIL import Image
i=Image.new('RGB',(2290,844));o=0
for w in(390,360):
  for v in(1,2,3):x=Image.open(f'out/p{v}-{w}.png').convert('RGB');i.paste(x,(o,0));o+=w+10
i.save('out/p.png')"`)})()
