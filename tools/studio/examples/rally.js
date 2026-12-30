import * as K from './studio.js';
const {THREE,PI,clamp,lerp,ss,box,ball,mesh,phys}=K;let S,T,M,pN,pF,bl,tr=[],H=[],H2=[],hitM;
const paddle=(face)=>{const g=new THREE.Group(),d=(m,z)=>{const c=mesh(new THREE.CylinderGeometry(.2,.2,.014,64),m);c.rotation.x=PI/2;c.position.z=z;return c};g.add(d(face,.014),d(M.wood,0),d(M.noir,-.014));const h=box(M.wood,.055,.24,.045,.015);h.position.y=-.4;g.add(h);return g};
window.load=async()=>{S=await K.init('rally');T=S.T;M=K.MATS();const top=phys('#0f4a5c',.62),wh=phys('#f4efe4',.6);
 const t=box(top,1.7,.07,4.5,.012);t.position.y=.93;S.root.add(t);const ln=(w,d,x,z)=>{const l=mesh(new THREE.BoxGeometry(w,.003,d),wh);l.position.set(x,1.0015,z);l.castShadow=false;S.root.add(l)};ln(.03,4.46,-.82,0);ln(.03,4.46,.82,0);ln(1.67,.03,0,2.22);ln(1.67,.03,0,-2.22);ln(.012,4.4,0,0);
 for(const x of[-.7,.7])for(const z of[-1.8,1.8]){const l=box(M.noir,.07,.93,.07,.01);l.position.set(x,0,z);S.root.add(l)}
 const nt=mesh(new THREE.PlaneGeometry(1.86,.22,60,8),new THREE.MeshStandardMaterial({color:'#dfe6e6',wireframe:true,transparent:true,opacity:.5}));nt.position.set(0,1.12,0);nt.castShadow=false;const tp=mesh(new THREE.BoxGeometry(1.88,.022,.014),wh);tp.position.set(0,1.24,0);S.root.add(nt,tp);for(const x of[-.94,.94]){const p=box(M.noir,.03,.25,.03,.005);p.position.set(x,1,0);S.root.add(p)}
 pN=paddle(phys('#b3202c',.55));pF=paddle(phys('#b3202c',.55));S.root.add(pN,pF);bl=ball(phys('#fff6e6',.35,{emissive:'#7a5a30',emissiveIntensity:.35}),.05);S.root.add(bl);
 for(let i=0;i<9;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.045,20,16),new THREE.MeshBasicMaterial({color:'#ffcf7a',transparent:true,opacity:.26*(1-i/9)}));S.root.add(b);tr.push(b)}
 // hits: index even = near paddle. "again" lands on hits
 const a=[T[2]+.1,T[3]+.25,T[4]+.25];H=[...a];while(H[0]>-1.2)H.unshift(H[0]-.82);H.push(a[2]+.72);hitM=T[5]+1.05;H.push(hitM-.7,hitM);if(H.length%2==0)H.unshift(H[0]-.82);
 let q=T[6]-.05,st=.84;while(q<S.D.total+2){H2.push(q);q+=st;st=Math.max(.5,st*.965)}};
const xh=i=>.42*Math.sin(i*2.1+.6);
function pos(t){const m=t<T[6]-.05;const A=m?H:H2;if(m&&t>=hitM){const u=t-hitM;return [xh(H.length-1)+.95*u,1.25+3.4*u-2.2*u*u,2.3-8.5*u]}
 let i=0;while(i<A.length-2&&t>=A[i+1])i++;const p=clamp((t-A[i])/(A[i+1]-A[i])),s=i%2?-1:1,q=p<.6?p/.6:(p-.6)/.4;return [lerp(xh(i),xh(i+1),p),p<.6?lerp(1.25,1.05,q)+1.45*q*(1-q):lerp(1.05,1.25,q)+.45*q*(1-q),p<.6?lerp(2.3,-1.15,q)*s:lerp(-1.15,-2.3,q)*s]}
function pad(o,t,par){const m=t<T[6]-.05,A=m?H:H2;let j=par;while(j+2<A.length&&t>(A[j]+A[j+2])/2)j+=2;const k=j>=2?ss(A[j-2]+.1,A[j]-.12,t):1,s=par?-1:1,d=t-A[j],sw=Math.exp(-Math.pow(d/.09,2));o.position.set(j>=2?lerp(xh(j-2),xh(j),k):xh(j),1.25+.02*Math.sin(t*3),s*(2.42-.22*sw));o.rotation.set(s*(-.12-.35*sw),par?PI:0,.25*Math.sin(j*2.1+.6))}
window.frame=t=>{const on=i=>t>=T[i]-.12,seg=(a,b)=>clamp((t-a)/(b-a));pad(pN,t,0);pad(pF,t,1);bl.position.set(...pos(t));tr.forEach((b,i)=>b.position.set(...pos(Math.max(0,t-.016*(i+1)))));
 if(on(5)&&!on(6)){const w=ss(hitM-.35,hitM-.1,t)*(1-ss(hitM-.05,hitM+.08,t)),f=ss(hitM-.05,hitM+.12,t);pN.position.z+=.55*w-.35*f*(1-ss(hitM+.3,hitM+.7,t));pN.rotation.x=.7*w-1.0*f;const dn=ss(hitM+.75,hitM+1.35,t);pN.position.y=lerp(pN.position.y,1.035,dn);pN.position.z=lerp(pN.position.z,1.75,dn);pN.position.x=lerp(pN.position.x,.1,dn);pN.rotation.x=lerp(pN.rotation.x,-PI/2,dn);pN.rotation.z=lerp(pN.rotation.z,.6,dn)}
 S.key.target.position.set(0,1,0);S.key.angle=.8;S.key.intensity=215;K.steamAt(t);let lab=[];
 if(!on(1)){const q=seg(0,T[1]);K.shot([1.0-.35*q,2.05,5.7-.4*q],[0,1.0,0],30)}
 else if(!on(2)){const q=seg(T[1],T[2]);K.shot([-2.6+.5*q,2.25,8.2-.5*q],[0,.72,0],30)}
 else if(!on(3))K.shot([1.5,1.9,5.6-.2*seg(T[2],T[3])],[.12,1.05,.9],30)
 else if(!on(4))K.shot([-1.5,1.95,-5.7+.2*seg(T[3],T[4])],[-.05,1.05,-.9],30)
 else if(!on(5))K.shot([.02,7.6-.3*seg(T[4],T[5]),1.3],[0,1,.32],32)
 else if(!on(6)){const q=ss(hitM+.3,hitM+1.3,t);K.shot([lerp(.75,.9,q),lerp(1.95,2.2,q),lerp(6.6,5.0,q)],[.05,lerp(1.15,.85,q),lerp(0,1.4,q)],30)}
 else if(!on(7)){const q=seg(T[6],T[7]);K.shot([2.3-.6*q,2.4,8.6],[0,.75,0],30)}
 else if(!on(8)){const q=seg(T[7],T[8]);K.shot([.02,8.3-.5*q,2.6],[0,1,.45],30);let n=0;while(H2[n+1]<t)n++;const n0=H2.findIndex(h=>h>T[7]-.3);const d=[1,7,30,90,180,365][Math.min(5,Math.max(0,n-n0))];lab=[[[0,1.02,-1.25],'DAY '+Math.min(365,d),1,'#ffe2a0',78]]}
 else if(!on(9)){const q=seg(T[8],T[9]);K.shot([1.15-.3*q,2.0,5.5],[.05,1.0,.4],30)}
 else{const q=ss(T[9],S.D.total,t);K.shot([lerp(-.7,-2.2,q),lerp(1.7,2.6,q),lerp(5.4,9.4,q)],[0,lerp(1.05,.62,q),0],30)}
 return K.render(t,{warm:.8,hot:/^(hardest|back|again|big|miss|win|keep|returning|same|every|day|perfect|one|more|return)$/,labels:lab})};
