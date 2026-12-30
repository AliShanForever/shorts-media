import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
export {THREE};
export const W=1080,H=1920,PI=Math.PI;
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{const k=clamp((x-a)/(b-a));return k*k*(3-2*k)};
export const back=k=>{k=clamp(k);return 1+2.4*Math.pow(k-1,3)+1.4*Math.pow(k-1,2)};
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
export const mat=(c,r=.62,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,...o});
export function M(g,m,p,s,r){const o=new THREE.Mesh(g,m);o.castShadow=o.receiveShadow=true;if(p)o.position.set(...p);if(s)o.scale.set(...(Array.isArray(s)?s:[s,s,s]));if(r)o.rotation.set(...r);return o}
const SG=new THREE.SphereGeometry(1,36,24);
export const ball=(m,p,s,r)=>M(SG,m,p,s,r);
export const cap=(m,r,l,p,rot)=>M(new THREE.CapsuleGeometry(r,l,8,20),m,p,null,rot);
export const lathe=(m,pts,s)=>{const c=new THREE.SplineCurve(pts.map(p=>new THREE.Vector2(...p)));return M(new THREE.LatheGeometry(c.getPoints(40).map(v=>new THREE.Vector2(Math.max(0.0001,v.x),v.y)),48),m,null,s)};
export const tube=(m,pts,r,seg=40)=>M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p=>V(...p))),seg,r,10),m);
export const G=(...k)=>{const g=new THREE.Group();k.forEach(x=>g.add(x));return g};
export const at=(o,x,y,z)=>{o.position.set(x,y,z);return o};
export function rrect(w,h,r,d,m){const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);const g=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:d*.4,bevelThickness:d*.4,bevelSegments:4,curveSegments:12});g.translate(0,0,-d/2);return M(g,m)}
// soft tufts laid over an ellipsoid: fur, manes, feathers
export function fur({r,n,len,w,cols,skip,droop=.4,jit=.35,seed=1,part=1}){const R=rng(seed),g=new THREE.SphereGeometry(1,9,8);const P=g.attributes.position;for(let i=0;i<P.count;i++){const v=(P.getY(i)+1)/2,tp=(1-v*v*.75)*(0.65+.35*Math.sin(Math.min(1,v*2)*PI/2));P.setXYZ(i,P.getX(i)*w*1.15*tp,(v-.12)*len,P.getZ(i)*w*.75*tp+v*v*len*.3)}g.computeVertexNormals();
 const A=[];for(let i=0;i<n;i++){const y=1-2*(i+.5)/n,a=i*2.39996,q=Math.sqrt(1-y*y),u=V(Math.cos(a)*q,y,Math.sin(a)*q);if(skip&&skip(u))continue;A.push(u)}
 const m=new THREE.InstancedMesh(g,mat('#fff',.85),A.length),o=new THREE.Object3D(),c=new THREE.Color(),up=V(0,1,0);
 A.forEach((u,i)=>{o.position.set(u.x*r[0],u.y*r[1],u.z*r[2]);const nn=V(u.x/r[0],u.y/r[1],u.z/r[2]).normalize();const d=nn.clone().add(V((R()-.5)*jit,-droop+(R()-.5)*jit,(R()-.5)*jit)).normalize();o.quaternion.setFromUnitVectors(up,d);o.scale.setScalar(.8+R()*.45);o.updateMatrix();m.setMatrixAt(i,o.matrix);c.set(cols[Math.floor(R()*cols.length)]);m.setColorAt(i,c)});m.castShadow=m.receiveShadow=true;return m}
export function eye(r,iris,skin,o={}){const g=new THREE.Group(),b=G(ball(mat('#ffffff',.25),null,r));const look=new THREE.Group();b.add(look);const q=o.big||1;look.add(ball(mat(iris,.2),[0,0,r*(.5-.1*(q-1))],[r*.62*q,r*.62*q,r*.57]),ball(mat('#160f14',.12),[0,0,r*.68],[r*.4*q,r*.4*q,r*.385]),ball(new THREE.MeshBasicMaterial({color:'#fff'}),[r*.2,r*.24,r*.97],r*.13));
 const lid=M(new THREE.SphereGeometry(r*1.115,32,16,0,PI*2,0,PI/2),mat(skin,.6,{side:THREE.DoubleSide}));const low=lid.clone();low.rotation.x=PI*.98;g.add(b,lid,low);if(o.lash){const L=tube(mat('#1b1220',.6),[[-r*1.0,0,r*.45],[-r*.6,0,r*.95],[0,0,r*1.13],[r*.6,0,r*.95],[r*1.0,0,r*.45]],r*.07,20);lid.add(L)}
 g.set=(open,lx=0,ly=0)=>{lid.rotation.x=lerp(1.45,-.95,open);low.rotation.x=lerp(PI+.1,PI+1.05,open);look.rotation.set(-ly,lx,0);look.visible=open>.22;arc.visible=open<.14};const u=o.happy?1:-1,arc=tube(mat('#2a1620',.6),[[-r*.78,-u*r*.16,r*.83],[-r*.42,u*r*.08,r*1.07],[0,u*r*.18,r*1.13],[r*.42,u*r*.08,r*1.07],[r*.78,-u*r*.16,r*.83]],r*.075,24);g.add(arc);g.set(1);return g}
export function hand(m,r,s,f=3){const g=G(ball(m,[0,-r*.7,0],[r*.85,r,r*.55]));for(let i=0;i<f;i++){const x=(i-(f-1)/2)*r*.55;g.add(cap(m,r*.27,r*.5,[x*1.1,-r*1.75,0],[0,0,(i-(f-1)/2)*.16]))}g.add(cap(m,r*.27,r*.4,[-s*r*.95,-r*.85,r*.15],[0,0,-s*.75]));return g}
export function arm(s,{mu,mf,mh,r,l1,l2,hr,cuff,f}){const sh=new THREE.Group();sh.rotation.order='ZXY';const el=at(new THREE.Group(),0,-l1,0),ha=at(hand(mh,hr,s,f),0,-l2,0);sh.add(cap(mu,r,l1,[0,-l1/2,0]),el);el.add(cap(mf,r*.92,l2*.8,[0,-l2*.45,0]),ha);if(cuff)el.add(M(new THREE.CylinderGeometry(r*1.02,r*1.06,r*.5,24),cuff,[0,-l2*.93,0]));
 sh.pose=(o,f,b,t=0,hz=0,hx=0)=>{sh.rotation.set(-f,s*t,s*o);el.rotation.x=-b;ha.rotation.set(hx,0,s*hz)};sh.el=el;sh.ha=ha;sh.pose(.12,0,.2);return sh}
export function leg(s,{m,shoe,r,l1,l2,fs=1}){const h=new THREE.Group(),k=at(new THREE.Group(),0,-l1,0),a=at(new THREE.Group(),0,-l2,0);h.add(cap(m,r,l1,[0,-l1/2,0]),k);k.add(cap(m,r*.92,l2*.9,[0,-l2*.5,0]),a);a.add(shoe);h.k=k;h.a=a;h.pose=(sw,b,an=null)=>{h.rotation.x=-sw;k.rotation.x=b;a.rotation.x=an===null?sw-b:an};return h}
// walk: p is phase in steps
export function walk(A,p,amp=.5,arms=true){const s=Math.sin(p*PI);A.L.forEach((l,i)=>{const q=(i?1:-1)*s,c=(i?1:-1)*Math.cos(p*PI);l.pose(q*amp,Math.max(0,c)*amp*1.35+.08)});A.hips.position.y=A.hipY-Math.abs(s)*amp*.13*A.hipY;if(arms)A.A.forEach((a,i)=>a.pose(.28,-(i?1:-1)*s*amp*.8,.45))}
export function stage(opt={}){const rend=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rend.setSize(W,H);rend.shadowMap.enabled=true;rend.shadowMap.type=THREE.PCFSoftShadowMap;rend.toneMapping=THREE.NeutralToneMapping;rend.toneMappingExposure=opt.exp||1;
 const sc=new THREE.Scene(),pm=new THREE.PMREMGenerator(rend);sc.environment=pm.fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=opt.env??.5;const cam=new THREE.PerspectiveCamera(30,W/H,.1,200);
 const key=new THREE.DirectionalLight(opt.key||'#fff0d8',opt.ki??2.6);key.position.set(...(opt.kp||[-5,9,7]));key.castShadow=true;key.shadow.mapSize.set(2048,2048);const q=opt.sh||6;Object.assign(key.shadow.camera,{left:-q,right:q,top:q,bottom:-q,near:.5,far:40});key.shadow.normalBias=.02;key.shadow.radius=5;sc.add(key,key.target);
 const rim=new THREE.DirectionalLight(opt.rim||'#cfe8ff',opt.ri??1.6);rim.position.set(...(opt.rp||[5,5,-6]));sc.add(rim);
 const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
 return{rend,sc,cam,key,rim,cv,x,shot(p,l,f=30){cam.position.set(...p);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(...l)},out(cb){rend.render(sc,cam);x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.drawImage(rend.domElement,0,0);if(cb)cb(x);return cv.toDataURL('image/jpeg',.93)}}}
export const env=(D,t,who)=>{if(who&&!D.sents.some(s=>s[0]==who&&t>=s[1]-.03&&t<=s[2]+.05))return 0;const i=t*30,a=Math.floor(i);return lerp(D.env[a]||0,D.env[a+1]||0,i-a)};
export const blink=(t,L)=>{let b=1;for(const k of L){const d=Math.abs(t-k);if(d<.09)b=Math.min(b,d/.09)}return b};
// captions: up to three words, timed to speech
export function capsFrom(D,max=3){const o=[];let c=null;for(const w of D.words){const end=/[.,!?]$/.test(w[0]);if(!c||c.who!=w[3]||c.w.length>=max||c.done||c.w.map(a=>a[0]).join(' ').length+w[0].length>17){c={who:w[3],t0:w[1],w:[]};o.push(c)}c.w.push(w);c.t1=w[2];c.done=end}o.forEach((k,i)=>{k.t1=Math.min(k.t1+.35,o[i+1]?o[i+1].t0:1e9)});return o}
export function drawCap(x,C,t,{y=1440,size=104,hot=/^$/,ink='#2a1530',base='#fffaf0',gold='#ffc531'}={}){if(window.NOCAP)return;const c=C.find(k=>t>=k.t0&&t<k.t1);if(!c)return;const pop=.82+.18*back((t-c.t0)/.16);x.save();x.translate(W/2,y);x.scale(pop,pop);x.font=`${size}px Lilita`;x.textBaseline='middle';x.lineJoin='round';const sp=x.measureText(' ').width,ws=c.w.map(w=>x.measureText(w[0]).width),tot=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1);const k=Math.min(1,960/tot);x.scale(k,k);let X=-tot/2;x.textAlign='left';c.w.forEach((w,i)=>{x.lineWidth=26;x.strokeStyle=ink;x.strokeText(w[0],X,6);X+=ws[i]+sp});X=-tot/2;c.w.forEach((w,i)=>{x.fillStyle=hot.test(w[0].toLowerCase().replace(/[.,!?]/g,''))?gold:base;x.fillText(w[0],X,0);X+=ws[i]+sp});x.restore()}
export function tree(m1,m2,R,s=1){const g=G(M(new THREE.CylinderGeometry(.16,.26,2,12),m1,[0,1,0]));for(let i=0;i<5;i++){const a=i*1.3;g.add(ball(m2,[Math.cos(a)*.65*(i>0),2.4+(i%3)*.45,Math.sin(a)*.6*(i>0)],.85+R()*.35))}g.scale.setScalar(s);return g}

export function shell(m,r,fn,seg=120){const g=new THREE.SphereGeometry(1,seg,Math.round(seg*.7)),P=g.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),k=fn(x,y,z);P.setXYZ(i,x*r[0]*k,y*r[1]*k,z*r[2]*k)}g.computeVertexNormals();return M(g,m)}
