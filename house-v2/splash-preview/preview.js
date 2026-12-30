/* The Shop's splash preview: a real toss into a real cup, the splash from the frame the die goes in, and two guys who breathe while they wait and react.
   It plays once per call and never on a loop. Needs three.js r128, cup-explosions/fx.js and cup-explosions/yard.js on the page.
     const p = SplashPreview(box, { base:'splash-preview/', fx:'cup-explosions/', sounds:'sounds/' });
     p.ready.then(() => p.play('twister'));   p.id   p.playing   p.sound = false   p.crew({a:{guy,look}, b:{guy,look}})   p.destroy()
   Distances are feet, the same space as the game: the table is 4 by 8, its top is at 2.5. */
window.SplashPreview=(box,o={})=>{
const base=o.base||'',fxDir=o.fx||'../cup-explosions/',sndDir=o.sounds||'../sounds/',calm=matchMedia('(prefers-reduced-motion: reduce)');
const V=THREE.Vector3,Qn=THREE.Quaternion,PI=Math.PI,T=2.5,HX=2,HZ=4,CH=.62,G=32.2,CUPS=[[-1.62,3.6],[1.62,3.6],[-1.62,-3.6],[1.62,-3.6]],HIT=3;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
const ren=new THREE.WebGLRenderer({antialias:true,powerPreference:'high-performance'});ren.outputEncoding=THREE.sRGBEncoding;ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;
ren.domElement.style.cssText='display:block;width:100%;height:100%';box.appendChild(ren.domElement);
const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(40,1,.1,400);
const pic=(u,flip=true)=>new Promise((y,n)=>new THREE.TextureLoader().load(u,t=>{t.encoding=THREE.sRGBEncoding;t.anisotropy=8;t.flipY=flip;y(t)},undefined,n));
const bytes=u=>fetch(u).then(r=>{if(!r.ok)throw Error(u+' '+r.status);return r.arrayBuffer()});

/* ---------- table, cups and die ---------- */
const cups=CUPS.map(([x,z])=>{const c=new THREE.Group();c.position.set(x,T,z);c.userData={j:0,lvl:1};scene.add(c);return c}),die=new THREE.Group();scene.add(die);
const props=Promise.all([bytes(base+'props.bytes'),pic(base+'props.webp')]).then(([b,map])=>{
  const d=new DataView(b),M={};let p=0;const i32=()=>(p+=4,d.getInt32(p-4,true)),fl=n=>{const a=new Float32Array(b.slice(p,p+n*4));p+=n*4;return a};
  for(let k=i32();k>0;k--){const L=d.getUint8(p++);let s='';for(let i=0;i<L;i++)s+=String.fromCharCode(d.getUint8(p++));const n=i32(),u=d.getUint8(p++),c=d.getUint8(p++),g=M[s]=new THREE.BufferGeometry();
    g.setAttribute('position',new THREE.BufferAttribute(fl(n*3),3));g.setAttribute('normal',new THREE.BufferAttribute(fl(n*3),3));if(u)g.setAttribute('uv',new THREE.BufferAttribute(fl(n*2),2));if(c)fl(n*3);const m=i32();g.setIndex(new THREE.BufferAttribute(new Uint16Array(b.slice(p,p+m*2)),1));p+=m*2}
  const wood=new THREE.MeshLambertMaterial({map}),shiny=()=>new THREE.MeshPhongMaterial({map,shininess:46,specular:0x2c2622});
  const t=new THREE.Mesh(M.table,wood);t.castShadow=t.receiveShadow=true;scene.add(t);
  cups.forEach(c=>{const m=new THREE.Mesh(M.cup,shiny()),w=new THREE.Mesh(M.water,new THREE.MeshPhongMaterial({map,shininess:90,specular:0x8fa6ad}));m.castShadow=m.receiveShadow=true;c.add(m,w);c.userData.water=w;c.userData.m=m;m.userData.map=map})});
// menus: paint the outside of all four cups. The picture is the cup's own strip of props.webp, 1012 by 184 at (1030, 1282)
let cupId='red';const dress=(n,u)=>{cupId=n;return props.then(()=>n==='red'?null:pic(u)).then(t=>{if(cupId!==n){t&&t.dispose();return}if(t){t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;t.repeat.set(2048/1012,2048/184);t.offset.set(-1030/1012,-(2048-1466)/184)}cups.forEach(c=>{const m=c.userData.m,old=m.material.map,U=m.userData;U.plain=U.plain||m.material;if(n==='gold'&&window.goldMat){const g=window.goldMat(t);t.repeat.set(2048/1012,2048/184);g.map=t;m.material=g}else{m.material=U.plain;m.material.map=t||U.map}m.material.needsUpdate=true;if(old!==m.userData.map&&old!==t)old.dispose()})})};let view='toss';
{const g=new THREE.BoxGeometry(1,1,1,6,6,6),p=g.attributes.position,n=g.attributes.normal,a=new V(),b=new V(),r=.15;for(let i=0;i<p.count;i++){a.fromBufferAttribute(p,i);b.copy(a).clampScalar(r-.5,.5-r);a.sub(b).normalize();n.setXYZ(i,a.x,a.y,a.z);b.addScaledVector(a,r);p.setXYZ(i,b.x,b.y,b.z)}
 const q=.25,F=[[[0,0]],[[-q,-q],[0,0],[q,q],[-q,q],[q,-q],[0,0]],[[-q,-q],[q,q]],[[-q,-q],[q,q],[-q,q],[q,-q],[0,0]],[[-q,-q],[0,0],[q,q]],[[-q,-q],[q,q],[-q,q],[q,-q]]],pip=new THREE.MeshLambertMaterial({color:0x1a0f0a}),ball=new THREE.SphereGeometry(1,14,8);
 const m=new THREE.Mesh(g,new THREE.MeshPhongMaterial({color:0xfff8ec,emissive:0x3a352c,shininess:60,specular:0x3a3833}));m.castShadow=true;die.add(m);
 F.forEach((f,i)=>f.forEach(([u,w])=>{const s=new THREE.Mesh(ball,pip),A=i>>1,at=[u,w],z=[.1,.1];at.splice(A,0,(i%2?1:-1)*.497);z.splice(A,0,.02);s.position.set(...at);s.scale.set(...z);die.add(s)}));die.visible=false}
// a soft white streak behind the die, so the eye can follow it
const TN=22,trail=new THREE.Mesh(new THREE.BufferGeometry(),new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,vertexShader:'attribute float a;varying float k;void main(){k=a;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying float k;void main(){gl_FragColor=vec4(1.,.98,.9,k*k*.75);}'}));
{const g=trail.geometry,I=[];g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(TN*6),3));g.setAttribute('a',new THREE.BufferAttribute(Float32Array.from({length:TN*2},(_,i)=>1-(i>>1)/(TN-1)),1));for(let i=0;i<TN-1;i++)I.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);g.setIndex(I);trail.frustumCulled=false;trail.visible=false;scene.add(trail)}
// the plunk itself: a few drops out of the cup, whatever the splash is
const drops=new THREE.InstancedMesh(new THREE.SphereGeometry(1,8,6),new THREE.MeshPhongMaterial({color:0xbfe6f2,emissive:0x2b5a6a,shininess:90,specular:0xffffff}),22);drops.frustumCulled=false;drops.visible=false;scene.add(drops);
const dropV=Array.from({length:22},(_,i)=>{const a=i*2.4,q=.6+((i*37)%10)/10*1.9;return[Math.cos(a)*q,5+((i*53)%10)/10*4.5,Math.sin(a)*q,.028+((i*29)%10)/10*.03]});

/* ---------- the guys ---------- */
const PAR={hips:'root',spine:'hips',chest:'spine',neck:'chest',head:'neck'},up={upperarm:'chest',thigh:'hips',forearm:'upperarm',hand:'forearm',shin:'thigh',foot:'shin'},par=b=>PAR[b]||(b==='root'?null:/^(upperarm|thigh)/.test(b)?up[b.slice(0,-2)]:up[b.slice(0,-2)]+b.slice(-2));
let CL=null;const clips=fetch(base+'clips.json').then(r=>r.json()).then(c=>CL=c);
const bodies={},body=g=>bodies[g]||(bodies[g]=bytes((o.guys||base+'guys/')+g+'.bin').then(b=>{const h=new DataView(b).getUint32(0,true),K=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,h))),N=K.v,A=THREE.BufferAttribute;let at=4+h;const t=(F,c)=>{const a=new F(b,at,c);at+=a.byteLength;return a},q=new THREE.BufferGeometry();
  q.setAttribute('position',new A(t(Float32Array,N*3),3));const no=t(Int8Array,N*4);t(Uint8Array,N*4);q.setAttribute('normal',new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(no,4),3,0,true));q.setAttribute('skinIndex',new A(t(Uint8Array,N*4),4));q.setAttribute('skinWeight',new A(t(Uint8Array,N*4),4,true));q.setAttribute('uv',new A(t(Uint16Array,N*2),2,true));q.setIndex(new A(t(Uint16Array,K.i),1));return{q,K}}));
// where they stand: a is behind the cup it goes in, b is his partner. The die comes from our end, over the camera
const SPOT={a:{x:2.02,z:-5.35,turn:-.1,phase:0},b:{x:-1.5,z:-5.3,turn:.2,phase:1.7}},guys={};
const hire=(k,w)=>{const s=SPOT[k],me=guys[k]=guys[k]||{k,s,g:new THREE.Group()};if(!me.g.parent)scene.add(me.g);me.g.position.set(s.x,0,s.z);me.g.rotation.y=s.turn;const want=w.guy+'|'+w.look;if(me.want===want)return me.job;me.want=want;
  return me.job=Promise.all([body(w.guy),pic((o.looks||base+'guys/')+w.guy+'-'+w.look+'.jpg')]).then(([{q,K},map])=>{if(me.want!==want)return;if(me.m){me.g.remove(me.m);me.m.material.map.dispose()}
    const B={},rest=b=>new V(...K.rest[b][0]);K.bones.forEach(b=>{const x=B[b]=new THREE.Bone();x.position.copy(rest(b));if(b!=='root'){x.position.sub(rest(par(b)));B[par(b)].add(x)}});
    const L=K.bones.map(b=>B[b]),m=new THREE.SkinnedMesh(q,new THREE.MeshLambertMaterial({map,skinning:true}));m.frustumCulled=false;m.castShadow=true;m.add(B.root);m.bind(new THREE.Skeleton(L,K.bones.map(b=>new THREE.Matrix4().makeTranslation(...K.rest[b][0].map(v=>-v)))),new THREE.Matrix4());m.scale.setScalar(3);me.g.add(m);
    const dir=b=>new V(...K.rest[b][1]).sub(rest(b)).normalize();Object.assign(me,{m,B,K,hip:B.hips.position.clone(),chest:B.chest.position.clone(),d:{uL:dir('upperarm.L'),fL:dir('forearm.L'),uR:dir('upperarm.R'),fR:dir('forearm.R')}})})};

// Whole-body attitudes on top of the standing clip. u and f: where the upper arm and the forearm point (his left is +x, forward +z), w: how much.
// lean: back is minus. low: how far the hips drop. yaw: turning away. hop: off the ground. jig: shaking, as in laughing.
const arm=(u,f,w=1)=>({u,f,w}),DOWN=arm([.35,-.93,0],[.25,-.95,.2],0),mir=a=>({u:[-a.u[0],a.u[1],a.u[2]],f:[-a.f[0],a.f[1],a.f[2]],w:a.w}),both=a=>({L:a,R:mir(a)});
const A={
 still:{L:DOWN,R:mir(DOWN)},
 brace:{...both(arm([.55,-.62,.55],[.1,.35,.93])),lean:.16,low:.16},
 cover:{L:arm([.35,.18,.92],[-.72,.68,.12]),R:arm([-.4,.3,.88],[.66,.75,.02]),lean:-.24,low:.3,yaw:.25,duck:.35},
 recoil:{L:arm([.75,-.15,.64],[.2,.72,.66]),R:arm([-.7,.0,.7],[-.18,.8,.57]),lean:-.3,low:.16,yaw:-.12},
 head:{...both(arm([.86,.42,.26],[-.68,.73,-.1])),lean:-.13},
 headOne:{L:arm([.86,.42,.26],[-.68,.73,-.1]),R:arm([-.5,-.8,.3],[-.15,-.1,.98],.8),lean:-.12},
 drip:{...both(arm([.72,-.66,.12],[.62,-.58,.52])),lean:.12,low:.05},
 point:{L:arm([.42,-.85,.2],[-.3,-.2,.93],.8),R:arm([-.3,.5,.81],[-.16,.74,.65]),lean:-.1,yaw:.05},
 cheer:{...both(arm([.42,.9,.1],[.12,.98,.12])),lean:-.08},
 laugh:{L:arm([.3,-.86,.4],[-.82,-.25,.5]),R:arm([-.4,-.72,.55],[.55,.05,.83]),lean:.2,low:.07,jig:1},
 hold:{L:arm([.62,.36,.7],[-.52,.82,.24]),R:arm([-.62,.36,.7],[.52,.82,.24]),lean:.26,low:.3},
 hat:{L:arm([.8,.5,.3],[-.66,.75,-.02]),R:arm([-.55,-.25,.8],[.25,.75,.6]),lean:.2,low:.26,yaw:.2},
 shield:{L:arm([.45,.25,.86],[-.75,.65,.1]),R:arm([-.45,-.85,.2],[-.3,-.9,.3],.6),lean:-.12,low:.1,yaw:-.1},
 clap:{...both(arm([.34,-.5,.8],[-.36,.3,.88])),lean:.02,clap:1}};
// what each guy does, in seconds after the die goes in: [when, attitude, how fast, where he looks: fx, up, cup, self, mate, cam]
const DO={
 'cannonball':{a:[[.03,'cover',.11,'cup'],[.95,'drip',.3,'self'],[1.75,'drip',.3,'cam']],b:[[.12,'recoil',.16,'up'],[1.1,'laugh',.3,'mate']],up:[[0,0],[.22,6],[.6,6.4],[1.1,.5]]},
 'game-day':{a:[[.03,'recoil',.11,'cup'],[.55,'head',.3,'up']],b:[[.08,'recoil',.13,'up'],[.75,'clap',.25,'up']],up:[[0,0],[.35,6.5],[1.2,6],[2.4,1.5]]},
 'watermelon':{a:[[.05,'recoil',.16,'cup'],[.58,'cover',.09,'cup'],[1.35,'drip',.3,'self']],b:[[.12,'point',.22,'cup'],[.6,'shield',.1,'cup'],[1.45,'laugh',.3,'mate']],up:[[0,1],[.6,1.5],[.9,4],[1.6,0]]},
 'roman-candle':{a:[[.03,'recoil',.12,'cup'],[.5,'head',.25,'up']],b:[[.1,'recoil',.15,'up'],[.75,'point',.25,'up']],up:[[0,0],[.4,6],[1.5,6.5],[2.2,3]]},
 'dice-storm':{a:[[.03,'cover',.11,'cup'],[1.35,'hold',.25,'cup'],[2.35,'drip',.3,'self']],b:[[.15,'shield',.15,'up'],[1.2,'hold',.2,'self']],up:[[0,0],[.35,5.5],[1.2,5],[2.2,0]]},
 'twister':{a:[[.06,'recoil',.15,'cup'],[.4,'hat',.22,'up'],[1.9,'headOne',.3,'up']],b:[[.2,'recoil',.2,'up'],[.6,'hold',.25,'up'],[1.95,'head',.3,'up']],up:[[0,0],[.5,5],[1.7,6],[2.4,8]],wind:1},
 'flamingo':{a:[[.03,'recoil',.12,'cup'],[.45,'head',.25,'cup'],[1.42,'cover',.1,'up'],[1.95,'headOne',.25,'up']],b:[[.15,'point',.2,'cup'],[.9,'laugh',.25,'cup'],[1.5,'point',.2,'up']],up:[[0,1],[.6,2.2],[1.42,2.4],[2.4,8.5]]},
 'lights-out':{a:[[.06,'brace',.12,'self'],[.5,'recoil',.12,'cup'],[.95,'head',.3,'up']],b:[[.08,'brace',.12,'mate'],[.54,'recoil',.14,'up'],[1.05,'cheer',.3,'up']],up:[[0,0],[.5,1],[.9,6],[1.7,6.5],[2.4,4]]}};
const NUM=['lean','low','yaw','hop','jig','duck','clap'],flatA=p=>[...p.L.u,...p.L.f,p.L.w,...p.R.u,...p.R.f,p.R.w,...NUM.map(k=>p[k]||0)],FLAT=Object.fromEntries(Object.entries(A).map(([k,p])=>[k,flatA(p)]));
const back=(x)=>{x=clamp(x);return x<1?1+2.0*(x-1)**3+1.0*(x-1)**2:1}; // goes a little past and settles
const q1=new Qn(),q2=new Qn(),q3=new Qn(),v1=new V(),v2=new V(),eu=new THREE.Euler();
const at=(b,q)=>b.quaternion.multiply(q),turnBy=(b,x,y,z)=>at(b,q1.setFromEuler(eu.set(x,y,z)));
const clipTo=(me,c,s,w)=>{const C=CL.clips[c],n=C.rot.length-1,f=C.loop||c==='idle'?((s*30)%n+n)%n:clamp(s*30,0,n-.001),i=Math.floor(f),k=f-i;me.K.bones.forEach((b,j)=>{q1.fromArray(C.rot[i][j]);q2.fromArray(C.rot[Math.min(n,i+1)][j]);q1.slerp(q2,k);w>=1?me.B[b].quaternion.copy(q1):me.B[b].quaternion.slerp(q1,w)});v1.fromArray(C.hips[i]).lerp(v2.fromArray(C.hips[Math.min(n,i+1)]),k).add(me.hip);w>=1?me.B.hips.position.copy(v1):me.B.hips.position.lerp(v1,w)};
const worldOf=(b,q)=>{q.identity();for(let x=b;x&&x.isBone;x=x.parent)q.premultiply(x.quaternion);return q};
const aim=(me,b,rest,dir,w)=>{if(w<.001)return;worldOf(b.parent,q2).invert();q3.setFromUnitVectors(rest,v1.set(...dir).normalize());q2.multiply(q3);b.quaternion.slerp(q2,w)};
const glance=(k,t)=>{const s=t/3.4+SPOT[k].phase*3.1,i=Math.floor(s),L=['cam','cup','cam','mate','cam'],p=L[((i*7)%L.length+L.length)%L.length],q=L[((i*7+7)%L.length+L.length)%L.length];return[p,q,ease(.86,1,s-i)]};
const target=(n,k,t,id)=>{const c=CUPS[HIT];if(n==='cam')return cam.position.toArray();if(n==='mate')return k==='a'?[SPOT.b.x,4.9,SPOT.b.z]:[SPOT.a.x,4.9,SPOT.a.z];
  if(n==='self'){const s=SPOT[k];return[s.x+Math.sin(s.turn)*1.6,2.9,s.z+Math.cos(s.turn)*1.6]}if(n==='die')return die.position.toArray();const U=id&&DO[id].up;let y=.4;if(n==='up'&&U){for(let i=1;i<U.length;i++)if(t>=U[i-1][0])y=mix(U[i-1][1],U[i][1],ease(U[i-1][0],U[i][0],t))}return[c[0]*.9,T+CH+y,c[1]+.5]};
function posed(me,s,clock,id){if(!me.m)return;const k=me.k,B=me.B,ph=me.s.phase,live=calm.matches?0:1,run=id&&s!==null,D=run?DO[id][k]:[];
  clipTo(me,'idle',clock*live*.92+ph,1);B.chest.position.copy(me.chest);
  // breath: chest up and out, shoulders with it
  const br=Math.sin(clock*1.75+ph*2)*live;turnBy(B.chest,-.022*br,0,0);B.chest.position.y+=.0055*br;B['upperarm.L'].quaternion.multiply(q1.setFromEuler(eu.set(0,0,.02*br)));B['upperarm.R'].quaternion.multiply(q1.setFromEuler(eu.set(0,0,-.02*br)));
  let p=FLAT.still.slice(),look=glance(k,clock*live),G_=target(look[0],k,s,id).map((v,i)=>mix(v,target(look[1],k,s,id)[i],look[2])),lw=.75;
  if(run){const w=ease(-FLY-.5,-FLY-.2,s);G_=G_.map((v,i)=>mix(v,target(die.visible&&s<0?'die':'cup',k,s,id)[i],w));
    {const g=ease(-.55,-.1,s);p=p.map((v,i)=>mix(v,FLAT.brace[i],g*.55))} // they see it coming
    const end=EV.len+.05;for(const[t0,n,d,to]of[...D,[end,'still',.5,'cup']]){if(s<t0)break;const e=back((s-t0)/(d*1.6)),g=ease(0,1,(s-t0)/(d*1.3));p=p.map((v,i)=>mix(v,FLAT[n][i],e));const P=target(to,k,s,id);G_=G_.map((v,i)=>mix(v,P[i],g))}
    if(s>end){const g=ease(end+.2,end+1,s),P=target(look[0],k,s,id);G_=G_.map((v,i)=>mix(v,P[i],g))}lw=1}
  const num=n=>p[14+NUM.indexOf(n)],wind=run&&DO[id].wind?ease(.15,.6,s)*(1-ease(1.8,2.3,s)):0,jig=num('jig')*Math.sin(s*24+ph),cl=num('clap'),shiver=wind*Math.sin(s*31+ph*2);
  // hips drop with the knees, so the feet stay where they are
  const low=clamp(num('low'),0,.6),a=Math.acos(1-low*.3/.58);B.hips.position.y-=low*.3;for(const S of['L','R']){turnBy(B['thigh.'+S],-a,0,0);turnBy(B['shin.'+S],a*2,0,0);turnBy(B['foot.'+S],-a,0,0)}
  const lean=num('lean')+.03*jig+.02*shiver+wind*.06;turnBy(B.spine,lean*.6,num('yaw')*.5,0);turnBy(B.chest,lean*.5+.025*jig,num('yaw')*.5,.03*shiver);B.chest.position.y+=.006*jig;
  // head to where he is looking
  const y=me.g.rotation.y,hx=G_[0]-me.s.x,hz=G_[2]-me.s.z,cx=Math.cos(y)*hx-Math.sin(y)*hz,cz=Math.sin(y)*hx+Math.cos(y)*hz,ya=clamp(Math.atan2(cx,cz)-num('yaw'),-1.15,1.15)*lw,pi=clamp(Math.atan2(4.75-G_[1],Math.hypot(cx,cz)),-.85,.7)*lw-lean*.7+num('duck');
  turnBy(B.chest,pi*.1,ya*.18,0);turnBy(B.neck,pi*.35,ya*.3,0);turnBy(B.head,pi*.55,ya*.52,.03*jig);
  for(const[S,i,s0]of[['L',0,1],['R',7,-1]]){const w=clamp(p[i+6]),c=cl*(.5+.5*Math.sin(s*21)),u=p.slice(i,i+3),f=p.slice(i+3,i+6);f[0]+=s0*c*.5;f[1]+=.05*shiver+.04*jig;u[1]+=.04*shiver;aim(me,B['upperarm.'+S],me.d['u'+S],u,w);aim(me,B['forearm.'+S],me.d['f'+S],f,w)}
  me.g.position.y=0}

/* ---------- the toss, the splash and the sound ---------- */
const fx=makeFx({THREE,scene,cam,cups,die,CUPS,T,CH,HX,HZ});
const from=new V(.35,5.9,6.6),goal=new V(CUPS[HIT][0],T+CH-.02,CUPS[HIT][1]),PEAK=9.1,VY=Math.sqrt(2*G*(PEAK-from.y)),FLY=VY/G+Math.sqrt(2*(PEAK-goal.y)/G),LEAD=FLY+.12;
const path=(t,v)=>v.set(mix(from.x,goal.x,t/FLY),from.y+VY*t-G*t*t/2,mix(from.z,goal.z,t/FLY));
let EV=fx.LIST[0],s=null,clock=0,hit=false,id=null,done=[],seed=o.seed,plunk=9;
let ac=null,buf={},wire=null,playing=null,sound=o.sound!==false;
const load=n=>buf[n]||(buf[n]=bytes(n).then(b=>new Promise((y,e)=>ac.decodeAudioData(b,y,e))).catch(()=>null));
const wake=()=>{const C=window.AudioContext||window.webkitAudioContext;if(!C)return;if(!ac){ac=new C();wire=ac.createDynamicsCompressor();wire.connect(ac.destination)}if(ac.state!=='running')ac.resume().catch(()=>{})};
const say=(n,when,vol,off=0,len)=>load(n).then(b=>{if(!b||!sound||ac.state!=='running')return null;const t=when(),x=ac.createBufferSource(),g=ac.createGain();x.buffer=b;g.gain.value=vol;x.connect(g).connect(wire);const late=Math.max(0,ac.currentTime-t);if(late>.4)return null;len?x.start(Math.max(ac.currentTime,t),off+late,len-late):x.start(Math.max(ac.currentTime,t),off+late);return x});
let sounds=[],run=0;const hush=()=>{sounds.forEach(p=>p.then(x=>{try{x&&x.stop()}catch(e){}}));sounds=[]};
// the splash's sound is booked ahead for the moment the die goes in, so the two start together
const book=()=>{hush();if(!ac||!sound)return;const mine=run,t0=ac.currentTime-(s+LEAD),A=n=>()=>mine===run?ac.currentTime-(s+LEAD)+n:-9;sounds=[say(fxDir+'sounds/'+id+'.mp3',A(LEAD),.9),...(o.hits?[say(o.hits.url,A(LEAD),o.hits.vol||.8,o.hits.at,o.hits.len)]:[])]};
function reset(){fx.stop();for(const c of cups){c.userData.j=0;c.userData.lvl=1}die.visible=trail.visible=drops.visible=false;hit=false;plunk=9}
function play(n){if(n)id=n;EV=fx.LIST.find(e=>e.id===id);reset();run++;s=-LEAD;if(sound)wake();book();kick();return new Promise(y=>{done.forEach(f=>f(false));done=[y]})}
const spin=[7.3,5.1,3.7],pos=new V(),p2=new V(),side=new V(),see=new V(),mtx=new THREE.Matrix4(),noQ=new Qn(),sc=new V();
function step(dt){clock+=dt;if(s!==null){const s0=s;s+=dt;
    if(s>=-FLY&&s<0){const t=s+FLY;die.visible=true;path(t,die.position);die.rotation.set(spin[0]*t,spin[1]*t,spin[2]*t);die.scale.setScalar(mix(.24,.36,ease(0,.7,t/FLY)));trail.visible=true;const P=trail.geometry.attributes.position;for(let i=0;i<TN;i++){const q=Math.max(0,t-i*.011);path(q,pos);path(q+.01,p2).sub(pos);side.crossVectors(p2,see.copy(cam.position).sub(pos)).normalize().multiplyScalar(.13*(1-i/TN));P.setXYZ(i*2,pos.x+side.x,pos.y+side.y,pos.z+side.z);P.setXYZ(i*2+1,pos.x-side.x,pos.y-side.y,pos.z-side.z)}P.needsUpdate=true}
    if(s>=0&&!hit){hit=true;trail.visible=false;plunk=0;cups[HIT].userData.j=1;cups[HIT].userData.lvl=.7;fx.play(id,HIT,{colors:o.colors||['#c8102e','#ffffff'],near:false,...(seed?{seed}:{})});if(s>0)fx.update(s)}
    else if(hit)fx.update(dt);
    if(s>EV.len+1.15){s=null;const d=done;done=[];d.forEach(f=>f(true))}}
  if(s===null&&die.visible){} // the die stays in the cup until the next toss
  if(hit){const u=cups[HIT].userData;die.visible=true;const y=T+cups[HIT].position.y-T+.16+(.52-.1)*u.lvl;die.position.set(CUPS[HIT][0]+.02,y+.03*Math.sin(clock*5),CUPS[HIT][1]);die.scale.setScalar(.26);die.rotation.set(.35+.05*Math.sin(clock*3),.6,.2)}
  cups.forEach((c,i)=>{const u=c.userData;if(u.j>0)u.j=Math.max(0,u.j-dt*1.4);c.position.y=T+Math.abs(Math.sin(u.j*9))*u.j*.3;if(u.water){u.water.position.y=.1+(.52-.1)*u.lvl;u.water.scale.setScalar(.84+.16*u.lvl)}});
  plunk+=dt;drops.visible=plunk<.75;if(drops.visible){dropV.forEach(([x,y,z,r],i)=>{const t=plunk,k=r*(1-ease(.5,.75,t));drops.setMatrixAt(i,mtx.compose(pos.set(goal.x+x*t*1.1,Math.max(T+.02,goal.y+y*t-G*t*t/2),goal.z+z*t*1.1),noQ,sc.set(k,k*1.3,k)))});drops.instanceMatrix.needsUpdate=true}
  for(const k in guys)posed(guys[k],s,clock,s===null?null:id)}
// one camera, over the tosser's shoulder. It opens up as the splash rises and settles back
const lookA=new V(.75,4.85,-3.6),lookB=new V(.85,6.75,-3.6),L=new V();
function frame(){const w=s===null?0:ease(-.05,.5,s)*(1-ease(EV.len-.1,EV.len+.8,s)),W=box.clientWidth,H=box.clientHeight,tall=W/H;if(view==='cups'){const f=clamp(.8/tall,1,1.5);cam.position.set(.25*f,2.5+4.1*f,3.4+5.4*f);cam.fov=50;cam.aspect=tall;cam.lookAt(L.set(0,2.95,.2));cam.updateProjectionMatrix();return}cam.position.set(.85,5.9,9.3);L.copy(lookA).lerp(lookB,w);cam.fov=mix(39,49,w)*(tall<.62?1:clamp(.62/tall,.8,1)**.3);cam.aspect=tall;cam.lookAt(L);cam.updateProjectionMatrix()}
let W0=0,H0=0,raf=0,last=0,dead=false,ok=false;
const size=()=>{const w=box.clientWidth,h=box.clientHeight;if(w&&h&&(w!==W0||h!==H0)){W0=w;H0=h;ren.setPixelRatio(Math.min(2,devicePixelRatio||1));ren.setSize(w,h,false)}};
const draw=()=>{size();frame();ren.render(scene,cam)};
const loop=n=>{raf=0;if(dead||o.manual)return;if(!document.hidden&&box.clientWidth){const dt=Math.min(.05,(n-last)/1000||0);if(s!==null||n-last>30){last=n;step(dt);draw()}}raf=requestAnimationFrame(loop)};
const kick=()=>{if(!raf&&ok&&!dead&&!o.manual){last=performance.now();raf=requestAnimationFrame(loop)}};
const crew=c=>Promise.all(Object.entries(c).map(([k,w])=>hire(k,w)));
const ready=Promise.all([buildYard(scene,ren),props,clips,crew(o.crew||{a:{guy:'bearded',look:'flannel'},b:{guy:'backwards-hat',look:'rugby'}})]).then(()=>{ok=true;step(0);draw();kick()});
return{ready,play,dress,set view(v){view=v},stop(){run++;s=null;hush();reset();done.forEach(f=>f(false));done=[]},crew,wake,scene,cam,ren,fx,guys,step,draw,LEAD,LIST:fx.LIST,get id(){return id},get s(){return s},get playing(){return s!==null},get heard(){return ac&&ac.state},get sound(){return sound},set sound(v){sound=v;if(!v)hush()},
 destroy(){dead=true;cancelAnimationFrame(raf);hush();if(ac)ac.close();ren.dispose();ren.forceContextLoss();ren.domElement.remove()}}};
