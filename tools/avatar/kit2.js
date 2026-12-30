// kit2: shorthand for choreography. key frames, actors, camera, set pieces, labels. Used with lib.js / avatars.js / cast.js
import * as Q from './lib.js';
const {THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,V}=Q;
export {Q,THREE};
export const key=(k,t)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){const a=k[i-1],b=k[i],u=ss(a[0],b[0],t);return Array.isArray(a[1])?a[1].map((v,j)=>lerp(v,b[1][j],u)):lerp(a[1],b[1],u)}return k.at(-1)[1]};
export const stp=(k,t)=>{let v=k[0][1];for(const e of k)if(t>=e[0])v=e[1];return v};
const IDLE=[.15,.1,.35,0];
const pre=(k,d)=>k?[[k[0][0]-.3,d],...k]:null;
// actor: A={pos:[[t,x,z]],y,ry,sc,mood:[[t,'sad']],a0,a1:[[t,[out,fwd,bend,twist]]],h:[[t,rx,ry,rz]],lean,look:[[t,lx,ly]],brow,blink,pace,sit}
export function actor(c,D,who,A={}){const cast=!!c.ex,bl=A.blink||[1.3,3.4,5.6,7.9,10.2,12.8,15.1,17.7,20.3,22.6,24.5];let lm=null;const a0=pre(A.a0,IDLE),a1=pre(A.a1,IDLE);
 return t=>{const v=who?env(D,t,who):0,P=A.pos?key(A.pos,t):[0,0];
  c.g.position.set(P[0],A.y?key(A.y,t):0,P[1]);c.g.rotation.y=A.ry?key(A.ry,t):0;if(A.sc)c.g.scale.setScalar(key(A.sc,t));
  let sp=0;if(A.pos){const a=key(A.pos,t-.06),b=key(A.pos,t+.06);sp=Math.hypot(b[0]-a[0],b[1]-a[1])/.12}
  const mv=clamp(sp*.4,0,.6),ph=t*2.1*(A.pace||1);
  if(sp>.2&&!(A.y&&key(A.y,t)>.05))Q.walk(c,ph,mv,false);else{c.L.forEach(l=>l.pose(A.legs?key(A.legs,t):0,.02));c.hips.position.y=c.hipY+Math.sin(t*2+(A.ph||0))*.006}
  [a0,a1].forEach((k,i)=>{const sw=[.28,-(i?1:-1)*Math.sin(ph*PI)*mv*.8,.45,0],a=k?key(k,t):IDLE,w=sp>.2&&!k?1:0;const r=w?sw:a;c.A[i].pose(r[0],r[1],r[2],r[3])});
  const H=A.h?key(A.h,t):[0,0,0],tk=v>.05?1:0;c.head.rotation.set(H[0]+Math.sin(t*5.3)*.035*v,H[1]+Math.sin(t*1.9)*.05*tk,H[2]);c.chest.rotation.x=(A.lean?key(A.lean,t):0)+Math.sin(t*1.7)*.008;if(A.tilt)c.chest.rotation.z=key(A.tilt,t);
  const L=A.look?key(A.look,t):[0,0],o=blink(t,bl);
  if(cast){const m=A.mood?stp(A.mood,t):'happy';if(m!==lm){c.ex(m);lm=m}c.face(o,L[0],L[1],clamp(v*1.1));c.sway&&c.sway(t)}
  else{c.talk&&c.talk(clamp(v*1.15));c.E&&c.E.forEach(e=>e.set(o,L[0],L[1]+.15));if(c.tail)c.tail.rotation.y=Math.sin(t*2.3)*.35;if(A.brow&&c.br)c.br.forEach(b=>b.position.y=.3+key(A.brow,t))}
  return v}}
export const hand=(c,i,o=[0,-.16,0])=>{c.g.updateMatrixWorld(true);return c.A[i].ha.localToWorld(V(...o))};
// camera: shots=[[tEnd,posA,lookA,posB?,lookB?,fov?],...]; returns index
export function cam(S,sh,t,shake=0){let t0=0,i=0;for(;i<sh.length-1&&t>=sh[i][0];i++)t0=sh[i][0];const s=sh[i],k=ss(t0,s[0],t),pb=s[3]||s[1],lb=s[4]||s[2];const p=s[1].map((v,j)=>lerp(v,pb[j],k)),l=s[2].map((v,j)=>lerp(v,lb[j],k));if(shake){p[0]+=Math.sin(t*61)*shake;p[1]+=Math.cos(t*53)*shake}S.shot(p,l,s[5]||30);return i}
// set pieces
export const box=(sc,c,s,p,r,ro)=>{const m=M(new THREE.BoxGeometry(...s),mat(c,ro??.85),p,null,r);sc.add(m);return m};
export const cyl=(sc,c,rt,rb,h,p,r,ro)=>{const m=M(new THREE.CylinderGeometry(rt,rb,h,28),mat(c,ro??.8),p,null,r);sc.add(m);return m};
export const sph=(sc,c,r,p,s,ro)=>{const m=ball(mat(c,ro??.8),p,s||r);if(s)m.scale.set(...s);sc.add(m);return m};
export const plane=(sc,c,w,d,y=0,p=[0,0])=>{const m=M(new THREE.PlaneGeometry(w,d),mat(c,1),[p[0],y,p[1]],null,[-PI/2,0,0]);m.receiveShadow=true;sc.add(m);return m};
export function sky(sc,top,bot,fog){const c=document.createElement('canvas');c.width=4;c.height=256;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,top);g.addColorStop(1,bot);x.fillStyle=g;x.fillRect(0,0,4,256);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;sc.background=t;if(fog)sc.fog=new THREE.Fog(fog[0],fog[1],fog[2])}
let GT;export function glowTex(){if(GT)return GT;const g=document.createElement('canvas');g.width=g.height=128;const q=g.getContext('2d'),r=q.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.2,'rgba(255,255,255,.6)');r.addColorStop(.5,'rgba(255,255,255,.15)');r.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=r;q.fillRect(0,0,128,128);return GT=new THREE.CanvasTexture(g)}
export const glow=(sc,col,s,p,o=1)=>{const m=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex(),color:col,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true,opacity:o,fog:false}));m.scale.setScalar(s);m.position.set(...p);sc.add(m);return m};
export function stars(sc,n,seed=3){const R=rng(seed),p=[];for(let i=0;i<n;i++)p.push((R()-.5)*60,3+R()*22,-24-R()*6);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));const o=new THREE.Points(g,new THREE.PointsMaterial({color:'#fff8e0',size:.16,fog:false,transparent:true}));sc.add(o);return o}
export function tree(sc,x,z,s=1,R=rng(5),cols=['#5c9440','#79ad46','#4b8343'],trunk='#8a5a34'){const t=Q.tree(mat(trunk,.9),mat(cols[Math.floor(R()*cols.length)],.85),R,s);at(t,x,0,z);sc.add(t);return t}
export function bush(sc,x,z,s=1,cols=['#5c9440','#79ad46','#4b8343'],R=rng(2)){const g=G();for(let k=0;k<4;k++)g.add(ball(mat(cols[(k+Math.floor(R()*3))%cols.length],.85),[(k-1.5)*.32,.3+(k%2)*.18,R()*.2],.42));g.scale.setScalar(s);at(g,x,0,z);sc.add(g);return g}
export function flowers(sc,n,x0,x1,z0,z1,cols=['#ff7aa8','#ffd23f','#fff','#b98cff'],R=rng(9)){for(let i=0;i<n;i++){const X=lerp(x0,x1,R()),Z=lerp(z0,z1,R()),h=.2+R()*.2,f=G(cap(mat('#3d7355'),.012,h,[0,h/2,0]));const m=mat(cols[i%cols.length],.7);for(let k=0;k<5;k++){const a=k*PI*.4;f.add(ball(m,[Math.cos(a)*.05,h+.02,Math.sin(a)*.05],[.045,.02,.045]))}f.add(ball(mat('#ffc531'),[0,h+.035,0],.025));at(f,X,0,Z);sc.add(f)}}
export function hill(sc,c,x,z,sx,sy,sz){const m=ball(mat(c,1),[x,0,z],[sx,sy,sz]);m.castShadow=false;sc.add(m);return m}
export function rain(sc,n=260,col='#cfe6ff',seed=4){const R=rng(seed),g=new THREE.CylinderGeometry(.012,.012,.7,4),im=new THREE.InstancedMesh(g,new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.55,fog:false}),n),b=[];for(let i=0;i<n;i++)b.push([(R()-.5)*14,R()*10,(R()-.5)*12-1,.7+R()*.5]);const o=new THREE.Object3D();sc.add(im);return t=>{b.forEach((q,i)=>{o.position.set(q[0]-t*1.2%1*0,(q[1]-t*9*q[3])%10+ (q[1]-t*9*q[3]<0?10:0),q[2]);o.position.y=(((q[1]-t*9*q[3])%10)+10)%10;o.rotation.z=.12;o.updateMatrix();im.setMatrixAt(i,o.matrix)});im.instanceMatrix.needsUpdate=true}}
export function bunting(sc,y,z,w=8,cols=['#e8453c','#ffc531','#2fa7a5','#f7f2e8']){const p=[];for(let i=0;i<=16;i++){const u=i/16;p.push([(u-.5)*w,y-Math.sin(u*PI)*.6,z])}sc.add(Q.tube(mat('#7a4a2a'),p,.015,40));p.forEach((q,i)=>{if(i&&i<16)sc.add(M(new THREE.ConeGeometry(.17,.36,3),mat(cols[i%cols.length],.8),[q[0],q[1]-.18,q[2]],[1,1,.1],[PI,0,0]))})}
// 2D labels on the canvas: pill(x,'text',X,Y,{a,bg,fg,size})
export function pill(x,txt,X,Y,o={}){const{a=1,bg='#2a1530',fg='#ffc531',size=54}=o;if(a<=0)return;x.save();x.globalAlpha=a;x.font=`${size}px Lilita`;x.textAlign='center';x.textBaseline='middle';const w=x.measureText(txt).width+size,h=size*1.55;x.fillStyle=bg;x.beginPath();x.roundRect(X-w/2,Y-h/2,w,h,h/2);x.fill();x.fillStyle=fg;x.fillText(txt,X,Y+3);x.restore()}
export const proj=(S,o,dy=0)=>{const p=o.getWorldPosition(V(0,dy,0)).project(S.cam);return[(p.x+1)*540,(1-p.y)*960]};
export const pop=(t,t0,d=.35)=>back((t-t0)/d)*clamp((t-t0)*30);
