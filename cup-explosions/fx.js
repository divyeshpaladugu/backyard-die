/* Cup explosions. Each one is a function that gets the cup's mouth and hands back an update(t, dt), t in seconds since the die went in.
   Rules they all keep: over within 2.6 seconds, nothing left behind, no change to the camera, and the same length for everyone.
   Every random number comes from one seed, so both phones in a match see the same thing.
   Built from solid little shapes drawn as instances: one draw call per kind of piece. Distances are feet. */
window.makeFx=({THREE,scene,cam,cups,die,CUPS,T,CH,HX,HZ})=>{
const V=THREE.Vector3,G=32,TOP=T+CH,PI=Math.PI,TAU=PI*2;
const col=c=>new THREE.Color(c).convertSRGBToLinear(),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
let seed=1;const R=(a=1,b)=>{seed=(seed*16807)%2147483647;const q=seed/2147483647;return b===undefined?q*a:a+q*(b-a)},pick=a=>a[Math.floor(R()*a.length)];
const lam=(c,o)=>new THREE.MeshLambertMaterial({color:col(c),...o}),paint=o=>new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide,...o}),lit=o=>new THREE.MeshBasicMaterial({color:0xffffff,...o});
const root=new THREE.Group();scene.add(root);
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=4;return t};

// Several shapes in one, painted by corner. parts: [geometry, color or (x,y,z)=>color, x,y,z, rx,ry,rz, sx,sy,sz]
function merge(parts){const P=[],N=[],K=[];
  for(const[g0,c,x=0,y=0,z=0,a=0,b=0,d=0,sx=1,sy=sx,sz=sx]of parts){const g=g0.index?g0.toNonIndexed():g0.clone(),p0=g.attributes.position,k0=[];
    for(let i=0;i<p0.count;i++)k0.push(col(typeof c==='function'?c(p0.getX(i),p0.getY(i),p0.getZ(i)):c));
    g.applyMatrix4(new THREE.Matrix4().compose(new V(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(a,b,d)),new V(sx,sy,sz)));
    P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);for(const k of k0)K.push(k.r,k.g,k.b)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));return g}
const ball=(r,n=10)=>new THREE.SphereGeometry(r,n,Math.max(6,n-2)),box=(a,b,c)=>new THREE.BoxGeometry(a,b,c),cyl=(a,b,h,n=12,o=false)=>new THREE.CylinderGeometry(a,b,h,n,1,o);

// A bag of identical pieces that fly, bounce and shrink away.
const WHITE=col('#ffffff'),M=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler(),P=new V(),S=new V(),UP=new V(0,1,0),D=new V();
function bag(geo,mat,max,{shadow=true,tint=false}={}){
  const m=new THREE.InstancedMesh(geo,mat,max);m.frustumCulled=false;m.castShadow=shadow;if(tint)m.setColorAt(0,col('#fff'));m.count=0;m.visible=false;root.add(m);
  const a=[];
  return{m,a,clear(){a.length=0;m.count=0;m.visible=false},
   add(o){if(a.length<max)a.push({p:[0,0,0],v:[0,0,0],s:1,g:1,drag:0,spin:[0,0,0],rot:[R(TAU),R(TAU),R(TAU)],life:2,out:.25,in:.05,bounce:.35,wait:0,t:0,size:.1,...o})},
   step(dt){for(let i=a.length-1;i>=0;i--){const b=a[i];if(b.wait>0){b.wait-=dt;continue}b.t+=dt;if(b.t>=b.life){a.splice(i,1);continue}if(b.held)continue;
      const k=Math.exp(-b.drag*dt);b.v[0]*=k;b.v[2]*=k;b.v[1]=b.v[1]*k-G*b.g*dt;const y0=b.p[1];for(let j=0;j<3;j++){b.p[j]+=b.v[j]*dt;b.rot[j]+=b.spin[j]*dt}
      if(b.flutter){b.p[0]+=Math.sin(b.t*b.flutter+b.rot[1])*dt*1.3;b.p[2]+=Math.cos(b.t*b.flutter*.8)*dt*1.1}
      const on=Math.abs(b.p[0])<HX&&Math.abs(b.p[2])<HZ&&y0>=T-.05,lo=(on?T:0)+b.size;
      if(b.bounce!==null&&b.p[1]<lo&&b.v[1]<0){if(b.hit){b.hit(b,on);if(b.gone){a.splice(i,1);continue}}b.p[1]=lo;if(Math.abs(b.v[1])<2.2){b.v=[0,0,0];b.g=0;b.spin=[0,0,0];b.flutter=0;if(b.flat)b.rot=[0,b.rot[1],0]}else{b.v[1]*=-b.bounce;b.v[0]*=.7;b.v[2]*=.7;b.spin=b.spin.map(x=>-x*.6)}}}},
   draw(){let n=0;for(const b of a){if(b.wait>0)continue;const k=b.s*clamp(b.t/b.in,.01)*clamp((b.life-b.t)/b.out,.001);P.set(...b.p);
      if(b.along){D.set(...b.v);const L=D.length();if(L>.01)Q.setFromUnitVectors(UP,D.divideScalar(L));const w=k*(b.thin||1);S.set(w,k*((b.long||1)+L*b.along),w)}else{Q.setFromEuler(E.set(...b.rot));Array.isArray(b.sz)?S.set(b.sz[0]*k,b.sz[1]*k,b.sz[2]*k):S.setScalar(k)}
      m.setMatrixAt(n,M.compose(P,Q,S));if(tint)m.setColorAt(n,b.c||WHITE);n++}
     m.count=n;m.visible=n>0;m.instanceMatrix.needsUpdate=true;if(tint&&m.instanceColor)m.instanceColor.needsUpdate=true}}}
const obj=(g,m,shadow=true)=>{const o=new THREE.Mesh(g,m);o.visible=false;o.castShadow=shadow;o.frustumCulled=false;root.add(o);return o};
const out=(a,sp,up)=>[Math.cos(a)*sp,up,Math.sin(a)*sp];
const hop=(i,j=1,lvl=.6)=>{const u=cups[i].userData;u.j=j;u.lvl=lvl};
const kit={};const once=(k,f)=>kit[k]||(kit[k]=f());

/* ---------- 1. Cannonball: the one everybody starts with ---------- */
const wetBag=()=>once('wet',()=>bag(new THREE.CircleGeometry(1,14).rotateX(-PI/2),lam('#a9d3dd',{transparent:true,opacity:.6,depthWrite:false}),70,{shadow:false}));
const dropBag=()=>once('drop',()=>bag(ball(1,8),lam('#ffffff',{emissive:col('#255a70')}),320,{tint:true}));
const WATER=['#ffffff','#c4ecf7','#93d8ee','#6fc3e2'].map(col);
const splat=(wet,b,on)=>{b.gone=true;if(on)wet.add({p:[b.p[0],T+.012+R(.01),b.p[2]],s:R(.12,.3),g:0,bounce:null,life:R(.7,1.1),out:.6,in:.07,rot:[0,R(TAU),0],held:true})};
const flow=()=>once('flow',()=>{const t=tex(256,256,(x,w,h)=>{x.fillStyle='#86d0ea';x.fillRect(0,0,w,h);x.lineCap='round';for(let k=0;k<70;k++){const a=(k*83.7)%w,y=(k*47.9)%h,l=50+(k*37)%130;x.strokeStyle=['#ffffff','#b9e8f6','#5fb6d8','#d9f4fb'][k%4];x.lineWidth=3+(k*5)%9;for(const o of[-w,0,w])for(const e of[-h,0,h]){x.beginPath();x.moveTo(a+o,y+e);x.lineTo(a+o+4,y+l+e);x.stroke()}}});t.wrapS=t.wrapT=THREE.RepeatWrapping;return t});
function cannonball(c,i,z){
  const wet=wetBag(),drop=dropBag(),RN=30,HN=18;
  const jet=once('jet',()=>obj(new THREE.CylinderGeometry(1,1,1,RN,HN,true),lam('#ffffff',{map:flow(),emissive:col('#24586c'),transparent:true,opacity:.9,side:THREE.DoubleSide})));
  const base=jet.geometry.base||(jet.geometry.base=Float32Array.from(jet.geometry.attributes.position.array));hop(i,1,.35);
  // the crown: a ring of fat drops thrown out sideways, then the mushroom off the top of the column
  for(let k=0;k<34;k++){const a=k/34*TAU+R(.15);drop.add({p:[c.x+Math.cos(a)*.25,TOP,c.z+Math.sin(a)*.25],v:out(a,R(5,8.5)*z,R(8,13)*z),s:R(.06,.13)*z,size:.05,along:.11,c:pick(WATER),life:1.6,hit:(b,on)=>splat(wet,b,on)})}
  for(let k=0;k<44;k++){const a=R(TAU),e=Math.sqrt(R());drop.add({p:[c.x+Math.cos(a)*e*.5*z,TOP,c.z+Math.sin(a)*e*.5*z],v:out(a,e*R(1,5)*z,R(18,21.5)*z),s:R(.12,.27)*z,size:.05,along:.03,c:WATER[R()<.55?0:R()<.5?1:2],life:R(.8,1.3),out:.5,in:.16,hit:(b,on)=>splat(wet,b,on)})}
  let shed=0;
  return t=>{const up=ease(0,.2,t),fall=ease(.5,1.02,t),H=6.3*z*up*(1-fall),top=TOP+H;jet.visible=H>.15;
    if(jet.visible){const q=jet.geometry.attributes.position,A=q.array;for(let k=0;k<q.count;k++){const x=base[k*3],y=base[k*3+1]+.5,w=base[k*3+2],a=Math.atan2(w,x);
        const lump=1+.2*Math.sin(a*4+y*13-t*30)+.16*Math.sin(a*7-y*21-t*23),r=(.36+.16*y+.3*Math.exp(-((y-.9)**2)/.02)*up+.45*Math.exp(-y*11))*z*lump*(1-.45*fall)*(y>.985?.35:1);
        A[k*3]=Math.cos(a)*r+Math.sin(y*4+t*5)*.07*y;A[k*3+1]=y*H;A[k*3+2]=Math.sin(a)*r}
      jet.material.map.offset.y=-t*2.6;q.needsUpdate=true;jet.geometry.computeVertexNormals();jet.position.set(c.x,TOP,c.z)}
    while(shed<Math.min(t,.72)*290){shed++;const a=R(TAU),e=shed/290;drop.add({p:[c.x+Math.cos(a)*.3*z,mix(TOP+.3,top,Math.sqrt(R())),c.z+Math.sin(a)*.3*z],v:out(a,R(1.2,7)*z,R(-1,8)*(1-e*.6)*z),s:R(.04,.13)*z,size:.05,along:.09,c:pick(WATER),life:1.5,hit:(b,on)=>splat(wet,b,on)})}
    if(t>.98&&!jet.thud){jet.thud=1;for(let k=0;k<26;k++){const a=R(TAU);drop.add({p:[c.x,TOP,c.z],v:out(a,R(2,6)*z,R(3,8)*z),s:R(.05,.11)*z,size:.05,along:.09,c:pick(WATER),life:1.2,hit:(b,on)=>splat(wet,b,on)})}}if(t<.5)jet.thud=0}}

/* ---------- 2. Game Day: paper and streamers in the player's two colors ---------- */
function gameDay(c,i,z,o){
  const A=o.colors.map(col),W=col('#fff8ea'),paper=once('paper',()=>bag(new THREE.PlaneGeometry(1,1),new THREE.MeshLambertMaterial({side:THREE.DoubleSide}),420,{tint:true})),
    rib=once('rib',()=>bag(box(1,1,1),new THREE.MeshLambertMaterial({}),420,{tint:true})),puff=puffs();hop(i,1.1);
  const cs=()=>R()<.12?W:pick(A);
  for(const[w,n]of[[0,190],[.28,130]])for(let k=0;k<n;k++){const a=R(TAU),e=Math.sqrt(R());paper.add({p:[c.x,TOP,c.z],v:out(a,e*R(6,12)*z,R(12,27)*z),drag:1.9,g:.3,sz:[R(.17,.26)*z,R(.24,.38)*z,1],spin:[R(-14,14),R(-9,9),R(-14,14)],size:.02,flat:false,flutter:R(5,9),c:cs(),wait:w+R(.05),life:R(1.7,2.2),out:.35,bounce:0})}
  for(let k=0;k<8;k++)puff.add({p:[c.x,TOP+.1,c.z],v:out(R(TAU),R(1,3),R(1,5)),g:0,drag:4,s:R(.2,.4)*z,life:R(.35,.6),out:.3,bounce:null});
  // streamers: each is a head that flies, with a curling tail along the path it took
  const heads=Array.from({length:12},(_,k)=>{const a=(k+R(.7))/12*TAU;return{v:out(a,R(5,9)*z,R(14,21)*z),a,c:A[k%2],n:26,w:R(TAU),d:k%2*.28}});
  return t=>{rib.a.length=0;for(const h of heads)for(let k=0;k<h.n;k++){const q=t-h.d-k*.021;if(q<.01)continue;const at=x=>{const g=1.6,e=(1-Math.exp(-g*x))/g;return[c.x+h.v[0]*e+Math.cos(h.w+x*21)*.2*x*z,Math.max(T+.05,TOP+h.v[1]*e-6.5*x*x*.9),c.z+h.v[2]*e+Math.sin(h.w+x*21)*.2*x*z]},p=at(q),p2=at(q+.021);
      const d=p2.map((x,j)=>x-p[j]);rib.add({p,v:d.map(x=>x*30),held:true,s:1,c:h.c,life:9,t:1,along:0,seg:[.07*z,Math.hypot(...d)*1.25,.02],k:clamp((2.35-t)/.35)})}
    // drawn here because each piece is stretched by hand
    let n=0;for(const b of rib.a){D.set(...b.v);const L=D.length();if(L>1e-4)Q.setFromUnitVectors(UP,D.divideScalar(L));rib.m.setMatrixAt(n,M.compose(P.set(...b.p),Q,S.set(b.seg[0]*b.k+.0001,b.seg[1]*b.k+.0001,b.seg[2])));rib.m.setColorAt(n,b.c);n++}
    rib.m.count=n;rib.m.visible=n>0&&t<2.35;rib.m.instanceMatrix.needsUpdate=true;rib.m.instanceColor.needsUpdate=true;rib.own=true}}
const puffs=()=>once('puff',()=>bag(ball(1,9),lam('#ffffff',{emissive:col('#4a4640')}),90,{tint:true}));

/* ---------- 3. Watermelon ---------- */
const stripe=(x,y,z)=>{const a=Math.atan2(z,x),w=Math.sin(a*9+Math.sin(y*5)*.5);return w>.15?'#3f8f3a':'#1f5a2c'};
function wedge(n){const w=TAU/n,face=s=>[new THREE.RingGeometry(0,.86,16,2,-PI/2,PI),(x,y)=>Math.hypot(x,y)>.7?'#ff7468':'#f8463d',0,0,0,0,s,0];
  const ring=s=>[new THREE.RingGeometry(.86,.99,16,1,-PI/2,PI),'#eef6cf',0,0,0,0,s,0],seeds=s=>[.35,.55,.7].flatMap((r,k)=>[-.8,-.1,.6].map(a=>[ball(.045,5),'#241510',Math.cos(a+k*.2)*r*Math.cos(s),Math.sin(a+k*.2)*r,-Math.cos(a+k*.2)*r*Math.sin(s)]));
  return merge([[new THREE.SphereGeometry(1,5,12,PI-w/2,w,0,PI),stripe],face(-w/2),face(w/2),ring(-w/2),ring(w/2),...[-w/2,w/2].flatMap(s=>[...seeds(s)])])}
function watermelon(c,i,z){
  const whole=once('melon',()=>obj(merge([[new THREE.SphereGeometry(1,36,18),stripe],[cyl(.05,.07,.3,6),'#7a8a3c',0,1.08,0,0,0,.4]]),paint())),
    chunk=once('chunk',()=>bag(wedge(7),paint(),12)),bit=once('bit',()=>bag(new THREE.IcosahedronGeometry(1,0),lam('#ffffff',{emissive:col('#5e1a16')}),170,{tint:true})),seedB=once('seed',()=>bag(ball(1,6),lam('#1f130e'),60)),wet=once('juice',()=>bag(new THREE.CircleGeometry(1,12).rotateX(-PI/2),lam('#d8483c',{transparent:true,opacity:.6,depthWrite:false}),50,{shadow:false}));
  hop(i,.8,.6);const big=1.25*z,POP=.62;let popped=false;
  return t=>{whole.visible=t<POP;
    if(t<POP){const q=clamp(t/.4),k=q<1?1+2.1*(q-1)**3+1.1*(q-1)**2:1,sh=ease(.36,POP,t),s=Math.max(.05,big*k*(1+.12*sh));whole.scale.set(s*1.0,s*(1+.13*Math.sin(t*34)*(1-sh)+.02),s);whole.position.set(c.x+Math.sin(t*95)*.07*sh,TOP+s*.92,c.z+Math.cos(t*83)*.06*sh);whole.rotation.set(0,.6+t*1.2,Math.sin(t*50)*.07*sh);return}
    if(popped)return;popped=true;hop(i,1.1,.6);const y=TOP+big;
    for(let k=0;k<7;k++){const a=(k+.5)/7*TAU+.6;chunk.add({p:[c.x+Math.cos(a)*.3,y,c.z+Math.sin(a)*.3],v:out(a,R(4,7)*z,R(9,15)*z),rot:[0,-a+PI,0],spin:[R(-9,9),R(-6,6),R(-9,9)],s:big*.8,size:.3*z,life:R(1.45,1.7),bounce:.4,in:.001})}
    const J=['#ff5a4e','#ff8a7c','#f8463d'].map(col);
    for(let k=0;k<150;k++){const a=R(TAU),e=R(-.3,1);bit.add({p:[c.x,y,c.z],v:out(a,Math.sqrt(1-e*e)*R(5,13)*z,(e*R(6,13)+5)*z),spin:[R(9),R(9),R(9)],s:R(.05,.2)*z*(R()<.2?1.5:1),size:.05,c:pick(J),life:R(1,1.6),in:.001,hit:(b,on)=>{b.gone=true;if(on)wet.add({p:[b.p[0],T+.012+R(.01),b.p[2]],s:R(.08,.22),held:true,rot:[0,R(TAU),0],life:R(.6,1),out:.5})}})}
    for(let k=0;k<50;k++){const a=R(TAU);seedB.add({p:[c.x,y,c.z],v:out(a,R(3,12)*z,R(3,15)*z),s:.075*z,along:.03,size:.05,life:1.5,bounce:.5,in:.001})}}}

/* ---------- 4. Roman Candle ---------- */
function romanCandle(c,i,z){
  const star=once('star',()=>bag(new THREE.OctahedronGeometry(1,0),lit({transparent:true}),620,{tint:true,shadow:false})),puff=puffs(),shell=once('shell',()=>bag(ball(1,10),lit(),8,{tint:true,shadow:false}));hop(i,.5);
  const K=['#ff2e2e','#ffffff','#2f7bff','#ffc21a','#ff2e2e'],gray=col('#e9e3da');
  const shots=K.map((k,n)=>({k:col(k),t0:.02+n*.2,up:.42,at:[c.x+[-1.7,1.5,-.4,-2.3,1.9][n]*z*.95,TOP+[5.2,6.4,7.4,6.8,4.9][n]*z*.86,c.z+R(-1,1)*z],n}));
  let last=0;
  return(t,dt)=>{shell.a.length=0;for(const s of shots){const q=(t-s.t0)/s.up;if(q<0)continue;if(!s.go){s.go=1;hop(i,.7);for(let k=0;k<4;k++)puff.add({p:[c.x,TOP+.1,c.z],v:out(R(TAU),R(.5,2),R(2,5)),g:0,drag:4,s:R(.14,.26)*z,life:R(.4,.7),out:.4,bounce:null,c:gray})}
      if(q<1){const e=1-(1-q)**2,p=[mix(c.x,s.at[0],e),mix(TOP,s.at[1],e),mix(c.z,s.at[2],e)];shell.add({p,s:.2*z,c:s.k,t:1,life:9,held:true});
        for(let k=0;k<3;k++)star.add({p:p.map(x=>x+R(-.06,.06)),v:[R(-.8,.8),R(-3,0),R(-.8,.8)],g:.25,s:R(.05,.1)*z,c:R()<.5?s.k:col('#ffd873'),life:R(.18,.42),out:.2,bounce:null})}
      else if(!s.boom){s.boom=1;for(let k=0;k<84;k++){const y=1-2*(k+.5)/84,a=k*2.39996,r=Math.sqrt(1-y*y),v=(k%3?1:.5)*13*z;star.add({p:[...s.at],v:[Math.cos(a)*r*v,y*v,Math.sin(a)*r*v],drag:3.1,g:.2,s:(k%3?.11:.09)*z,thin:.55,long:1.6,along:.3,c:k%3?s.k:col(K[(s.n+3)%5]),life:R(.75,1.05),out:.5,in:.01,bounce:null})}
        for(let k=0;k<5;k++)puff.add({p:s.at.map(x=>x+R(-.4,.4)),v:[R(-1,1),R(-.5,.5),R(-1,1)],g:-.01,drag:2,s:R(.2,.42)*z,life:R(.5,.8),out:.5,bounce:null,c:gray})}}}}

/* ---------- 5. Dice Storm ---------- */
const diceMap=()=>once('dmap',()=>tex(384,256,x=>{const q=.27,F=[[[0,0]],[[-q,-q],[q,q]],[[-q,-q],[0,0],[q,q]],[[-q,-q],[q,q],[-q,q],[q,-q]],[[-q,-q],[q,q],[-q,q],[q,-q],[0,0]],[[-q,-q],[q,q],[-q,q],[q,-q],[-q,0],[q,0]]];
  F.forEach((f,i)=>{const X=i%3*128,Y=(i/3|0)*128;x.fillStyle='#d9d0bf';x.fillRect(X,Y,128,128);x.fillStyle='#fffdf7';x.fillRect(X+5,Y+5,118,118);x.fillStyle='#22150f';for(const[u,w]of f){x.beginPath();x.arc(X+64+u*128,Y+64+w*128,f.length===1?19:14,0,7);x.fill()}})}));
function diceStorm(c,i,z){
  const B=once('dice',()=>{const g=box(1,1,1),u=g.attributes.uv;for(let f=0;f<6;f++)for(let k=0;k<4;k++)u.setXY(f*4+k,(u.getX(f*4+k)+f%3)/3,(u.getY(f*4+k)+(f/3|0?0:1))/2);return bag(g,new THREE.MeshLambertMaterial({map:diceMap(),emissive:col('#4a463f')}),190,{tint:true})});
  const W=[col('#ffffff'),col('#ffffff'),col('#ffffff'),col('#ff5a48')];
  for(let k=0;k<170;k++){const w=k/170*.95,a=k*2.4+R(.5),e=Math.sqrt(R());B.add({p:[c.x,TOP,c.z],v:out(a,(1+e*5.2)*z,R(14,21)*z*(1-w*.12)),spin:[R(-16,16),R(-16,16),R(-16,16)],s:(k%23===0?.62:R(.24,.36))*z,size:.14*z,wait:w,life:2.45-w,out:.22,bounce:.46,c:pick(W)})}
  let n=0;return t=>{if(t<.95&&t*11>n){n++;hop(i,.55)}}}

/* ---------- 6. Flamingo: a pool float that blows itself up, then gets away ---------- */
function flamingo(c,i,z){
  const neck=new THREE.CatmullRomCurve3([new V(.75,.1,0),new V(1.12,.75,0),new V(.95,1.5,0),new V(.62,2.1,0),new V(.78,2.62,0),new V(1.2,2.68,0)]);
  const o=once('flam',()=>{const pink='#ff6f9f',hot='#f0467f';return obj(merge([[new THREE.TorusGeometry(.95,.46,14,32),(x,y,w)=>pink,0,0,0,PI/2],[new THREE.TubeGeometry(neck,26,.25,12),pink],[ball(.36,14),pink,1.18,2.66,0],
    [new THREE.ConeGeometry(.23,.42,12),'#fff3ea',1.56,2.58,0,0,0,-PI/2-.25],[new THREE.ConeGeometry(.17,.42,12),'#22150f',1.78,2.42,0,0,0,-PI+.35],
    ...[-1,1].flatMap(s=>[[ball(.115,10),'#ffffff',1.3,2.8,s*.27],[ball(.066,8),'#22150f',1.36,2.82,s*.345],[ball(.5,14),hot,-.15,.42,s*.98,s*.35,0,.3,1.25,.62,.32],[ball(.4,12),'#ff8fb4',-.4,.62,s*1.06,s*.35,0,.45,.9,.5,.3]]),
    [new THREE.ConeGeometry(.34,.95,10),hot,-1.5,.45,0,0,0,.95],[cyl(.07,.07,.2,8),'#fff3ea',-1.05,.1,.75,PI/2.4]]),new THREE.MeshPhongMaterial({vertexColors:true,side:THREE.DoubleSide,shininess:70,specular:0x665a5a,emissive:col('#3a0f1e')}))});
  const puff=puffs(),dir=c.x>0?-1:1,GO=1.42,big=1.12*z;hop(i,1.1);const face=dir>0?-.5:PI+.5;let n=0;
  for(let k=0;k<10;k++)dropBag().add({p:[c.x,TOP,c.z],v:out(R(TAU),R(1,4),R(5,10)),s:R(.05,.11)*z,along:.04,c:pick(WATER),life:1,hit:b=>{b.gone=true}});
  return(t,dt)=>{o.visible=t<2.5;
    if(t<GO){const steps=[0,.16,.32,.48],k=steps.reduce((a,s,j)=>a+.25*(1-Math.exp(-Math.max(0,t-s)*17)*Math.cos(Math.max(0,t-s)*26)),0),s=Math.max(.02,big*k),w=Math.sin(t*11)*Math.exp(-Math.max(0,t-.5)*1.6);
      const sh=ease(1.15,GO,t);o.scale.set(s*(1+.05*w),s*(1-.07*w),s*(1+.05*w));o.position.set(c.x+Math.sin(t*80)*.05*sh,TOP+.42*s+.06*Math.sin(t*6),c.z);o.rotation.set(.1*Math.sin(t*5),face+.35*Math.sin(t*4.4),.12*w);return}
    // the plug comes out: off it goes, round and round, getting smaller
    const q=t-GO,u=q/1.05,s=big*Math.max(.02,(1-u)**.8*.8+.2)*(1-ease(.85,1,u)),a=q*13,rr=Math.min(1,q*4)*1.5*z*(1-u*.35);
    const p=[c.x+dir*(q*1.6)+Math.sin(a)*rr*dir,TOP+.42*big+q*6.4*z+Math.sin(a*1.35)*.7*z,c.z-(1-Math.cos(a))*rr*.6];
    o.position.set(...p);o.scale.set(s*1.15,s*.8*(1+.12*Math.sin(q*60)),s*(1+.12*Math.cos(q*52)));o.rotation.set(a*.6,face-a*dir,a*.9*dir);
    while(n<q*42&&u<.95){n++;puff.add({p:p.map(x=>x+R(-.15,.15)),v:[R(-1.5,1.5),R(-4,-1),R(-1.5,1.5)],g:0,drag:3,s:R(.1,.24)*z,life:R(.3,.55),out:.3,bounce:null,c:WATER[0]})}}}

/* ---------- 7. Twister ---------- */
function twister(c,i,z){
  const swirl=once('swirl',()=>{const t=tex(256,256,(x,w,h)=>{x.clearRect(0,0,w,h);for(let k=0;k<46;k++){const y=(k*61.7)%h,a=(k*97.3)%w,l=70+(k*53)%150,c=['#fff7e6','#d8c7a4','#b79f78','#efe2c6'][k%4];x.strokeStyle=c;x.lineCap='round';x.lineWidth=4+(k*7)%13;x.globalAlpha=.9;for(const o of[-w,0,w])for(const e of[-h,0,h]){x.beginPath();x.moveTo(a+o,y+e);x.lineTo(a+l+o,y+e-26);x.stroke()}}});t.wrapS=t.wrapT=THREE.RepeatWrapping;return t});
  const HN=26,mk=(k,op)=>once('tw'+k,()=>{const o=obj(new THREE.CylinderGeometry(1,1,1,26,HN,true),new THREE.MeshLambertMaterial({map:swirl.clone(),transparent:true,opacity:op,side:THREE.DoubleSide,depthWrite:false,emissive:col('#4a4132')}),k===0);o.material.map.needsUpdate=true;o.base=Float32Array.from(o.geometry.attributes.position.array);return o});
  const L=[mk(0,1),mk(1,.8)],leaf=once('leafb',()=>bag(new THREE.CircleGeometry(1,5),new THREE.MeshLambertMaterial({side:THREE.DoubleSide}),110,{tint:true})),dust=puffs();
  const sole=(k,s)=>merge([[box(.42,.09,1.05),k,0,0,0],[cyl(.21,.21,.09,12),k,0,0,.52],[cyl(.21,.21,.09,12),k,0,0,-.52],[new THREE.TorusGeometry(.2,.04,6,12,PI),s,0,.03,.2,0,.4,0,1,1,1]]);
  const chair=()=>{const w='#f2efe6',g='#4fa08a',P=[];for(const s of[-1,1])P.push([cyl(.035,.035,1.5,6),w,s*.55,.0,.3,.45],[cyl(.035,.035,1.2,6),w,s*.55,-.1,.1,-.75],[cyl(.035,.035,1.5,6),w,s*.55,.85,-.5,-.3],[box(.1,.06,.8),'#c98d4a',s*.6,.62,.05]);for(let k=0;k<5;k++)P.push([box(1.1,.03,.13),k%2?w:g,0,.22,-.3+k*.18],[box(1.1,.13,.03),k%2?g:w,0,.5+k*.22,-.4-k*.07]);return merge(P)};
  const cap=()=>merge([[new THREE.SphereGeometry(.42,14,8,0,TAU,0,PI/2),'#2f5fb3'],[cyl(.36,.4,.05,14),'#234a8f',0,.02,.32,.1,0,0,1,1,1.1],[ball(.05,6),'#fff8ea',0,.42,0]]),cup=()=>merge([[cyl(.3,.22,.68,16,true),'#d8321f'],[cyl(.22,.22,.03,16),'#a82416',0,-.33,0],[new THREE.TorusGeometry(.3,.03,6,18),'#ffffff',0,.34,0,PI/2]]);
  const things=once('junk',()=>[[chair,1.15,.0,.62],[()=>sole('#2f8f9e','#fff8ea'),.95,2.1,.34],[()=>sole('#2f8f9e','#fff8ea'),.95,4.4,.8],[cap,1.15,3.3,.5],[cup,1.05,5.2,.24],[cup,1.05,1.1,.9]].map(([g,s,a,h])=>({o:obj(g(),paint()),s,a,h})));
  hop(i,1.2);const K=['#6f9a3a','#a8b84a','#c98a34','#557f30'].map(col),lv=Array.from({length:95},()=>({a:R(TAU),h:R(),r:R(.9,1.45),w:R(7,11),s:R(.08,.17),k:pick(K),d:R(.5)}));let n=0;
  const rad=y=>(.17+1.75*y**1.55)*z,bend=(y,t)=>[Math.sin(t*4.2+y*3.4)*.5*y*z,Math.cos(t*3.6+y*2.8)*.35*y*z],HH=8.2*z;
  return(t,dt)=>{const up=ease(0,.5,t),gone=ease(1.75,2.35,t),k=up*(1-gone),lift=gone*3.5*z;
    L.forEach((o,j)=>{o.visible=k>.02;const A=o.geometry.attributes.position.array;for(let q=0;q<A.length/3;q++){const x=o.base[q*3],y=o.base[q*3+1]+.5,w=o.base[q*3+2],a=Math.atan2(w,x),b=bend(y,t),r=rad(y)*(j?.72:1)*(.25+.75*k)*(1+.07*Math.sin(a*3+y*20-t*20));A[q*3]=Math.cos(a)*r+b[0];A[q*3+1]=y*HH*up;A[q*3+2]=Math.sin(a)*r+b[1]}
      o.geometry.attributes.position.needsUpdate=true;o.geometry.computeVertexNormals();o.position.set(c.x,TOP-.1+lift,c.z);o.material.map.offset.set(t*(j?2.4:1.7),-t*(j?.9:.6));o.material.map.repeat.set(j?1:2,j?1.4:1.6);o.material.opacity=(j?.85:1)*(1-gone)});
    leaf.a.length=0;for(const l of lv){const q=t-l.d;if(q<0)continue;const h=(l.h+q*.42)%1,b=bend(h,t),a=l.a+q*l.w*(1.5-h*.6),r=rad(h)*l.r+gone*2.6;leaf.add({p:[c.x+b[0]+Math.cos(a)*r,TOP+h*HH*up+lift*.4,c.z+b[1]+Math.sin(a)*r],rot:[a*2,a,q*9],s:l.s*z*clamp(q*5)*(1-ease(2.0,2.45,t)),c:l.k,held:true,t:1,life:9})}
    for(const u of things){const q=Math.max(0,t-.18),h=clamp(u.h*ease(0,.75,q)+.05*Math.sin(t*5+u.a)),b=bend(h,t),a=u.a+q*7.2,r=rad(h)+.62*z+gone*3.2;u.o.visible=t>.18&&t<2.5;u.o.position.set(c.x+b[0]+Math.cos(a)*r*ease(0,.4,q),TOP+h*HH+lift*.3,c.z+b[1]+Math.sin(a)*r*ease(0,.4,q));u.o.rotation.set(q*3+u.a,a*1.3,q*2.2);u.o.scale.setScalar(u.s*z*ease(0,.3,q)*(1-ease(2.05,2.45,t))+.001)}
    while(n<t*30&&t<1.7){n++;const a=R(TAU);dust.add({p:[c.x+Math.cos(a)*.3,TOP+.05,c.z+Math.sin(a)*.3],v:[-Math.sin(a)*5,R(.5,2.5),Math.cos(a)*5],g:0,drag:3,s:R(.1,.26)*z,life:R(.35,.6),out:.35,bounce:null,c:col('#dcc9a4')})}}}

/* ---------- 8. Lights Out: the whole yard goes dark and every light turns to the cup ---------- */
function lightsOut(c,i,z){
  const N=once('night',()=>{const mul={transparent:true,depthTest:false,depthWrite:false,toneMapped:false};
    const dark=obj(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({...mul,uniforms:{k:{value:0}},vertexShader:'void main(){gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'uniform float k;void main(){gl_FragColor=vec4(mix(vec3(1.),vec3(.13,.19,.42),k),1.);}',blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor}),false);dark.renderOrder=50;
    const soft=tex(128,128,(x,w)=>{const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'#fff');g.addColorStop(.45,'#e8d9b8');g.addColorStop(1,'#000');x.fillStyle=g;x.fillRect(0,0,w,w)});
    const pools=[0,1,2].map(k=>{const p=obj(new THREE.PlaneGeometry(1,1).rotateX(-PI/2),new THREE.MeshBasicMaterial({map:soft,transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.DstColorFactor,blendDst:THREE.OneFactor}),false);p.renderOrder=52+k;return p});
    const ray=tex(4,128,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#3a3426');g.addColorStop(.6,'#2a2519');g.addColorStop(1,'#1d1a12');x.fillStyle=g;x.fillRect(0,0,w,h)});
    const beams=[0,1,2,3].map(()=>{const b=obj(new THREE.CylinderGeometry(.12,.62,1,20,1,true).translate(0,-.5,0),new THREE.MeshBasicMaterial({map:ray,color:0xffffff,transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending}),false);b.renderOrder=60;return b});
    const dot=tex(64,64,(x)=>{const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.18,'rgba(255,244,214,.95)');g.addColorStop(.4,'rgba(255,200,110,.3)');g.addColorStop(1,'rgba(255,190,90,0)');x.fillStyle=g;x.fillRect(0,0,64,64)});
    const pts=(P,s)=>{const o=new THREE.Points(new THREE.BufferGeometry().setFromPoints(P),new THREE.PointsMaterial({map:dot,size:s,vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));o.geometry.setAttribute('color',new THREE.Float32BufferAttribute(P.flatMap(()=>[0,0,0]),3));o.frustumCulled=false;o.visible=false;o.renderOrder=61;o.material.depthTest=s<2;root.add(o);return o};
    const bulbs=[];for(let k=1;k<20;k+=2){const x=-5+k*.5;bulbs.push(new V(x,10+.35*(x/5)**2-.3,0))}
    let q=5;const r=()=>(q=(q*16807)%2147483647)/2147483647,phones=[];for(let k=0;k<46;k++)phones.push(new V(-15+r()*30,1.6+r()*4.2,-13.2+r()*.8));
    return{dark,pools,beams,bulbs:Object.assign(pts(bulbs,2.6),{lamp:1}),phones:pts(phones,.85)}});
  const star=once('star',()=>bag(new THREE.OctahedronGeometry(1,0),lit({transparent:true}),620,{tint:true,shadow:false})),gold=['#ffd34a','#fff3c4','#ffb21a'].map(col);
  const cup=cups[i],kids=cup.children,HIT=.5;let n=0,boom=false;
  const front=on=>{[...kids,...die.children].forEach((m,k)=>{m.renderOrder=on?56+k*.1:0;m.material.transparent=on;0})};front(true);star.m.renderOrder=62;
  const f=(t,dt)=>{const k=ease(0,.22,t)*(1-ease(2.15,2.5,t));N.dark.visible=k>.001;N.dark.material.uniforms.k.value=k;
    const on=ease(.2,HIT,t)*(1-ease(2.1,2.45,t)),pulse=1+.12*Math.sin(t*9);
    N.pools.forEach((p,j)=>{p.visible=on>.01;p.material.color.setRGB(on,on*.8,on*.46);p.position.set(c.x,T+.02+j*.004,c.z);p.scale.setScalar((j<2?3.4:2.2)*z*pulse*1.4)});
    N.beams.forEach((b,j)=>{const a=[-2.5,-.65,.65+PI*.6,2.5+PI*.06][j],from=new V(c.x+Math.cos(a)*7,15,c.z+Math.sin(a)*5-2),sw=1-ease(.12,HIT,t),to=new V(c.x+Math.sin(t*9+j*1.7)*5*sw,TOP-.35,c.z+Math.cos(t*8+j*2.1)*4*sw);b.visible=k>.02;b.material.color.setScalar(k*.5);b.position.copy(from);D.copy(from).sub(to);const len=D.length();b.quaternion.setFromUnitVectors(UP,D.divideScalar(len));b.scale.set(z*1.1,len,z*1.1)});
    const paintP=(o,g)=>{o.visible=k>.02;const A=o.geometry.attributes.color;for(let j=0;j<A.count;j++){const v=g(j)*k;A.setXYZ(j,v,v*.93,v*.78)}A.needsUpdate=true};
    paintP(N.bulbs,j=>t<HIT?0:.35+.65*(.5+.5*Math.sin(t*15-j*1.25)));paintP(N.phones,j=>ease(.35+j%7*.07,.6+j%7*.07,t)*(.55+.45*Math.sin(t*5+j*2.4)));
    if(t>=HIT&&!boom){boom=true;hop(i,1.2);for(let j=0;j<64;j++){const a=j/64*TAU;star.add({p:[c.x,TOP,c.z],v:out(a,(j%2?9:6)*z,(j%2?6:12)*z),drag:1.6,g:.45,s:.1*z,thin:.6,long:1.5,along:.2,c:pick(gold),life:R(.7,1),out:.5,bounce:.4,size:.05})}}
    while(n<(t-HIT)*210&&t<1.75){n++;const a=R(TAU);star.add({p:[c.x,TOP,c.z],v:out(a,R(0,3.4)*z,R(13,20.5)*z),g:.72,s:R(.06,.12)*z,thin:.7,long:1.3,along:.09,c:pick(gold),life:R(.7,1.15),out:.35,size:.05,bounce:.35})}};
  f.end=()=>{front(false);star.m.renderOrder=0};return f}

const LIST=[
 {id:'cannonball',name:'Cannonball',len:1.9,f:cannonball},{id:'game-day',name:'Game Day',len:2.4,f:gameDay,colors:true},{id:'watermelon',name:'Watermelon',len:2.3,f:watermelon},{id:'roman-candle',name:'Roman Candle',len:2.3,f:romanCandle},
 {id:'dice-storm',name:'Dice Storm',len:2.45,f:diceStorm},{id:'twister',name:'Twister',len:2.5,f:twister},{id:'flamingo',name:'Flamingo',len:2.5,f:flamingo},{id:'lights-out',name:'Lights Out',len:2.55,f:lightsOut}];
let now=null;
const bags=()=>Object.values(kit).filter(k=>k&&k.step);
function stop(){if(now&&now.up.end)now.up.end();now=null;for(const k of Object.values(kit)){if(k.clear)k.clear()}root.traverse(o=>{if(o!==root)o.visible=false});for(const k of Object.values(kit))if(k)k.own=false}
return{LIST,root,stop,get now(){return now},
 play(id,i,{seed:s=1+Math.floor(Math.random()*2e9),colors=['#c8102e','#ffffff'],near=false}={}){stop();seed=s;const e=LIST.find(x=>x.id===id),c={x:CUPS[i][0],z:CUPS[i][1]};now={e,t:0,up:e.f(c,i,near?.72:1.12,{colors})};return e.len},
 update(dt){if(!now)return;now.t+=dt;if(now.t>=now.e.len+.1){stop();return}for(const b of bags())if(!b.own)b.step(dt);now.up(now.t,dt);for(const b of bags())if(!b.own)b.draw()},
 cost(){let calls=0,tris=0;root.traverse(o=>{if(o.visible&&o.geometry){calls++;const g=o.geometry;tris+=(g.index?g.index.count:g.attributes.position.count)/3*(o.isInstancedMesh?o.count:1)}});return{calls,tris:Math.round(tris)}}}};
