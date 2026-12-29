/* The backyard around the table. Modelled and lit in Blender (see the blender folder), so on the phone it is plain painted surfaces:
   five draw calls, and only the lawn takes live shadows from the players and the table. */
window.buildYard=(scene,ren)=>{
const SUN=[-.6855,.5603,.4649],col=(r,g,b)=>new THREE.Color(r,g,b); // linear light colors, close to the ones the yard was baked with, a touch warmer for the table
scene.add(new THREE.HemisphereLight(col(.50,.50,.47),col(.29,.29,.17),1));
const sun=new THREE.DirectionalLight(col(1.3,1.04,.73),1);sun.position.set(...SUN.map(a=>a*30));sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);
Object.assign(sun.shadow.camera,{left:-13,right:13,top:11,bottom:-11,near:5,far:52});sun.shadow.bias=-.002;sun.shadow.radius=2;scene.add(sun);
const still=o=>{o.matrixAutoUpdate=false;o.updateMatrix();scene.add(o);return o};
// sky: pale gold at the horizon going up to soft blue, with a few thin clouds
const sky=still(new THREE.Mesh(new THREE.SphereGeometry(180,24,16),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,
 vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec3 d;
 float h(vec2 p){p=fract(p*vec2(.1031,.103));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
 float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
 void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 c=mix(vec3(.98,.86,.67),vec3(.93,.875,.765),smoothstep(0.,.13,y));c=mix(c,vec3(.62,.765,.845),smoothstep(.09,.32,y));c=mix(c,vec3(.43,.64,.81),smoothstep(.28,.9,y));
 vec2 q=v.xz/(y+.22)*vec2(1.1,2.6);float k=n(q)*.6+n(q*2.3+7.)*.27+n(q*5.1+3.)*.13;c=mix(c,vec3(1.,.955,.875),smoothstep(.55,.85,k)*.45*smoothstep(.06,.2,y));gl_FragColor=vec4(c,1.);}`})));
sky.renderOrder=5;sky.frustumCulled=false;
// lawn and worn dirt. ground.webp: R how much sun gets through, G how open the spot is to the sky, B dirt
const B=[-17.5,-17.5,35,41],pg=new THREE.PlaneGeometry(B[2],B[3],1,1);pg.rotateX(-Math.PI/2);pg.translate(B[0]+B[2]/2,0,B[1]+B[3]/2);
const T=new THREE.TextureLoader(),load=(u,f)=>new Promise((y,n)=>T.load(u,t=>{f&&f(t);t.anisotropy=Math.min(8,ren.capabilities.getMaxAnisotropy());y(t)},0,n));
const out=still(new THREE.Mesh(new THREE.PlaneGeometry(400,400),new THREE.MeshBasicMaterial({color:col(.36,.36,.14)})));out.rotation.x=-Math.PI/2;out.position.y=-.12;out.updateMatrix();
const lawn=still(new THREE.Mesh(pg,new THREE.MeshLambertMaterial({color:col(.254,.366,.084)})));lawn.receiveShadow=true;
const bulbs=[];for(let i=1;i<20;i+=2){const x=-5+i*.5;bulbs.push(new THREE.Vector3(x,10+.35*(x/5)**2-.3,0))}
{const g=new THREE.SphereGeometry(.125,10,8),m=new THREE.InstancedMesh(g,new THREE.MeshBasicMaterial({color:col(1,.9,.62)}),bulbs.length),M=new THREE.Matrix4();bulbs.forEach((p,i)=>m.setMatrixAt(i,M.makeTranslation(p.x,p.y,p.z)));m.frustumCulled=false;still(m);
 const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),r=x.createRadialGradient(32,32,2,32,32,32);r.addColorStop(0,'rgba(255,214,130,.75)');r.addColorStop(.35,'rgba(255,196,100,.25)');r.addColorStop(1,'rgba(255,190,90,0)');x.fillStyle=r;x.fillRect(0,0,64,64);
 const glow=new THREE.Points(new THREE.BufferGeometry().setFromPoints(bulbs),new THREE.PointsMaterial({map:new THREE.CanvasTexture(c),size:1.3,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));glow.frustumCulled=false;still(glow)}
const srgb=t=>{t.encoding=THREE.sRGBEncoding},wrap=t=>{t.wrapS=t.wrapT=THREE.RepeatWrapping},raw=t=>{t.flipY=false};
return Promise.all([fetch((window.YARD||'')+'yard/yard.bin').then(r=>{if(!r.ok)throw r.status;return r.arrayBuffer()}),load((window.YARD||'')+'yard/things.webp',srgb),load((window.YARD||'')+'yard/ground.webp',raw),load((window.YARD||'')+'yard/tile.webp',wrap),load((window.YARD||'')+'yard/leaf.webp',srgb)]).then(([b,things,ground,tile,leaf])=>{
 const n=new DataView(b).getUint32(0,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),at=o=>4+n+o,BA=THREE.BufferAttribute,lin=x=>x<.04045?x/12.92:Math.pow((x+.055)/1.055,2.4),tab=Uint16Array.from({length:256},(_,i)=>Math.round(lin(i/255)*65535));
 const geo=h=>{const g=new THREE.BufferGeometry(),q=new Int16Array(b,at(h.p),h.n*3),p=new Float32Array(h.n*3);for(let i=0;i<p.length;i++)p[i]=q[i]/256;g.setAttribute('position',new BA(p,3));g.setIndex(new BA(h.w?new Uint32Array(b,at(h.x),h.i):new Uint16Array(b,at(h.x),h.i),1));
  if(h.u!==undefined)g.setAttribute('uv',new BA(new Uint16Array(b,at(h.u),h.n*2),2,true));
  if(h.c!==undefined){const s=new Uint8Array(b,at(h.c),h.n*4),c=new Uint16Array(h.n*3);for(let i=0;i<h.n;i++)for(let k=0;k<3;k++)c[i*3+k]=tab[s[i*4+k]];g.setAttribute('color',new BA(c,3,true))}return g};
 still(new THREE.Mesh(geo(H.hard),new THREE.MeshBasicMaterial({map:things,side:THREE.DoubleSide})));
 still(new THREE.Mesh(geo(H.soft),new THREE.MeshBasicMaterial({vertexColors:true})));
 still(new THREE.Mesh(geo(H.leaf),new THREE.MeshBasicMaterial({map:leaf,vertexColors:true,alphaTest:.5,side:THREE.DoubleSide})));
 const tg=geo(H.tuft),up=new Float32Array(H.tuft.n*3);for(let i=1;i<up.length;i+=3)up[i]=1;tg.setAttribute('normal',new BA(up,3)); // lit like the lawn they grow from
 still(new THREE.Mesh(tg,new THREE.MeshLambertMaterial({vertexColors:true}))).receiveShadow=true;
 const m=new THREE.MeshLambertMaterial();m.onBeforeCompile=s=>{Object.assign(s.uniforms,{gMap:{value:ground},gTile:{value:tile}});
  s.vertexShader='varying vec2 gp;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\ngp=position.xz;');
  s.fragmentShader='varying vec2 gp;uniform sampler2D gMap,gTile;\n'+s.fragmentShader.replace('#include <map_fragment>',`
   vec3 gL=texture2D(gMap,(gp-vec2(${B[0]},${B[1]}))/vec2(${B[2]}.,${B[3]}.)).rgb;vec2 tA=texture2D(gTile,gp/6.).rg,tB=texture2D(gTile,gp.yx/17.+.3).rg;
   float gr=(tA.x-.5)+(tB.x-.5)*.8,di=(tA.y-.5)+(tB.y-.5)*.6,k=smoothstep(.34,.66,gL.b+gr*.55);
   vec3 gc=vec3(.254,.366,.084)*(1.+gr*.95)+vec3(.05,.03,.0)*max(0.,gr);vec3 dc=vec3(.434,.270,.147)*(1.+di*.8);
   diffuseColor.rgb=mix(gc,dc,k)*(1.-.2*smoothstep(.0,.5,k)*(1.-smoothstep(.5,1.,k)));`)
   .replace('#include <aomap_fragment>','reflectedLight.directDiffuse*=gL.r;reflectedLight.indirectDiffuse*=gL.g;')};
 lawn.material=m;
})};
