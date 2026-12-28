// node five.js TAG [W H]: the Play page in all five places, side by side
const S=require('./serve.js');(async()=>{const T=process.argv[2],W=+process.argv[3]||390,H=+process.argv[4]||844,A=[120,420,820,1320,1920];
await Promise.all(A.map(async(t,i)=>{const{b,pg}=await S.open(null,W,H,2,{hasTouch:true,isMobile:true});await pg.waitForTimeout(500);await pg.evaluate(([t,i])=>{const m=JSON.parse(JSON.stringify(MOCK.me));m.tro=t;localStorage.setItem('die-menus-14',JSON.stringify(m))},[t,i]);await pg.reload();await pg.waitForTimeout(1500);await pg.waitForFunction(()=>!MOCK.busy);await pg.screenshot({path:`out/${T}-${i}.png`});await b.close()}));
require('child_process').execFileSync('/tmp/m/v/bin/python',['-c',`from PIL import Image
o=Image.new('RGB',(5*${W*2+8},${H*2}))
for i in range(5):o.paste(Image.open(f'out/${T}-{i}.png').convert('RGB'),(i*${W*2+8},0))
o.save('out/${T}.png')`])})()
