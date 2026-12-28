"""Makes cup-explosions/index.html, the preview page, out of the browser game: same table, players, toss and shoulder camera,
with the new Backyard and characters, no match rules and no tracking. Run from anywhere: python3 cup-explosions/build.py"""
import re, pathlib
here = pathlib.Path(__file__).parent
s = (here.parent / 'index.html').read_text()
yard = (here.parent / 'yard.js').read_text()

def r(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)

# page: no tracking, no menus, the stage's own controls
r('<title>Backyard die prototype</title>', '<title>Cup explosions</title>')
s = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', s)
s = re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>', '<link rel="stylesheet" href="stage.css">', s)
r('<script src="track.js"></script>\n', '')
r('<script src="qr.min.js"></script>\n', '<script src="fx.js"></script>\n')
r('<script src="https://cdnjs', (here / 'stage.html').read_text() + '<script src="https://cdnjs')
# characters: the painted ones from the full game
r("fetch('chars/'+n+'.bin')", "fetch('chars/'+GUYS[n]+'.bin')")
r("const load=n=>", "const GUYS=['','mullet','blond','backwards-hat','bearded'];const load=n=>")
r("sw=new BA(take(Uint8Array,N*4),4,true),idx=", "sw=new BA(take(Uint8Array,N*4),4,true),uv=new BA(take(Uint16Array,N*2),2,true),idx=")
r("tuck(H,pos,col,si,sw);crew[n]=hire(H,{pos,nor,col,si,sw,idx})", "crew[n]=hire(H,{pos,nor,col,si,sw,idx,uv,n})")
r("return C.geo[team]=g}", "g.setAttribute('uv',A.uv);g.deleteAttribute('color');return C.geo[team]=g}")
r("const m=new THREE.MeshLambertMaterial({vertexColors:true,skinning:true}),bones",
  "const tx=new THREE.TextureLoader().load('chars/'+GUYS[A.n]+'.jpg');tx.encoding=THREE.sRGBEncoding;tx.anisotropy=8;const m=new THREE.MeshLambertMaterial({map:tx,skinning:true}),bones")
r("'sounds/'+n", "'../sounds/'+n")
# all cups are red now
r("mat(z>0?'#d8321f':'#1f5fbf',{side:THREE.DoubleSide})", "mat('#d8321f',{side:THREE.DoubleSide})")
r("mat(z>0?'#a82416':'#174a96')", "mat('#a82416')")
# the toss is steered into the chosen cup, and a sink sets off the explosion instead of scoring
r("S.by=p;S.wind=wind;S.jump=!!jump;", "S.by=p;S.wind=wind;S.jump=!!jump;")
r("if(vs)vsToss();heldBy=null;", "STAGE.aim(S);heldBy=null;")
r("if(p!==ctl){rq=jump?.8:.1;", "if(0){")
r("function settle(dt){", "function settle(dt){trail.length=0;return STAGE.sunk();")
r("function control(dt){", "function control(dt){return;")
r("if(st!=='menu'&&!rp&&(joy||!knowsJoy||teachJoy())", "if(0&&(joy||!knowsJoy||teachJoy())")
r("setTune('match');\n", "\n")
r("moveCups(rp?dt*rp.rate:dt);", "moveCups(dt);STAGE.fx.update(dt);")
r("if(!paused)tick(dt*lessonPace());draw(dt);", "STAGE.frame(dt);")
r("const hot=window.claude&&window.claude.hot;", """// each explosion has one recording, cut to its animation; it starts on the frame the die goes in
let boomNow=null;const boom=async(id,rate=1,start=true)=>{if(boomNow){try{boomNow.stop()}catch(e){}boomNow=null}const k='boom-'+id;if(!bufs[k])files[k]=files[k]||fetch('sounds/'+id+'.mp3').then(r=>r.arrayBuffer()).catch(()=>null);
 if(!start){if(ac)decode(k);return}const at=performance.now(),b=bufs[k]||await decode(k);if(!b||!ac||!sfx||ac.state!=='running')return;const late=(performance.now()-at)/1000*rate;if(late>.3)return;const n=ac.createBufferSource(),g=ac.createGain();n.buffer=b;n.playbackRate.value=rate;g.gain.value=.9;n.connect(g).connect(out);n.start(0,late);boomNow=n;plays[k]=(plays[k]||0)+1;window.boomLate=late};
const STAGE=window.STAGE=makeStage({THREE,scene,die,cam,ren,cups,CUPS,T,CH,HX,HZ,G,R,us,bots,noise,play,sound,call,hint,plunk,begin,next,myToss,tick,draw,
 get st(){return st},set st(v){st=v},get S(){return S},set S(v){S=v},set wait(v){wait=v},set after(v){after=v},set turn(v){turn=v},set leg(v){leg=v},get turn(){return turn},boom,get sfx(){return sfx},set sfx(v){sfx=v;mix()}});
const hot=null;""")
r("const start=d=>{", "const start=d=>{STAGE.boot(yard);requestAnimationFrame(loop);return;")
(here / 'index.html').write_text(s)

def y(a, b):
    global yard
    assert yard.count(a) == 1, a[:60]
    yard = yard.replace(a, b)
y("load('yard/tile.webp',wrap)]).then(([b,things,ground,tile])", "load('yard/tile.webp',wrap),load('yard/leaf.webp',srgb)]).then(([b,things,ground,tile,leaf])")
y(" const tg=geo(H.tuft)", " still(new THREE.Mesh(geo(H.leaf),new THREE.MeshBasicMaterial({map:leaf,vertexColors:true,alphaTest:.5,side:THREE.DoubleSide})));\n const tg=geo(H.tuft)")
(here / 'yard.js').write_text(yard)
