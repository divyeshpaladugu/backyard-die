/* Cup explosions. Each one is a function that gets the cup's mouth and hands back an update(t, dt), t in seconds since the die went in.
   Rules they all keep: over within 2.6 seconds, nothing left behind, no change to the camera, and the same length for everyone.
   Every random number comes from one seed, so both phones in a match see the same thing.
   Built from solid little shapes drawn as instances: one draw call per kind of piece. Distances are feet. */
window.makeFx=({THREE,scene,cam,cups,die,CUPS,T,CH,HX,HZ})=>{
const V=THREE.Vector3,G=32,RIM=.23,PI=Math.PI,TAU=PI*2;
const col=c=>new THREE.Color(c).convertSRGBToLinear(),clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
// Where it comes out: TOP is the height of the rim and MR the radius of the opening. A cup unless play() is told about a pot.
// Nothing may be wider than the opening where it leaves it. wide(h,z,full): how wide something is h feet above the rim, from the opening up to full.
let TOP=T+CH,MR=RIM;const open=(h,z)=>ease(0,1.9*z,h),wide=(h,z,full)=>mix(MR,full,open(h,z));
let seed=1;const R=(a=1,b)=>{seed=(seed*16807)%2147483647;const q=seed/2147483647;return b===undefined?q*a:a+q*(b-a)},pick=a=>a[Math.floor(R()*a.length)];
const lam=(c,o)=>new THREE.MeshLambertMaterial({color:col(c),...o}),paint=o=>new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide,...o}),lit=o=>new THREE.MeshBasicMaterial({color:0xffffff,...o});
const root=new THREE.Group();scene.add(root);
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=4;return t};

// Several shapes in one, painted by corner. parts: [geometry, color or (x,y,z)=>color, x,y,z, rx,ry,rz, sx,sy,sz]
function merge(parts){const P=[],N=[],K=[],U=[];
  for(const[g0,c,x=0,y=0,z=0,a=0,b=0,d=0,sx=1,sy=sx,sz=sx]of parts){const g=g0.index?g0.toNonIndexed():g0.clone(),p0=g.attributes.position,k0=[];
    for(let i=0;i<p0.count;i++)k0.push(col(typeof c==='function'?c(p0.getX(i),p0.getY(i),p0.getZ(i)):c));
    g.applyMatrix4(new THREE.Matrix4().compose(new V(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(a,b,d)),new V(sx,sy,sz)));
    P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);for(const k of k0)K.push(k.r,k.g,k.b);U.push(...g.attributes.uv.array)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));return g}
const ball=(r,n=10)=>new THREE.SphereGeometry(r,n,Math.max(6,n-2)),box=(a,b,c)=>new THREE.BoxGeometry(a,b,c),cyl=(a,b,h,n=12,o=false)=>new THREE.CylinderGeometry(a,b,h,n,1,o);

// Pushes the skin of a shape in and out, then smooths the light over it again. f(x,y,z) gives the new distance from the middle.
function lumpy(g,f){const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=f(x,y,z);p.setXYZ(i,x*k,y*k,z*k)}
  // corners that share a spot share a light direction, so no seams or flat faces show
  g.computeVertexNormals();const n=g.attributes.normal,by={};for(let i=0;i<p.count;i++){const k=[p.getX(i),p.getY(i),p.getZ(i)].map(v=>Math.round(v*500)).join();(by[k]=by[k]||[]).push(i)}
  for(const k in by){const t=new V();for(const i of by[k])t.add(new V(n.getX(i),n.getY(i),n.getZ(i)));t.normalize();for(const i of by[k])n.setXYZ(i,t.x,t.y,t.z)}return g}
const cloud=()=>merge([[ball(.72,9),'#fff'],...[[.62,.1,.1,.5],[-.55,.2,.25,.52],[.1,.58,-.1,.5],[.05,-.1,.66,.46],[-.2,-.2,-.6,.5],[.35,.42,.42,.36],[-.42,.52,-.25,.34]].map(([x,y,z,k])=>[ball(k,8),'#fff',x,y,z])]);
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
const dropBag=()=>once('drop',()=>bag(lumpy(ball(1,8),(x,y,z)=>1+.1*Math.sin(x*4+y*3)+(y>0?-.18*y*y:0)),new THREE.MeshPhongMaterial({emissive:col('#255a70'),shininess:90,specular:0x99a6aa}),760,{tint:true}));
const WATER=['#ffffff','#c4ecf7','#93d8ee','#6fc3e2'].map(col);
const splat=(wet,b,on)=>{b.gone=true;if(on)wet.add({p:[b.p[0],T+.012+R(.01),b.p[2]],s:R(.12,.3),g:0,bounce:null,life:R(.7,1.1),out:.6,in:.07,rot:[0,R(TAU),0],held:true})};
const flow=()=>once('flow',()=>{const t=tex(256,256,(x,w,h)=>{x.fillStyle='#86d0ea';x.fillRect(0,0,w,h);x.lineCap='round';for(let k=0;k<120;k++){const a=(k*83.7)%w,y=(k*47.9)%h,l=50+(k*37)%130;x.strokeStyle=['#ffffff','#b9e8f6','#5fb6d8','#d9f4fb'][k%4];x.lineWidth=1.5+(k*5)%7;for(const o of[-w,0,w])for(const e of[-h,0,h]){x.beginPath();x.moveTo(a+o,y+e);x.lineTo(a+o+4,y+l+e);x.stroke()}}});t.wrapS=t.wrapT=THREE.RepeatWrapping;return t});
// A column of water out of the cup, H feet tall. up and fall: how far it has risen and dropped, 0 to 1. W: how thick, never thinner than the opening.
function spout(c,z){const RN=56,HN=34,W=Math.max(z,MR/.36);
  const jet=once('jet',()=>obj(new THREE.CylinderGeometry(1,1,1,RN,HN,true),new THREE.MeshPhongMaterial({shininess:80,specular:0x6d7b80,map:flow(),emissive:col('#24586c'),transparent:true,opacity:.9,side:THREE.DoubleSide})));
  const base=jet.geometry.base||(jet.geometry.base=Float32Array.from(jet.geometry.attributes.position.array));
  return{jet,W,at(t,H,up,fall){jet.visible=H>.15;
    if(jet.visible){const q=jet.geometry.attributes.position,A=q.array;for(let k=0;k<q.count;k++){const x=base[k*3],y=1-(.5-base[k*3+1])**1.8,w=base[k*3+2],a=Math.atan2(w,x);
        const calm=1-.75*ease(.84,1,y),h=y*H,lump=1+calm*open(h,z)*(.2*Math.sin(a*4+y*13-t*30)+.13*Math.sin(a*7-y*21-t*23)+.07*Math.sin(a*13+y*34-t*41)),r=wide(h,z,(.36+.16*y+.3*Math.exp(-((y-.9)**2)/.02)*up)*W*(1-.45*fall))*lump*(y>.9?Math.sqrt(Math.max(0,1-((y-.9)/.1)**2)):1);
        A[k*3]=Math.cos(a)*r+Math.sin(y*4+t*5)*.07*y;A[k*3+1]=h-.05*(1-y);A[k*3+2]=Math.sin(a)*r}
      jet.material.map.offset.y=-t*2.6;q.needsUpdate=true;jet.geometry.computeVertexNormals();
      // the first and last column of the tube are the same line, so they share a normal; the closed top points up
      const N=jet.geometry.attributes.normal;for(let j=0;j<=HN;j++){const l=j*(RN+1),m=l+RN;D.set(N.getX(l)+N.getX(m),N.getY(l)+N.getY(m),N.getZ(l)+N.getZ(m)).normalize();N.setXYZ(l,D.x,D.y,D.z);N.setXYZ(m,D.x,D.y,D.z)}for(let k=0;k<=RN;k++)N.setXYZ(k,0,1,0);
      jet.position.set(c.x,TOP,c.z)}}}}
function cannonball(c,i,z){
  const wet=wetBag(),drop=dropBag();
  const column=spout(c,z);hop(i,1,.35);
  // the crown: a ring of fat drops thrown out sideways, then the mushroom off the top of the column
  for(let k=0;k<34;k++){const a=k/34*TAU+R(.15);drop.add({p:[c.x+Math.cos(a)*MR*.8,TOP,c.z+Math.sin(a)*MR*.8],v:out(a,R(5,8.5)*z,R(8,13)*z),s:R(.04,.085)*z,size:.05,along:.12,c:pick(WATER),life:1.6,hit:(b,on)=>splat(wet,b,on)})}
  for(let k=0;k<90;k++){const a=R(TAU),e=Math.sqrt(R());drop.add({p:[c.x+Math.cos(a)*e*MR*.8,TOP,c.z+Math.sin(a)*e*MR*.8],v:out(a,e*R(1,5)*z,R(18,21.5)*z),s:R(.04,.11)*z,size:.05,along:.06,c:WATER[R()<.5?0:R()<.5?1:2],life:R(.8,1.3),out:.5,in:.16,hit:(b,on)=>splat(wet,b,on)})}
  // fine spray hanging around the top
  for(let k=0;k<150;k++){const a=R(TAU);drop.add({p:[c.x,TOP+.5,c.z],v:out(a,R(1,8)*z,R(14,23)*z),drag:.5,g:.8,s:R(.022,.05)*z,size:.03,along:.12,c:WATER[R()<.6?0:1],wait:R(.1),life:R(.8,1.4),out:.4,hit:b=>{b.gone=true}})}
  // foam that rides on the top of the column and boils over its edge
  const foam=Array.from({length:110},(_,k)=>{const b={p:[c.x,TOP,c.z],v:[0,0,0],held:true,s:R(.07,.16)*z,c:WATER[k%5<3?0:1],life:.98,in:.12,out:.3,wait:0};drop.add(b);return{b,a:k*2.4,e:Math.sqrt((k+.5)/110),w:R(TAU)}});
  const W=column.W,jet=column.jet;let shed=0;
  return t=>{const up=ease(0,.2,t),fall=ease(.5,1.02,t),H=6.3*z*up*(1-fall),top=TOP+H;column.at(t,H,up,fall);
    for(const f of foam){const w=mix(MR*.8,.8*W,open(H,z))*f.e*(1-.35*fall),q=.5+.5*Math.sin(t*9+f.w);f.b.p[0]=c.x+Math.cos(f.a+t)*w+Math.sin(4+t*5)*.07;f.b.p[1]=Math.max(TOP,top-(.08+.6*f.e**3)*z+.16*q*z);f.b.p[2]=c.z+Math.sin(f.a+t)*w}
    while(shed<Math.min(t,.72)*420){shed++;const a=R(TAU),e=shed/420,y=mix(TOP+.3,top,Math.sqrt(R())),r=wide(y-TOP,z,.3*W);drop.add({p:[c.x+Math.cos(a)*r,y,c.z+Math.sin(a)*r],v:out(a,R(1.2,7)*z,R(-1,8)*(1-e*.6)*z),s:R(.025,.075)*z,size:.05,along:.11,c:pick(WATER),life:1.5,hit:(b,on)=>splat(wet,b,on)})}
    if(t>.98&&!jet.thud){jet.thud=1;for(let k=0;k<44;k++){const a=R(TAU);drop.add({p:[c.x,TOP,c.z],v:out(a,R(2,6)*z,R(3,8)*z),s:R(.03,.07)*z,size:.05,along:.11,c:pick(WATER),life:1.2,hit:(b,on)=>splat(wet,b,on)})}}if(t<.5)jet.thud=0}}

/* ---------- 2. Game Day: paper and streamers in the player's two colors ---------- */
function gameDay(c,i,z,o){
  const A=o.colors.map(col),W=col('#fff8ea'),paper=once('paper',()=>bag((g=>{const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i);p.setZ(i,.9*(x*x-.1)+.35*y*x)}g.computeVertexNormals();return g})(new THREE.PlaneGeometry(1,1,5,3)),new THREE.MeshPhongMaterial({side:THREE.DoubleSide,shininess:50,specular:0x333333}),420,{tint:true})),
    rib=once('rib',()=>bag(box(1,1,1),new THREE.MeshLambertMaterial({}),600,{tint:true})),puff=puffs();hop(i,1.1);
  const cs=()=>R()<.12?W:pick(A);
  for(const[w,n]of[[0,190],[.28,130]])for(let k=0;k<n;k++){const a=R(TAU),e=Math.sqrt(R());paper.add({p:[c.x,TOP,c.z],v:out(a,e*R(6,12)*z,R(12,27)*z),drag:1.9,g:.3,sz:[R(.17,.26)*z,R(.24,.38)*z,.13*z],spin:[R(-14,14),R(-9,9),R(-14,14)],size:.02,flat:false,flutter:R(5,9),c:cs(),wait:w+R(.05),life:R(1.7,2.2),out:.35,bounce:0})}
  for(let k=0;k<8;k++)puff.add({p:[c.x,TOP+.1,c.z],v:out(R(TAU),R(.5,2),R(4,8)),g:0,drag:4,s:R(.2,.4)*z,in:.25,life:R(.35,.6),out:.3,bounce:null});
  // streamers: each is a head that flies, with a curling tail along the path it took
  const heads=Array.from({length:12},(_,k)=>{const a=(k+R(.7))/12*TAU;return{v:out(a,R(5,9)*z,R(14,21)*z),a,c:A[k%2],n:46,w:R(TAU),d:k%2*.28,q:R(26,36)}});
  const dotB=once('dots',()=>bag(new THREE.CircleGeometry(1,14),new THREE.MeshLambertMaterial({side:THREE.DoubleSide}),110,{tint:true}));
  for(let k=0;k<100;k++){const a=R(TAU),e=Math.sqrt(R());dotB.add({p:[c.x,TOP,c.z],v:out(a,e*R(6,12)*z,R(12,26)*z),drag:1.9,g:.3,s:R(.06,.11)*z,spin:[R(-14,14),R(-9,9),0],size:.02,flutter:R(5,9),c:cs(),wait:(k%2)*.28+R(.05),life:R(1.7,2.2),out:.35,bounce:0})}
  return t=>{rib.a.length=0;for(const h of heads)for(let k=0;k<h.n;k++){const q=t-h.d-k*.0135;if(q<.01)continue;const at=x=>{const g=1.6,e=(1-Math.exp(-g*x))/g;return[c.x+h.v[0]*e+Math.cos(h.w+x*h.q)*.26*Math.min(1,x*1.4)*z,Math.max(T+.05,TOP+h.v[1]*e-6.5*x*x*.9),c.z+h.v[2]*e+Math.sin(h.w+x*h.q)*.26*Math.min(1,x*1.4)*z]},p=at(q),p2=at(q+.0135);
      const d=p2.map((x,j)=>x-p[j]);rib.add({p,v:d.map(x=>x*30),held:true,s:1,c:h.c,life:9,t:1,along:0,seg:[.095*z,Math.hypot(...d)*1.25,.02],k:clamp((2.35-t)/.35)})}
    // drawn here because each piece is stretched by hand
    let n=0;for(const b of rib.a){D.set(...b.v);const L=D.length();if(L>1e-4)Q.setFromUnitVectors(UP,D.divideScalar(L));rib.m.setMatrixAt(n,M.compose(P.set(...b.p),Q,S.set(b.seg[0]*b.k+.0001,b.seg[1]*b.k+.0001,b.seg[2])));rib.m.setColorAt(n,b.c);n++}
    rib.m.count=n;rib.m.visible=n>0&&t<2.35;rib.m.instanceMatrix.needsUpdate=true;rib.m.instanceColor.needsUpdate=true;rib.own=true}}
const puffs=()=>once('puff',()=>bag(cloud(),lam('#ffffff',{emissive:col('#4a4640'),transparent:true,opacity:.62}),90,{tint:true}));

/* ---------- 3. Watermelon ---------- */
// One picture for the whole fruit: skin on the left half, flesh on the right.
const melonMap=()=>once('melonMap',()=>tex(2048,1024,(x)=>{let q=11;const r=(a=1)=>(q=(q*16807)%2147483647)/2147483647*a,W=1024,H=1024;
  x.fillStyle='#79ab4a';x.fillRect(0,0,W,H);
  for(let k=0;k<2600;k++){x.globalAlpha=.16+r(.25);x.fillStyle=['#a5cb6c','#5c9440','#8cbb58','#4b8438'][k%4];x.beginPath();x.ellipse(r(W),r(H),2+r(9),1+r(5),r(3),0,7);x.fill()}
  x.globalAlpha=1; // ten dark stripes with ragged edges and side veins, tapering to both ends
  for(let k=0;k<10;k++)for(const o of[-W,0,W]){const X=(k+.5)*W/10+o,L=[],Z=[];q=100+k*37;for(let y=0;y<=H;y+=8){const t=Math.sin(y/H*PI),w=(17+17*t)+Math.sin(y*.05+k*2)*7+r(15)-7,m=Math.sin(y*.013+k*1.7)*9;L.push([X+m-w,y]);Z.push([X+m+w,y])}
    x.fillStyle='#1d4d25';x.beginPath();L.concat(Z.reverse()).forEach((p,j)=>j?x.lineTo(...p):x.moveTo(...p));x.fill();
    for(let j=0;j<46;j++){const y=30+r(H-60),d=j%2?1:-1;x.strokeStyle=j%3?'#2a6630':'#1d4d25';x.lineWidth=1.5+r(4);x.globalAlpha=.85;x.beginPath();x.moveTo(X+d*18,y);x.bezierCurveTo(X+d*(28+r(12)),y+r(24)-12,X+d*(34+r(10)),y+r(44)-22,X+d*(42+r(12)),y+r(60)-30);x.stroke()}x.globalAlpha=1;
    for(let j=0;j<70;j++){x.globalAlpha=.3;x.fillStyle=j%2?'#0f3518':'#3a7a3a';x.beginPath();x.ellipse(X+r(40)-20,r(H),1+r(4),3+r(12),0,0,7);x.fill()}x.globalAlpha=1}
  // the pale spot where it lay on the ground
  {const g=x.createRadialGradient(560,760,10,560,760,150);g.addColorStop(0,'rgba(240,226,150,.95)');g.addColorStop(.55,'rgba(226,214,130,.7)');g.addColorStop(1,'rgba(226,214,130,0)');x.fillStyle=g;x.fillRect(380,580,360,360)}
  for(let k=0;k<900;k++){x.globalAlpha=.35;x.fillStyle='#dcebb0';x.fillRect(r(W),r(H),1.6,1.6)}x.globalAlpha=1;
  // flesh: middle of the slice is the middle of the left edge of this half
  const cx=W,cy=H/2,R0=500;x.fillStyle='#2f6b30';x.fillRect(W,0,W,H);
  const disc=(k,c)=>{x.fillStyle=c;x.beginPath();x.arc(cx,cy,R0*k,-PI/2,PI/2);x.fill()};disc(.985,'#b9d98a');disc(.965,'#e9f3c8');disc(.93,'#f8f3da');disc(.89,'#ffd0b8');disc(.865,'#ff8c7a');disc(.84,'#fb5a4d');disc(.72,'#f5463c');disc(.42,'#ee3a34');
  x.save();x.beginPath();x.arc(cx,cy,R0*.86,-PI/2,PI/2);x.clip();
  for(let k=0;k<1500;k++){const a=-PI/2+r(PI),d=R0*.86*Math.sqrt(r()),l=6+r(26);x.globalAlpha=.1+r(.25);x.strokeStyle=['#ff8f80','#ffb3a4','#d92a28','#ff6a5c'][k%4];x.lineWidth=1+r(3);x.beginPath();x.moveTo(cx+Math.cos(a)*d,cy+Math.sin(a)*d);x.lineTo(cx+Math.cos(a+.02)*(d+l),cy+Math.sin(a+.02)*(d+l));x.stroke()}
  x.globalAlpha=1;for(const[d,n,o]of[[.36,5,.3],[.53,8,.1],[.69,11,.24]])for(let k=0;k<n;k++){const a=-PI/2+(k+.5+Math.sin(k*7)*.18)/n*PI,X=cx+Math.cos(a)*R0*(d+Math.sin(k*5+o)*.025),Y=cy+Math.sin(a)*R0*d;x.save();x.translate(X,Y);x.rotate(a);
    x.fillStyle='#c4201f';x.beginPath();x.ellipse(0,0,25,15,0,0,7);x.fill();x.fillStyle='#1c100c';x.beginPath();x.moveTo(-21,0);x.quadraticCurveTo(0,-15,17,-8);x.quadraticCurveTo(24,0,17,8);x.quadraticCurveTo(0,15,-21,0);x.fill();x.strokeStyle='#8a6f5e';x.lineWidth=3;x.beginPath();x.moveTo(-4,-5);x.quadraticCurveTo(8,-7,14,-3);x.stroke();x.restore()}
  x.restore()}));
const melonSkin=()=>once('melonSkin',()=>{const m=new THREE.MeshPhongMaterial({map:melonMap(),shininess:46,specular:0x3d463a,side:THREE.DoubleSide});m.map.anisotropy=8;return m});
const ribs=(x,y,z)=>{const r=Math.hypot(x,z),a=Math.atan2(z,x);return 1+.014*Math.cos(a*10)*r-.05*Math.exp(-(r*r)/.02)+.008*Math.sin(a*3+y*4)};
const half=(g,k,w=1)=>{const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setX(i,(u.getX(i)*w+k)/2);return g};
function wedge(n){const w=TAU/n,skin=half(lumpy(new THREE.SphereGeometry(1,14,26,PI-w/2,w,0,PI),ribs),.12,1/n),face=s=>{const g=new THREE.RingGeometry(0,1,30,6,-PI/2,PI),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),d=Math.hypot(x,y);u.setXY(i,.5+x*.488*.5,.5+y*.488);p.setZ(i,d<.84?.018*Math.sin(x*17+s)*Math.sin(y*15):0)}g.computeVertexNormals();return[g,'#fff',0,0,0,0,s,0]};
  return merge([[skin,'#fff'],face(-w/2),face(w/2)])}
const vine=()=>new THREE.CatmullRomCurve3([[0,0,0],[.02,.14,.01],[.1,.25,.03],[.24,.27,.02],[.3,.18,-.06],[.23,.1,-.1],[.17,.17,-.05]].map(p=>new V(...p)));
function watermelon(c,i,z){
  const whole=once('melon',()=>{const g=obj(half(lumpy(new THREE.SphereGeometry(1,80,48),ribs),0),melonSkin()),t=new THREE.Mesh(merge([[new THREE.TubeGeometry(vine(),30,.032,8),'#6f7d35',0,.92],[cyl(.045,.1,.09,10),'#8b9345',0,.96]]),paint());g.add(t);t.castShadow=true;return g}),
    chunk=once('chunk',()=>bag(wedge(7),melonSkin(),12)),bit=once('bit',()=>bag(lumpy(new THREE.IcosahedronGeometry(1,1),(x,y,z)=>(1+.3*Math.sin(x*2.9+1)+.26*Math.sin(y*3.7+z*2)+.16*Math.sin(z*6+x*5))*(y>.3?.62:1)),new THREE.MeshPhongMaterial({emissive:col('#5e1a16'),shininess:60,specular:0x7a5a5a}),420,{tint:true})),seedB=once('seed',()=>bag(ball(1,10).scale(.62,1.1,.36),new THREE.MeshPhongMaterial({color:col('#1f130e'),shininess:70,specular:0x777066}),60)),wet=once('juice',()=>bag(new THREE.CircleGeometry(1,12).rotateX(-PI/2),lam('#d8483c',{transparent:true,opacity:.6,depthWrite:false}),50,{shadow:false}));
  hop(i,.8,.6);const big=1.25*z,POP=.62;let popped=false;
  return t=>{whole.visible=t<POP;whole.children[0].visible=true;
    if(t<POP){const q=clamp(t/.4),k=q<1?1+2.1*(q-1)**3+1.1*(q-1)**2:1,sh=ease(.36,POP,t),s=Math.max(.05,big*k*(1+.12*sh));whole.scale.set(s*1.0,s*(1.06+.13*Math.sin(t*34)*(1-sh)+.02),s);whole.position.set(c.x+Math.sin(t*95)*.07*sh,TOP+whole.scale.y*Math.sqrt(Math.max(0,1-(MR*1.1/s)**2)),c.z+Math.cos(t*83)*.06*sh);whole.rotation.set(0,.6+t*1.2,Math.sin(t*50)*.07*sh);return}
    if(popped)return;popped=true;hop(i,1.1,.6);const y=TOP+big;
    for(let k=0;k<7;k++){const a=(k+.5)/7*TAU+.6;chunk.add({p:[c.x+Math.cos(a)*.3,y,c.z+Math.sin(a)*.3],v:out(a,R(4,7)*z,R(9,15)*z),rot:[0,-a+PI,0],spin:[R(-9,9),R(-6,6),R(-9,9)],s:big*.8,size:.3*z,life:R(1.45,1.7),bounce:.4,in:.001})}
    const J=['#ff5a4e','#ff8a7c','#f8463d'].map(col);
    for(let k=0;k<330;k++){const a=R(TAU),e=R(-.3,1);bit.add({p:[c.x,y,c.z],v:out(a,Math.sqrt(1-e*e)*R(5,13)*z,(e*R(6,13)+5)*z),spin:[R(9),R(9),R(9)],s:R(.025,.095)*z*(R()<.14?1.7:1),size:.05,c:pick(J),life:R(1,1.6),in:.001,hit:(b,on)=>{b.gone=true;if(on)wet.add({p:[b.p[0],T+.012+R(.01),b.p[2]],s:R(.08,.22),held:true,rot:[0,R(TAU),0],life:R(.6,1),out:.5})}})}
    for(let k=0;k<50;k++){const a=R(TAU);seedB.add({p:[c.x,y,c.z],v:out(a,R(3,12)*z,R(3,15)*z),s:.085*z,spin:[R(-12,12),R(-12,12),0],size:.05,life:1.5,bounce:.5,in:.001})}}}

/* ---------- 4. Roman Candle ---------- */
function romanCandle(c,i,z){
  const N=night(),star=once('star',()=>bag(new THREE.OctahedronGeometry(1,0),lit({transparent:true}),900,{tint:true,shadow:false})),puff=puffs(),shell=once('shell',()=>bag(ball(1,10),lit({transparent:true}),8,{tint:true,shadow:false}));hop(i,.5);
  star.m.renderOrder=shell.m.renderOrder=62;
  const K=['#ff3b30','#fff6e0','#3d8bff','#ffc21a','#ff4fa0'],TIP=col('#fff3cf'),gray=col('#cfc8c0');
  const shots=K.map((k,n)=>({k:col(k),t0:.02+n*.2,up:.42,at:[c.x+[-1.7,1.5,-.4,-2.3,1.9][n]*z*.95,TOP+[5.2,6.4,7.4,6.8,4.9][n]*z*.86,c.z+R(-1,1)*z],n}));
  const f=t=>{const k=ease(0,.3,t)*(1-ease(1.75,2.3,t));N.dark.visible=k>.001;N.dark.material.uniforms.k.value=k*.62;
    shell.a.length=0;for(const s of shots){const q=(t-s.t0)/s.up;if(q<0)continue;if(!s.go){s.go=1;hop(i,.7);for(let k=0;k<3;k++)puff.add({p:[c.x,TOP+.1,c.z],v:out(R(TAU),R(.5,2),R(3,6)),g:0,drag:4,s:R(.12,.22)*z,in:.2,life:R(.4,.7),out:.4,bounce:null,c:gray})}
      if(q<1){const e=1-(1-q)**2,p=[mix(c.x,s.at[0],e),mix(TOP,s.at[1],e),mix(c.z,s.at[2],e)];shell.add({p,s:.12*z,c:TIP,t:1,life:9,held:true});
        for(let k=0;k<7;k++)star.add({p:p.map(x=>x+R(-.05,.05)),v:[R(-1.3,1.3),R(-5,-1),R(-1.3,1.3)],g:.35,thin:.5,along:.22,s:R(.025,.055)*z,c:R()<.5?s.k:TIP,life:R(.2,.46),out:.25,bounce:null})}
      else if(!s.boom){s.boom=1;shell.add({p:[...s.at],s:.55*z,c:TIP,t:1,life:9,held:true}); // one white flash, then the flower opens
        for(let k=0;k<130;k++){const y=1-2*(k+.5)/130,a=k*2.39996,r=Math.sqrt(1-y*y),v=(k%4?R(.92,1.05):.5)*13.5*z;star.add({p:[...s.at],v:[Math.cos(a)*r*v,y*v,Math.sin(a)*r*v],drag:3,g:.3,s:(k%4?.055:.05)*z,thin:.42,long:2,along:.95,c:k%4?s.k:TIP,life:R(.7,1.1),out:.55,in:.01,bounce:null})}
        for(let k=0;k<34;k++){const a=R(TAU),e=R(-1,1),d=R(1.8,3.7)*z,q=Math.sqrt(1-e*e);star.add({p:[s.at[0]+Math.cos(a)*q*d,s.at[1]+e*d-.5,s.at[2]+Math.sin(a)*q*d],v:[R(-1,1),R(-2,.5),R(-1,1)],g:.12,s:R(.04,.085)*z,rot:[0,0,R(TAU)],spin:[0,0,R(-20,20)],c:k%2?TIP:s.k,wait:R(.4,.85),life:R(.1,.2),in:.03,out:.08,bounce:null})}}}
    glowOn(N,star,z*.8,.42);{const A=N.bulbs.geometry.attributes.color;N.bulbs.visible=k>.02;for(let j=0;j<A.count;j++)A.setXYZ(j,k*.5,k*.42,k*.28);A.needsUpdate=true}};
  f.end=()=>{star.m.renderOrder=shell.m.renderOrder=0};return f}

/* ---------- 5. Dice Storm ---------- */
const diceMap=()=>once('dmap',()=>tex(768,512,x=>{x.scale(2,2);((x)=>{const q=.27,F=[[[0,0]],[[-q,-q],[q,q]],[[-q,-q],[0,0],[q,q]],[[-q,-q],[q,q],[-q,q],[q,-q]],[[-q,-q],[q,q],[-q,q],[q,-q],[0,0]],[[-q,-q],[q,q],[-q,q],[q,-q],[-q,0],[q,0]]];
  F.forEach((f,i)=>{const X=i%3*128,Y=(i/3|0)*128;x.fillStyle='#fffaf0';x.fillRect(X,Y,128,128);for(const[u,w]of f){const k=f.length===1?17:12.5,a=X+64+u*118,b=Y+64+w*118,D=(r,c,dy=0)=>{x.fillStyle=c;x.beginPath();x.arc(a,b+dy,r,0,7);x.fill()};D(k+2,'#cfc6b4');D(k,'#120b08');D(k-2.5,'#33241c',2)}})})(x)}));
function diceStorm(c,i,z){
  const B=once('dice',()=>{const N=4,g=new THREE.BoxGeometry(1,1,1,N,N,N),u=g.attributes.uv,p=g.attributes.position,n=g.attributes.normal,m=(N+1)**2,rr=.17,q=new V(),b=new V();
    for(let i=0;i<p.count;i++){const f=i/m|0;u.setXY(i,(u.getX(i)+f%3)/3,(u.getY(i)+(f/3|0?0:1))/2);q.set(p.getX(i),p.getY(i),p.getZ(i));b.copy(q).clampScalar(rr-.5,.5-rr);q.sub(b).normalize();n.setXYZ(i,q.x,q.y,q.z);b.addScaledVector(q,rr);p.setXYZ(i,b.x,b.y,b.z)}return bag(g,new THREE.MeshPhongMaterial({map:diceMap(),emissive:col('#45413a'),shininess:70,specular:0x1e1d1a}),190,{tint:true})});
  const W=[col('#ffffff'),col('#ffffff'),col('#ffffff'),col('#ff5a48')];
  for(let k=0;k<170;k++){const w=k/170*.95,a=k*2.4+R(.5),e=Math.sqrt(R());B.add({p:[c.x,TOP,c.z],v:out(a,(1+e*5.2)*z,R(14,21)*z*(1-w*.12)),spin:[R(-16,16),R(-16,16),R(-16,16)],s:(k%23===0?.62:R(.24,.36))*z,size:.14*z,wait:w,life:2.45-w,in:k%23===0?.14:.05,out:.22,bounce:.46,c:pick(W)})}
  let n=0;return t=>{if(t<.95&&t*11>n){n++;hop(i,.55)}}}

// Shiny pool-toy plastic. own: the light it seems to give off itself.
const vinyl=own=>{const m=new THREE.MeshPhongMaterial({vertexColors:true,side:THREE.DoubleSide,shininess:95,specular:0x8a7a7c,emissive:col(own)});
  // vinyl shine: the sky along the edges that turn away from you, and a crisp window of sun
  m.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\nvec3 vN=normalize(normal),vE=normalize(vViewPosition);float rim=pow(1.-abs(dot(vN,vE)),3.);vec3 rr=reflect(-vE,vN);float win=smoothstep(.52,.6,rr.y)*(1.-smoothstep(.74,.82,rr.y))*smoothstep(-.5,-.3,rr.x)*(1.-smoothstep(-.02,.12,rr.x));gl_FragColor.rgb+=vec3(1.,.86,.88)*(rim*.3+win*.34);')};
  return m};
/* ---------- 6. Flamingo: a pool float that blows itself up, then gets away ---------- */
function flamingo(c,i,z){
  const neck=new THREE.CatmullRomCurve3([new V(.75,.1,0),new V(1.12,.75,0),new V(.95,1.5,0),new V(.62,2.1,0),new V(.78,2.62,0),new V(1.2,2.68,0)]);
  const o=once('flam',()=>{const pink='#ff7aa6',hot='#ef4a83',pale='#ffa3c1',seam='#d93b74',W='#fff6ee',K='#1d1413',S=[1,-1],
    shade=(a,b,lo,hi)=>(x,y,w)=>'#'+col(a).lerp(col(b),ease(lo,hi,y)).convertLinearToSRGB().getHexString(),
    // puffy vinyl: the skin pulls in at each welded line
    ring=()=>{const g=new THREE.TorusGeometry(.95,.46,20,70),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),a=Math.atan2(y,x),cx=Math.cos(a)*.95,cy=Math.sin(a)*.95,k=1-.055*Math.pow(Math.abs(Math.cos(a*5)),26)-.018*Math.pow(Math.abs(Math.cos(a*5)),3);p.setXYZ(i,cx+(x-cx)*k,cy+(y-cy)*k,z*k)}g.computeVertexNormals();return g},
    neckG=()=>{const g=new THREE.TubeGeometry(neck,72,.25,16),p=g.attributes.position,n=g.attributes.normal;for(let i=0;i<p.count;i++){const j=Math.floor(i/17)/72,k=.05*(1-j)**2-.022*Math.pow(Math.abs(Math.cos(j*PI*5)),20);p.setXYZ(i,p.getX(i)+n.getX(i)*k,p.getY(i)+n.getY(i)*k,p.getZ(i)+n.getZ(i)*k)}return g},
    beakC=new THREE.CatmullRomCurve3([[0,0,0],[.2,.03,0],[.38,-.03,0],[.5,-.17,0],[.52,-.32,0]].map(p=>new V(...p))),
    beak=()=>{const g=new THREE.TubeGeometry(beakC,28,1,16),p=g.attributes.position,n=g.attributes.normal;for(let i=0;i<p.count;i++){const j=Math.floor(i/17)/28,w=(.2*Math.sqrt(1-j)*(1-j*.25)+.015)-1;p.setXYZ(i,p.getX(i)+n.getX(i)*w,p.getY(i)+n.getY(i)*w,(p.getZ(i)+n.getZ(i)*w)*.85)}g.computeVertexNormals();return g},
    feather=(l,w)=>ball(1,12).scale(l,w,.13),stitch=(r,R0,h)=>[new THREE.TorusGeometry(R0,r,6,80),seam,0,h,0,PI/2];
    const parts=[[ring(),(x,y,w)=>w>.1?hot:w<-.24?pale:pink,0,0,0,PI/2],stitch(.013,1.412,0),stitch(.011,.49,0),[neckG(),shade(hot,pink,.1,1.3)],[ball(.36,28),shade(pink,pale,-.05,.4),1.18,2.66,0,0,0,0,1.08,1,.94],
     [new THREE.TorusGeometry(.342,.011,6,48),seam,1.18,2.66,0,0,0,0,1.08,1,1],[beak(),(x,y,w)=>x>.36?K:x>.33?'#7b5a57':W,1.45,2.62,0],[new THREE.TorusGeometry(.19,.018,8,28),'#ffd9e4',1.47,2.62,0,0,PI/2],
     // tail: five fanned feathers
     ...[-2,-1,0,1,2].map(k=>[feather(.46-.04*Math.abs(k),.15),k%2?pale:hot,-1.52,.44-.03*Math.abs(k),k*.17,k*.32,-k*.24,-.85]),
     // the air plug, on its little tab
     [cyl(.085,.1,.05,18),'#ffd9e4',-.62,.44,-.62],[cyl(.05,.05,.11,14),W,-.62,.5,-.62],[new THREE.TorusGeometry(.05,.013,6,16),'#e9dcd2',-.62,.55,-.62,PI/2]];
    for(const d of S){parts.push([ball(.13,20),W,1.29,2.78,d*.262],[ball(.079,16),K,1.335,2.79,d*.332],[ball(.026,10),'#ffffff',1.375,2.825,d*.388],[new THREE.TorusGeometry(.128,.024,8,24,PI),hot,1.29,2.785,d*.3,0,d*.25,.12],
      ...[0,1,2].map(k=>[new THREE.ConeGeometry(.012,.13,6),K,1.2+k*.085,2.94+(k===1?.018:0),d*.33,d*.5,0,.45-k*.4]),
      // wings: a padded shoulder, then three layers of feathers
      [ball(.46,24),hot,.12,.44,d*.98,d*.3,0,.12,.92,.62,.36],
      ...[[.62,.2,-.28,.34,1.13,.02],[.56,.18,-.24,.52,1.1,.2],[.46,.16,-.16,.68,1.02,.42]].flatMap(([l,w,x,y,zz,t],k)=>[[feather(l,w),[hot,pink,pale][k],x,y,d*zz,d*.3,0,-t],[cyl(.008,.008,l*1.25,5),seam,x,y+.005,d*(zz+.132),d*.3,0,-t+PI/2]]))}
    return obj(merge(parts),vinyl('#40121f'))});
  const puff=puffs(),dir=c.x>0?-1:1,GO=1.42,big=1.12*z;hop(i,1.1);const face=dir>0?-.5:PI+.5;let n=0;
  for(let k=0;k<10;k++)dropBag().add({p:[c.x,TOP,c.z],v:out(R(TAU),R(1,4),R(5,10)),s:R(.05,.11)*z,along:.04,c:pick(WATER),life:1,hit:b=>{b.gone=true}});
  return(t,dt)=>{o.visible=t<2.5;
    if(t<GO){const steps=[0,.16,.32,.48],k=steps.reduce((a,s,j)=>a+.25*(1-Math.exp(-Math.max(0,t-s)*17)*Math.cos(Math.max(0,t-s)*26)),0),s=Math.max(.02,big*k),w=Math.sin(t*11)*Math.exp(-Math.max(0,t-.5)*1.6);
      const sh=ease(1.15,GO,t);o.scale.set(s*(1+.05*w),s*(1-.07*w),s*(1+.05*w));o.position.set(c.x+Math.sin(t*80)*.05*sh,TOP+.5*s+.06*Math.sin(t*6),c.z);o.rotation.set(.1*Math.sin(t*5),face+.35*Math.sin(t*4.4),.12*w);return}
    // the plug comes out: off it goes, round and round, getting smaller
    const q=t-GO,u=q/1.05,s=big*Math.max(.02,(1-u)**.8*.8+.2)*(1-ease(.85,1,u)),a=q*13,rr=Math.min(1,q*4)*1.5*z*(1-u*.35);
    const p=[c.x+dir*(q*1.6)+Math.sin(a)*rr*dir,TOP+.5*big+q*6.4*z+Math.sin(a*1.35)*.7*z,c.z-(1-Math.cos(a))*rr*.6];
    o.position.set(...p);o.scale.set(s*1.15,s*.8*(1+.12*Math.sin(q*60)),s*(1+.12*Math.cos(q*52)));o.rotation.set(a*.6,face-a*dir,a*.9*dir);
    while(n<q*42&&u<.95){n++;puff.add({p:p.map(x=>x+R(-.15,.15)),v:[R(-1.5,1.5),R(-4,-1),R(-1.5,1.5)],g:0,drag:3,s:R(.1,.24)*z,life:R(.3,.55),out:.3,bounce:null,c:WATER[0]})}}}

/* ---------- 7. Twister ---------- */
function twister(c,i,z){
  const swirl=once('swirl',()=>{const t=tex(1024,1024,(x,w,h)=>{x.fillStyle='rgba(196,172,130,.5)';x.fillRect(0,0,w,h);x.lineCap='round';for(let k=0;k<340;k++){const y=(k*245.3)%h,a=(k*389.7)%w,l=w*(.35+(k*211%600)/1000),c=['#f6ead0','#c9b186','#9d8258','#e6d5ae','#8a714c','#fff8e6'][k%6];x.strokeStyle=c;for(const[g,o]of k%4?[[1,.5],[2.6,.16]]:[[9,.1],[16,.08],[24,.06]]){x.lineWidth=(1.5+(k*7)%6)*g;x.globalAlpha=o;for(const o of[-w,0,w])for(const e of[-h,0,h]){x.beginPath();x.moveTo(a+o,y+e);x.bezierCurveTo(a+l*.3+o,y+e-9,a+l*.7+o,y+e+7,a+l+o,y+e-4);x.stroke()}}}});t.wrapS=t.wrapT=THREE.RepeatWrapping;return t});
  const HN=44,mk=(k,op)=>once('tw'+k,()=>{const o=obj(new THREE.CylinderGeometry(1,1,1,44,HN,true),new THREE.MeshLambertMaterial({map:swirl.clone(),transparent:true,opacity:op,side:THREE.DoubleSide,depthWrite:false,emissive:col('#4a4132')}),k===0);o.material.map.needsUpdate=true;o.base=Float32Array.from(o.geometry.attributes.position.array);return o});
  const L=[mk(0,1),mk(1,.8)],leaf=once('leafb',()=>bag((()=>{const sh=new THREE.Shape();sh.moveTo(0,-1.1);sh.bezierCurveTo(.75,-.6,.7,.4,0,1.2);sh.bezierCurveTo(-.7,.4,-.75,-.6,0,-1.1);const g=new THREE.ShapeGeometry(sh,8),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,Math.abs(p.getX(i))*.55+p.getY(i)**2*.12);const j=merge([[g,'#fff'],[cyl(.035,.05,2.5,5),'#d9d2a0',0,-.15,.02]]);j.computeVertexNormals();return j})(),new THREE.MeshLambertMaterial({side:THREE.DoubleSide,vertexColors:true}),110,{tint:true})),dust=puffs();
  const soleShape=g=>{const p=g.attributes.position;for(let i=0;i<p.count;i++){const z=p.getZ(i);p.setX(i,p.getX(i)*(1-.2*Math.exp(-((z+.12)**2)/.05)));p.setY(i,p.getY(i)+.06*z*z)}g.computeVertexNormals();return g};
  const sole=(k,s)=>{const slab=(h,y,c)=>[soleShape(new THREE.CylinderGeometry(1,1,h,28,1).scale(.27,1,.62).translate(0,y,0)),c],st=d=>new THREE.CatmullRomCurve3([[0,.06,.3],[d*.1,.24,.16],[d*.22,.2,-.06],[d*.25,.05,-.2]].map(p=>new V(...p)));
    return merge([slab(.05,0,'#f3ead6'),slab(.05,.045,k),slab(.02,.078,'#256f7c'),...[-1,1].map(d=>[new THREE.TubeGeometry(st(d),14,.032,8),s]),[ball(.05,10),s,0,.09,.3],...[-.35,-.22,-.09,.42].map(q=>[box(.3,.008,.02),'#1d5a65',0,.09+.05*q*q,q])])};
  const chair=()=>{const w='#f2efe6',g='#4fa08a',m='#d9dcd8',P=[],rod=(a,b)=>[new THREE.TubeGeometry(new THREE.LineCurve3(new V(...a),new V(...b)),1,.035,8),m];
    for(const s of[-1,1]){const x=s*.58;P.push(rod([x,-.7,.45],[x,.62,-.1]),rod([x,-.7,-.5],[x,.25,.5]),rod([x,.1,-.4],[x,1.45,-.75]),rod([x,.25,.5],[x,.1,-.4]),[box(.11,.05,.85),'#c98d4a',x,.66,.06],[cyl(.055,.055,.05,10),'#c98d4a',x,.66,.48])}
    P.push(rod([-.58,-.7,.45],[.58,-.7,.45]),rod([-.58,-.7,-.5],[.58,-.7,-.5]),rod([-.58,1.45,-.75],[.58,1.45,-.75]),rod([-.58,.25,.5],[.58,.25,.5]));
    for(let k=0;k<6;k++)P.push([box(1.14,.016,.12),k%2?w:g,0,.12+k*.025,-.34+k*.155,-.16]);for(let k=0;k<8;k++)P.push([box(1.14,.13,.016),k%2?g:w,0,.26+k*.155,-.44-k*.04,-.25]);
    for(let k=0;k<6;k++){const x=-.45+k*.18;P.push([box(.11,.02,.94),k%2?g:w,x,.19,.04,-.16],[box(.11,1.26,.02),k%2?w:g,x,.8,-.57,-.25])}return merge(P)};
  const cap=()=>{const P=[[new THREE.SphereGeometry(.42,30,14,0,TAU,0,PI/2),(x,y,z)=>z>.12?'#f4efe2':'#2f5fb3'],[new THREE.SphereGeometry(.405,24,10,0,TAU,0,PI/2),'#1c3c70'],[ball(.045,10),'#d8321f',0,.425,0],[new THREE.TorusGeometry(.419,.014,6,40),'#234a8f',0,.012,0,PI/2]];
    for(let k=0;k<6;k++)P.push([new THREE.TorusGeometry(.421,.006,5,20,PI/2),'#234a8f',0,0,0,0,k/6*TAU,0],[new THREE.TorusGeometry(.022,.007,5,10),'#234a8f',Math.cos(k/6*TAU+.5)*.3,.3,Math.sin(k/6*TAU+.5)*.3,.8,0,0]);
    const b=new THREE.CylinderGeometry(.42,.42,.028,30,3,false,-1.15,2.3),p=b.attributes.position;for(let i=0;i<p.count;i++){const z=p.getZ(i),x=p.getX(i);if(x*x+z*z<.001){p.setXYZ(i,0,p.getY(i),.34);continue}p.setZ(i,z*1.65);p.setY(i,p.getY(i)-x*x*.45-(z>.3?.05*(z-.3):0))}b.computeVertexNormals();P.push([b,'#d8321f',0,.03,.08],[box(.2,.13,.02),'#d8321f',0,.2,.385,-.45]);return merge(P)};
  const cup=()=>merge([[cyl(.3,.235,.62,28,true),(x,y)=>y>0?'#d8321f':'#d8321f',0,.02],[cyl(.29,.225,.62,28,true),'#f6f1ea',0,.03],[cyl(.235,.225,.05,28),'#b3271a',0,-.31,0],[new THREE.TorusGeometry(.3,.024,8,30),'#ffffff',0,.33,0,PI/2],...[-.18,-.1,.17].map(y=>[new THREE.TorusGeometry(.269+y*.105,.008,5,30),'#a92114',0,y+.02,0,PI/2])]);
  const things=once('junk',()=>[[chair,1.15,.0,.62],[()=>sole('#2f8f9e','#fff8ea'),.95,2.1,.34],[()=>sole('#2f8f9e','#fff8ea'),.95,4.4,.8],[cap,1.15,3.3,.5],[cup,1.05,5.2,.24],[cup,1.05,1.1,.9]].map(([g,s,a,h])=>({o:obj(g(),paint()),s,a,h})));
  hop(i,1.2);const K=['#6f9a3a','#a8b84a','#c98a34','#557f30'].map(col),lv=Array.from({length:95},()=>({a:R(TAU),h:R(),r:R(.9,1.45),w:R(7,11),s:R(.08,.17),k:pick(K),d:R(.5)}));let n=0;
  const rad=y=>MR*.75+1.75*y**1.55*z,bend=(y,t)=>[Math.sin(t*4.2+y*3.4)*.5*y*z,Math.cos(t*3.6+y*2.8)*.35*y*z],HH=8.2*z;
  return(t,dt)=>{const up=ease(0,.5,t),gone=ease(1.75,2.35,t),k=up*(1-gone),lift=gone*3.5*z;
    L.forEach((o,j)=>{o.visible=k>.02;const A=o.geometry.attributes.position.array;for(let q=0;q<A.length/3;q++){const x=o.base[q*3],y=o.base[q*3+1]+.5,w=o.base[q*3+2],a=Math.atan2(w,x),b=bend(y,t),r=rad(y)*(j?.72:1)*(.25+.75*k)*(1+.07*Math.sin(a*3+y*20-t*20));A[q*3]=Math.cos(a)*r+b[0];A[q*3+1]=y*HH*up;A[q*3+2]=Math.sin(a)*r+b[1]}
      o.geometry.attributes.position.needsUpdate=true;o.geometry.computeVertexNormals();o.position.set(c.x,TOP-.1+lift,c.z);o.material.map.offset.set(t*(j?2.4:1.7),-t*(j?.9:.6));o.material.map.repeat.set(j?1:2,j?1.4:1.6);o.material.opacity=(j?.85:1)*(1-gone)});
    leaf.a.length=0;for(const l of lv){const q=t-l.d;if(q<0)continue;const h=(l.h+q*.42)%1,b=bend(h,t),a=l.a+q*l.w*(1.5-h*.6),r=rad(h)*l.r+gone*2.6;leaf.add({p:[c.x+b[0]+Math.cos(a)*r,TOP+h*HH*up+lift*.4,c.z+b[1]+Math.sin(a)*r],rot:[a*2,a,q*9],s:l.s*z*clamp(q*5)*(1-ease(2.0,2.45,t)),c:l.k,held:true,t:1,life:9})}
    for(const u of things){const q=Math.max(0,t-.18),h=clamp(u.h*ease(0,.75,q)+.05*Math.sin(t*5+u.a)),b=bend(h,t),a=u.a+q*7.2,r=rad(h)+.62*z+gone*3.2;u.o.visible=t>.18&&t<2.5;u.o.position.set(c.x+b[0]+Math.cos(a)*r*ease(0,.4,q),TOP+h*HH+lift*.3,c.z+b[1]+Math.sin(a)*r*ease(0,.4,q));u.o.rotation.set(q*3+u.a,a*1.3,q*2.2);u.o.scale.setScalar(u.s*z*ease(0,.3,q)*(1-ease(2.05,2.45,t))+.001)}
    while(n<t*30&&t<1.7){n++;const a=R(TAU);dust.add({p:[c.x+Math.cos(a)*MR*.5,TOP,c.z+Math.sin(a)*MR*.5],v:[-Math.sin(a)*2.5,R(3,6),Math.cos(a)*2.5],g:0,drag:3,s:R(.1,.24)*z,in:.2,life:R(.35,.6),out:.35,bounce:null,c:col('#dcc9a4')})}}}

// The dark sheet, the lamps and the glow that Lights Out and Roman Candle share are made in night() below.
// The dots shrink with the splash, so the near cups do not burn out to white.
const glowOn=(N,bag,z,much,gold)=>{N.spk.material.size=z;const P=N.spk.geometry.attributes.position,A=N.spk.geometry.attributes.color;let m=0;for(const b of bag.a){if(m>=P.count)break;if(b.wait>0)continue;const f=clamp((b.life-b.t)/.4)*much,c=gold||b.c;P.setXYZ(m,...b.p);A.setXYZ(m,f*c.r,f*c.g,f*c.b);m++}for(;m<P.count;m++)A.setXYZ(m,0,0,0);P.needsUpdate=A.needsUpdate=true;N.spk.visible=true};
const night=()=>once('night',()=>{const mul={transparent:true,depthTest:false,depthWrite:false,toneMapped:false};
    const dark=obj(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({...mul,uniforms:{k:{value:0}},vertexShader:'void main(){gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'uniform float k;void main(){gl_FragColor=vec4(mix(vec3(1.),vec3(.18,.24,.48),k),1.);}',blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor}),false);dark.renderOrder=50;
    const soft=tex(128,128,(x,w)=>{const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'#fff');g.addColorStop(.45,'#e8d9b8');g.addColorStop(1,'#000');x.fillStyle=g;x.fillRect(0,0,w,w)});
    const pools=[0,1,2].map(k=>{const p=obj(new THREE.PlaneGeometry(1,1).rotateX(-PI/2),new THREE.MeshBasicMaterial({map:soft,transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.DstColorFactor,blendDst:THREE.OneFactor}),false);p.renderOrder=52+k;return p});
    const beams=[0,1,2,3].map(()=>{const b=obj(new THREE.CylinderGeometry(.12,.62,1,20,1,true).translate(0,-.5,0),new THREE.ShaderMaterial({uniforms:{k:{value:0},t:{value:0}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,vertexShader:'varying vec3 n,v;varying vec2 u;void main(){u=uv;vec4 p=modelViewMatrix*vec4(position,1.);v=-p.xyz;n=normalMatrix*vec3(normal.x,0.,normal.z);gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec3 n,v;varying vec2 u;uniform float k,t;void main(){float e=abs(dot(normalize(n),normalize(v)));float s=.82+.18*sin(u.x*44.+u.y*9.+t*1.5)*sin(u.x*17.-t);float a=pow(e,2.2)*(.13+.55*u.y*u.y)*s*k;gl_FragColor=vec4(vec3(1.,.86,.6)*a,1.);}'}),false);b.renderOrder=60;return b});
    const dot=tex(64,64,(x)=>{const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.18,'rgba(255,244,214,.95)');g.addColorStop(.4,'rgba(255,200,110,.3)');g.addColorStop(1,'rgba(255,190,90,0)');x.fillStyle=g;x.fillRect(0,0,64,64)});
    const pts=(P,s)=>{const o=new THREE.Points(new THREE.BufferGeometry().setFromPoints(P),new THREE.PointsMaterial({map:dot,size:s,vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));o.geometry.setAttribute('color',new THREE.Float32BufferAttribute(P.flatMap(()=>[0,0,0]),3));o.frustumCulled=false;o.visible=false;o.renderOrder=61;o.material.depthTest=s<2;root.add(o);return o};
    const bulbs=[];for(let k=1;k<20;k+=2){const x=-5+k*.5;bulbs.push(new V(x,10+.35*(x/5)**2-.3,0))}
    let q=5;const r=()=>(q=(q*16807)%2147483647)/2147483647,phones=[];for(let k=0;k<46;k++)phones.push(new V(-15+r()*30,1.6+r()*4.2,-13.2+r()*.8));
    const spk=pts(Array.from({length:900},()=>new V(0,-50,0)),1.1);spk.renderOrder=63;const mr=pts(Array.from({length:90},(_,k)=>new V((r()-.5)*3.4,r()*7,(r()-.5)*3)),.11);
    return{dark,pools,beams,spk,motes:mr,bulbs:Object.assign(pts(bulbs,2.6),{lamp:1}),phones:pts(phones,.85)}});
/* ---------- 8. Lights Out: the whole yard goes dark and every light turns to the cup ---------- */
function lightsOut(c,i,z){
  const N=night();
  const star=once('star',()=>bag(new THREE.OctahedronGeometry(1,0),lit({transparent:true}),900,{tint:true,shadow:false})),gold=['#ffd34a','#fff3c4','#ffb21a'].map(col);
  const GOLD={r:1,g:.72,b:.3},cup=cups[i],kids=cup.children,HIT=.5;let n=0,boom=false;
  const front=on=>{[...kids,...die.children].forEach((m,k)=>{m.renderOrder=on?56+k*.1:0;for(const w of[].concat(m.material))w.transparent=on})};front(true);star.m.renderOrder=62;
  const f=(t,dt)=>{const k=ease(0,.22,t)*(1-ease(2.15,2.5,t));N.dark.visible=k>.001;N.dark.material.uniforms.k.value=k;
    const on=ease(.2,HIT,t)*(1-ease(2.1,2.45,t)),pulse=1+.12*Math.sin(t*9);
    N.pools.forEach((p,j)=>{p.visible=on>.01;p.material.color.setRGB(on,on*.8,on*.46);p.position.set(c.x,T+.02+j*.004,c.z);p.scale.setScalar((j<2?3.4:2.2)*z*pulse*1.4)});
    N.beams.forEach((b,j)=>{const a=[-2.5,-.65,.65+PI*.6,2.5+PI*.06][j],from=new V(c.x+Math.cos(a)*7,15,c.z+Math.sin(a)*5-2),sw=1-ease(.12,HIT,t),to=new V(c.x+Math.sin(t*9+j*1.7)*5*sw,TOP-.35,c.z+Math.cos(t*8+j*2.1)*4*sw);b.visible=k>.02;b.material.uniforms.k.value=k*.75;b.material.uniforms.t.value=t+j*3;b.position.copy(from);D.copy(from).sub(to);const len=D.length();b.quaternion.setFromUnitVectors(UP,D.divideScalar(len));b.scale.set(z*1.1,len,z*1.1)});
    const paintP=(o,g)=>{o.visible=k>.02;const A=o.geometry.attributes.color;for(let j=0;j<A.count;j++){const v=g(j)*k;A.setXYZ(j,v,v*.93,v*.78)}A.needsUpdate=true};
    paintP(N.bulbs,j=>t<HIT?0:.35+.65*(.5+.5*Math.sin(t*15-j*1.25)));paintP(N.phones,j=>ease(.35+j%7*.07,.6+j%7*.07,t)*(.55+.45*Math.sin(t*5+j*2.4)));
    N.motes.position.set(c.x-Math.sin(t*.6)*.3,TOP-.5+t*.25,c.z);paintP(N.motes,j=>on*(.35+.35*Math.sin(t*4+j*1.9)));
    glowOn(N,star,z,z<1?.5:.75,GOLD);
    if(t>=HIT&&!boom){boom=true;hop(i,1.2);for(let j=0;j<64;j++){const a=j/64*TAU;star.add({p:[c.x,TOP,c.z],v:out(a,(j%2?9:6)*z,(j%2?6:12)*z),drag:1.6,g:.45,s:.055*z,thin:.5,long:1.5,along:.42,c:pick(gold),life:R(.7,1),out:.5,bounce:.4,size:.05})}}
    while(n<(t-HIT)*330&&t<1.75){n++;const a=R(TAU);star.add({p:[c.x,TOP,c.z],v:out(a,R(0,3.4)*z,R(13,20.5)*z),g:.72,s:R(.028,.06)*z,thin:.55,long:1.5,along:.3,c:pick(gold),life:R(.7,1.15),out:.35,size:.05,bounce:.35})}};
  f.end=()=>{front(false);star.m.renderOrder=0};return f}

/* ---------- 9. Shark Attack, the Pool Party prize: a beach ball shoots out, a pool-toy shark goes after it, bites it and dives back in ---------- */
const BEACH=['#e8322a','#fff8ea','#1f6fd6','#fff8ea','#ffc51f','#fff8ea'];
// The shark lies along x with its nose at +1.86, y is its back. Everything from the hinge forward under the mouth is the jaw.
const HINGE=[.5,-.1],NOSE=1.86,TAIL=2.35;
const sharkShape=()=>once('sharkShape',()=>{
  const S=[1,-1],BLUE='#2f8fd8',DEEP='#1c6db4',PALE='#58b2ee',WHITE='#fffaf0',SEAM='#17598f',GUM='#e2364a',RED='#b51f35',K='#14161c';
  // a skin pulled over ribs. rib: [x, middle, up, down, half width]; f gives the color from the angle and x
  const loft=(ribs,n,f,m=5)=>{const c=[0,1,2,3,4].map(k=>new THREE.CatmullRomCurve3(ribs.map((r,i)=>new V(i,r[k],0)),false,'catmullrom',.5)),N=(ribs.length-1)*m,P=[],K=[],I=[],q=new V();
    for(let j=0;j<=N;j++){const r=c.map(k=>k.getPoint(j/N,q).y);for(let i=0;i<=n;i++){const a=i/n*TAU,s=Math.sin(a),w=Math.cos(a),puff=1-.02*Math.pow(Math.abs(Math.sin(r[0]*3.1)),24);P.push(r[0],r[1]+s*Math.max(.001,s>0?r[2]:r[3])*puff,w*Math.max(.001,r[4])*puff);K.push(f(s,r[0],w))}}
    for(let j=0;j<N;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i,b=a+n+1;I.push(a,a+1,b,b,a+1,b+1)}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(P.length/3*2),2));g.setIndex(I);g.computeVertexNormals();
    // the first and last line of each ring are the same line
    const M=g.attributes.normal;for(let j=0;j<=N;j++){const l=j*(n+1),e=l+n;q.set(M.getX(l)+M.getX(e),M.getY(l)+M.getY(e),M.getZ(l)+M.getZ(e)).normalize();M.setXYZ(l,q.x,q.y,q.z);M.setXYZ(e,q.x,q.y,q.z)}
    const h=g.toNonIndexed(),C=I.map(k=>K[k]);h.isPainted=C;return h};
  // a puffy fin from an outline: thick in the middle, thin at the edge
  const fin=(pts,th)=>{const sh=new THREE.Shape(pts.map(p=>new THREE.Vector2(...p)));return new THREE.ExtrudeGeometry(new THREE.Shape(new THREE.SplineCurve([...pts,pts[0]].map(p=>new THREE.Vector2(...p))).getPoints(30)),{depth:th*.3,bevelEnabled:true,bevelThickness:th*.5,bevelSize:.045,bevelOffset:-.045,bevelSegments:4}).translate(0,0,-th*.15)};
  const hide=(s,x)=>s>.02?(s>.75?BLUE:BLUE):s>-.06?SEAM:WHITE;
  const top=[loft([[-1.86,.05,.02,.02,.02],[-1.75,.05,.13,.12,.09],[-1.4,.03,.19,.17,.14],[-.85,0,.4,.34,.33],[-.2,0,.62,.55,.54],[.35,0,.68,.58,.6],[.62,.05,.66,.3,.6],[.8,.1,.62,.13,.58],[1.15,.14,.52,.13,.5],[1.5,.18,.36,.12,.38],[1.75,.2,.19,.1,.22],[1.86,.2,.02,.02,.02]],26,(s,x,w)=>x>.66&&s<-.25?(s<-.5?RED:GUM):hide(s,x)),0];
  const jaw=[loft([[.3,-.3,.16,.2,.4],[.55,-.32,.18,.26,.53],[.85,-.34,.16,.22,.5],[1.2,-.33,.14,.17,.4],[1.48,-.3,.1,.11,.24],[1.6,-.28,.02,.02,.02]],22,(s,x)=>s>.55?RED:s>.2?GUM:WHITE,4),0];
  const U=[top],J=[jaw,[ball(.3,14),'#ff7f8e',.95,-.24,0,0,0,.05,1.15,.32,.75]];
  // teeth: big, white and a bit silly
  const tooth=()=>new THREE.ConeGeometry(.062,.2,7);
  for(const d of S){for(let k=0;k<7;k++){const q=k/6.4,x=.82+q*.92,w=.52*Math.sqrt(Math.max(0,1-q**2.3))+.03;U.push([tooth(),WHITE,x,-.045+q*.1,d*w,PI,0,d*-.0,1,1-.25*q,.7])}
    for(let k=0;k<6;k++){const q=k/5.5,x=.78+q*.7,w=.45*Math.sqrt(Math.max(0,1-q**2.2))+.02;J.push([tooth(),WHITE,x,-.12,d*w,0,0,0,.9,.85-.15*q,.65])}
    // eyes with a heavy lid, so he looks like trouble but not scary
    U.push([ball(.155,18),WHITE,.98,.44,d*.4],[ball(.088,14),K,1.045,.46,d*.5],[ball(.03,8),'#ffffff',1.09,.51,d*.555],[new THREE.SphereGeometry(.172,18,8,0,TAU,0,PI*.42),DEEP,.98,.45,d*.4,d*-.18,0,-.42]);
    for(let k=0;k<3;k++){const x=.34-k*.17;U.push([new THREE.TorusGeometry(.26,.017,6,14,1.5),SEAM,x-.2,.0,d*(.585-k*.012),0,d*.05,-.6,1,1,1])}
    // side fins, and the two little ones by the tail
    U.push([fin([[.32,0],[-.18,0],[-.62,-.86],[-.42,-.95],[-.02,-.68]],.15),DEEP,.18,-.22,d*.44,d*-.95],[fin([[.14,0],[-.12,0],[-.3,-.34],[-.16,-.38]],.09),DEEP,-.95,-.2,d*.2,d*-.6]);
    U.push([new THREE.TorusGeometry(.13,.035,8,18,PI),WHITE,-.28,.5,d*.3,d*.55,0,0])}
  U.push([fin([[.42,-.1],[-.38,-.1],[-.52,.72],[-.36,.86],[-.08,.62]],.17),DEEP,-.05,.62,0],[fin([[.12,.12],[.1,-.1],[-.22,-.62],[-.44,-.6],[-.24,0],[-.52,.92],[-.3,1.0],[-.02,.62]],.14),DEEP,-1.82,.05,0],
    [cyl(.07,.08,.05,14),'#cfe6f7',-.72,.42,0],[cyl(.042,.042,.1,12),WHITE,-.72,.47,0]);
  // paint, join, then share the corners that are the same, so there is less to bend every frame
  const join=parts=>merge(parts.map(([g,c,...q])=>{let n=0;return[g,g.isPainted?()=>g.isPainted[n++]:c,...q]})),A=join(U),B=join(J),P=[],Nn=[],C=[],F=[],I=[],seen={};
  [A,B].forEach((g,j)=>{const p=g.attributes.position,n=g.attributes.normal,c=g.attributes.color;for(let k=0;k<p.count;k++){const key=[j,...[p.getX(k),p.getY(k),p.getZ(k)].map(v=>Math.round(v*2e3)),...[n.getX(k),n.getY(k),n.getZ(k)].map(v=>Math.round(v*12)),Math.round(c.getX(k)*99),Math.round(c.getY(k)*99)].join();
    if(seen[key]===undefined){seen[key]=P.length/3;P.push(p.getX(k),p.getY(k),p.getZ(k));Nn.push(n.getX(k),n.getY(k),n.getZ(k));C.push(c.getX(k),c.getY(k),c.getZ(k));F.push(j)}I.push(seen[key])}});
  return{P,N:Nn,C,F,I}});
function shark(c,i,z){
  const Z=sharkShape(),o=once('sharkM',()=>{const g=new THREE.BufferGeometry(),f=n=>new THREE.Float32BufferAttribute(n,3);g.setAttribute('position',f(Z.P));g.setAttribute('normal',f(Z.N));g.setAttribute('color',f(Z.C));g.setIndex(Z.I);return obj(g,vinyl('#0c2233'))});
  const ballG=()=>{const g=new THREE.SphereGeometry(1,36,20);return merge([[g,'#fff']])};
  const toy=once('beach',()=>{const g=ballG(),p=g.attributes.position,k=g.attributes.color;for(let j=0;j<p.count;j+=3){let x=0,y=0,w=0;for(let q=0;q<3;q++){x+=p.getX(j+q)/3;y+=p.getY(j+q)/3;w+=p.getZ(j+q)/3}const C=col(Math.abs(y)>.955?'#fff8ea':BEACH[Math.floor(((Math.atan2(w,x)+TAU)%TAU)/TAU*6)%6]);for(let q=0;q<3;q++)k.setXYZ(j+q,C.r,C.g,C.b)}return obj(g,vinyl('#1c1a18'))});
  const gore=once('gore',()=>bag(new THREE.SphereGeometry(1,5,12,0,TAU/6,.12,PI-.24),new THREE.MeshPhongMaterial({side:THREE.DoubleSide,shininess:90,specular:0x777777}),40,{tint:true}));
  const wet=wetBag(),drop=dropBag(),column=spout(c,z),dir=c.x>0?-1:1,big=.95*z,HIGH=4.7*z,SIDE=1.4*z,GO=.5,BITE=.98,IN=1.72,GONE=2.06,splash=(n,lo,hi,w)=>{for(let k=0;k<n;k++){const a=R(TAU),e=Math.sqrt(R());drop.add({p:[c.x+Math.cos(a)*e*MR*.8,TOP,c.z+Math.sin(a)*e*MR*.8],v:out(a,(.25+e)*w*z,R(lo,hi)*z),s:R(.035,.095)*z,size:.05,along:.075,c:WATER[R()<.45?0:R()<.5?1:2],life:R(.8,1.3),out:.4,hit:(b,on)=>splat(wet,b,on)})}};
  // the way it swims: up out of the cup, over the top and back down into the cup. Measured once, so it moves at a speed we choose.
  const yaw=.32*dir,way=q=>{const h=HIGH*Math.sin(PI*q);return[(SIDE*Math.sin(TAU*q)+.85*z*Math.sin(PI*q))*open(h,z*.7),h]},M=160,line=[[0,0,0]];for(let k=1;k<=M;k++){const a=way((k-1)/M),b=way(k/M);line.push([...b,line[k-1][2]+Math.hypot(b[0]-a[0],b[1]-a[1])])}const L=line[M][2];
  const on=d=>{if(d<=0)return[0,d,0,1];if(d>=L)return[0,L-d,0,-1];let a=0,b=M;while(b-a>1){const m=(a+b)>>1;line[m][2]<=d?a=m:b=m}const A=line[a],B=line[b],k=(d-A[2])/(B[2]-A[2]);const g=j=>{const p=line[Math.max(0,j-1)],n=line[Math.min(M,j+1)],l=Math.hypot(n[0]-p[0],n[1]-p[1]);return[(n[0]-p[0])/l,(n[1]-p[1])/l]},u=g(a),v=g(b);let x=mix(u[0],v[0],k),y=mix(u[1],v[1],k);const l=Math.hypot(x,y);return[mix(A[0],B[0],k),mix(A[1],B[1],k),x/l,y/l]};
  // where its nose is, in feet along the way: out fast, slow over the top, down fast
  const LEN=(NOSE+TAIL)*big,KEY=[[GO,-.2,14],[BITE,L*.44,8.2],[1.32,L*.6,7.5],[IN,L,15],[GONE,L+LEN+.3,13]],nose=t=>{let k=0;while(k<KEY.length-2&&t>KEY[k+1][0])k++;const[a,p,m]=KEY[k],[b,q,n]=KEY[k+1],h=b-a,u=clamp((t-a)/h),v=1-u;return(1+2*u)*v*v*p+u*v*v*h*m*z+u*u*(3-2*u)*q-u*u*v*h*n*z};
  const catchAt=(()=>{const p=on(L*.44-.12*z);return[p[0],p[1]]})(),cy=Math.cos(yaw),sy=Math.sin(yaw);
  const foam=Array.from({length:60},(_,k)=>{const b={p:[c.x,TOP,c.z],v:[0,0,0],held:true,s:R(.08,.17)*z,c:WATER[k%5<3?0:1],life:2.55,in:.1,out:.1,wait:0};drop.add(b);return{b:drop.a[drop.a.length-1],s:b.s,a:k*2.4,e:Math.sqrt((k+.5)/60),w:R(TAU)}});
  hop(i,.9,.5);splash(70,8,15,4);let popped=false,burst=false,back=false,n=0;
  return(t,dt)=>{
    // the ball: up on a squirt of water, then it hangs there a moment too long
    toy.visible=t<BITE;if(toy.visible){const q=clamp(t/(BITE-.06)),e=1-(1-q)**2.4,r=.8*z*(.12+.88*ease(0,.24,t)),x=dir*catchAt[0]*e*ease(.05,.8,q),y=TOP+catchAt[1]*e+.12*Math.sin(t*9)*q;toy.scale.setScalar(Math.min(r,MR*.9+Math.max(0,y-TOP)*.8));toy.position.set(c.x+x*cy,y,c.z-x*sy+.05);toy.rotation.set(t*3.1,t*2.2,.5+t*2)}
    const up1=ease(0,.14,t)*(1-ease(.2,.5,t)),up2=ease(GO-.03,GO+.13,t)*(1-ease(GO+.3,GO+.72,t)),up3=ease(GONE-.12,GONE+.03,t)*(1-ease(GONE+.12,GONE+.46,t)),H=Math.max(1.5*up1,2.7*up2,3.5*up3)*z;column.at(t,H,.22,0);
    for(const f of foam){const w=mix(MR*.6,.62*column.W,open(H,z))*f.e;f.b.s=f.s*ease(.1,.7,H)+1e-4; // no water, no foam
      f.b.p[0]=c.x+Math.cos(f.a+t)*w+Math.sin(4+t*5)*.07;f.b.p[1]=TOP+H-(.42*f.e**3*z-.1*Math.sin(t*9+f.w)*z)*ease(0,.8,H);f.b.p[2]=c.z+Math.sin(f.a+t)*w}
    if(t>=GO&&!burst){burst=true;hop(i,1.2,.35);splash(170,9,20,4.6)}
    if(t>=GONE-.1&&!back){back=true;hop(i,1.2,.4);splash(210,9,21,5)}
    while(n<Math.min(t-GO,1.2)*70){n++;if(o.visible){const j=Math.floor(R()*Z.P.length/3)*3,A=o.geometry.attributes.position.array;if(A[j+1]>.4)drop.add({p:[c.x+A[j],TOP+A[j+1],c.z+A[j+2]],v:[R(-1.5,1.5),R(-2,2),R(-1.5,1.5)],s:R(.03,.07)*z,size:.04,along:.07,c:pick(WATER),life:1.2,hit:(b,on)=>splat(wet,b,on)})}else{R();R();R();R();R();R()}}
    if(t>=BITE&&!popped){popped=true;const p=[c.x+dir*catchAt[0]*cy,TOP+catchAt[1],c.z-dir*catchAt[0]*sy];
      for(let k=0;k<6;k++){const a=k/6*TAU+.4;gore.add({p:[p[0]+Math.cos(a)*.3*z,p[1]+Math.sin(a)*.3*z,p[2]+.1],v:[Math.cos(a)*R(6,9)*z,Math.sin(a)*R(5,8)*z+3,R(-2,5)*z],drag:1.1,g:.75,s:.74*z,spin:[R(-10,10),R(-10,10),R(-10,10)],c:col(BEACH[k]),life:R(.9,1.15),in:.001,out:.35,size:.1,bounce:.3})}
      for(let k=0;k<34;k++){const a=R(TAU),e=R(4,12)*z;gore.add({p:[...p],v:[Math.cos(a)*e,Math.sin(a)*e+2,R(-5,5)*z],drag:2,g:.6,s:R(.08,.19)*z,spin:[R(-14,14),R(-14,14),R(-14,14)],c:col(BEACH[k%6]),life:R(.6,1.1),in:.001,out:.3,size:.05,bounce:.3})}}
    // the shark: every corner is carried along the way, and squeezed to fit wherever it passes through the opening
    const d=nose(t);o.visible=t>=GO&&d<L+LEN;if(!o.visible)return;
    const wide_=ease(GO+.02,GO+.2,t),shut=ease(BITE-.045,BITE,t),chew=t>BITE?.3*Math.exp(-(t-BITE)*5)*Math.abs(Math.sin((t-BITE)*24)):0,grin=.16*ease(BITE+.2,BITE+.4,t),gape=mix(.12+.62*wide_,0,shut)+chew+grin*(1-ease(IN-.12,IN,t)),ca=Math.cos(-gape),sa=Math.sin(-gape),lift=gape*.32,cl=Math.cos(lift),sl=Math.sin(lift),wag=t*17;
    const G_=o.geometry,A=G_.attributes.position.array,B=G_.attributes.normal.array;
    for(let k=0;k<Z.F.length;k++){const j=k*3;let x=Z.P[j],y=Z.P[j+1],w=Z.P[j+2],nx=Z.N[j],ny=Z.N[j+1],nz=Z.N[j+2];
      if(Z.F[k]){const a=x-HINGE[0],b=y-HINGE[1];x=HINGE[0]+a*ca-b*sa;y=HINGE[1]+a*sa+b*ca;const q=nx;nx=q*ca-ny*sa;ny=q*sa+ny*ca}
      else if(x>HINGE[0]){const f=ease(.4,.9,x),cf=mix(1,cl,f),sf=mix(0,sl,f),a=x-HINGE[0],b=y-HINGE[1];x=HINGE[0]+a*cf-b*sf;y=HINGE[1]+a*sf+b*cf;const q=nx;nx=q*cf-ny*sf;ny=q*sf+ny*cf}
      const bend=clamp((.2-x)/2.2);w+=.42*bend*bend*Math.sin(wag+x*1.6); // the tail beats side to side
      const P_=on(d-(NOSE-x)*big),h=P_[1],fit=h<=0?.24:1,room=h<=0?MR*.8/(.95*big):mix(MR*.85/(.95*big),1,ease(0,1.5*z,h)),K=Math.min(1,room)*(h<-.45?0:1);
      const a=y*big*K,X=P_[0]+P_[3]*a,Y=P_[1]-P_[2]*a,mx=nx*P_[2]+ny*P_[3],my=nx*P_[3]-ny*P_[2],W=w*big*K;
      A[j]=dir*X*cy+W*sy;A[j+1]=Math.max(Y,-.45);A[j+2]=-dir*X*sy+W*cy;B[j]=dir*mx*cy+nz*sy;B[j+1]=my;B[j+2]=-dir*mx*sy+nz*cy}
    G_.attributes.position.needsUpdate=G_.attributes.normal.needsUpdate=true;o.position.set(c.x,TOP,c.z)}}

const LIST=[
 {id:'cannonball',name:'Cannonball',len:1.9,f:cannonball},{id:'game-day',name:'Game Day',len:2.4,f:gameDay,colors:true},{id:'watermelon',name:'Watermelon',len:2.3,f:watermelon},{id:'roman-candle',name:'Roman Candle',len:2.3,f:romanCandle},
 {id:'dice-storm',name:'Dice Storm',len:2.45,f:diceStorm},{id:'twister',name:'Twister',len:2.5,f:twister},{id:'flamingo',name:'Flamingo',len:2.5,f:flamingo},{id:'lights-out',name:'Lights Out',len:2.55,f:lightsOut},
 {id:'shark',name:'Shark Attack',len:2.6,f:shark}];
let now=null;
const bags=()=>Object.values(kit).filter(k=>k&&k.step);
function stop(){if(now&&now.up.end)now.up.end();now=null;for(const b of bags())b.clear();root.traverse(o=>{if(o!==root)o.visible=false});for(const k of Object.values(kit))if(k)k.own=false}
return{LIST,root,kit,stop,get now(){return now},
 play(id,i,{seed:s=1+Math.floor(Math.random()*2e9),colors=['#c8102e','#ffffff'],near=false,mouth}={}){stop();seed=s;TOP=mouth?mouth.top:T+CH;MR=mouth?mouth.r:RIM;const e=LIST.find(x=>x.id===id),c=mouth?{x:mouth.x,z:mouth.z}:{x:CUPS[i][0],z:CUPS[i][1]};now={e,t:0,up:e.f(c,i,near?.72:1.12,{colors})};return e.len},
 update(dt){if(!now)return;now.t+=dt;if(now.t>=now.e.len+.1){stop();return}for(const b of bags())if(!b.own)b.step(dt);now.up(now.t,dt);for(const b of bags())if(!b.own)b.draw()},
 cost(){let calls=0,tris=0;root.traverse(o=>{if(o.visible&&o.geometry){calls++;const g=o.geometry;tris+=(g.index?g.index.count:g.attributes.position.count)/3*(o.isInstancedMesh?o.count:1)}});return{calls,tris:Math.round(tris)}}}};
