// films each cup explosion from its own preview page, one stepped frame at a time
const{chromium}=require('playwright'),fs=require('fs');const R='/tmp/boom/cup-explosions';
(async()=>{const ids=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const pg=await(await b.newContext({viewport:{width:390,height:660},deviceScaleFactor:1.5})).newPage();pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.route('**/*',r=>{const u=new URL(r.request().url());if(/three(\.min)?\.js$/.test(u.pathname))return r.fulfill({contentType:'text/javascript',body:fs.readFileSync('/tmp/m/package/build/three.min.js')});if(u.hostname!=='localhost')return r.abort();const f=R+(u.pathname==='/'?'/index.html':decodeURIComponent(u.pathname));return fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404,body:''})});
await pg.goto('http://localhost/');await pg.waitForFunction(()=>!document.getElementById('wait'),null,{timeout:60000});
await pg.evaluate(()=>{window.requestAnimationFrame=()=>0;const p=STAGE.fx.play;STAGE.fx.play=(...a)=>{window.sunkAt=1;return p.apply(STAGE.fx,a)}});await pg.waitForTimeout(800);
for(const id of ids){fs.mkdirSync('bf/'+id,{recursive:true});
const n=await pg.evaluate(async id=>{window.sunkAt=0;STAGE.id=id;STAGE.go();let i=0;const old=STAGE.g.draw;STAGE.g.draw=()=>{};while(!window.sunkAt&&i++<900)STAGE.frame(1/60);STAGE.g.draw=old;return i},id);
for(let k=0;k<42;k++){const d=await pg.evaluate(k=>{STAGE.frame(k?1/15:0);return document.querySelector('#gl').toDataURL('image/jpeg',.9)},k);fs.writeFileSync(`bf/${id}/${String(k).padStart(2,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}console.log(id,n)}
await b.close()})()
