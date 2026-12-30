import * as K from './kit2.js';import * as Q from './lib.js';import * as A from './avatars.js';import {make} from './cast100.js';
export {K,Q,A,make};export const {key,stp,cam,box,cyl,sph,plane,sky,glow,stars,tree,bush,flowers,hill,rain,bunting,pill,pop,hand}=K;
export const {THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,V}=Q;
export const hgt=c=>{c.g.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(c.g);return b.max.y-b.min.y};
export const J=f=>fetch(f).then(r=>r.json());
export const sn=D=>({a:i=>D.sents[i][1],b:i=>D.sents[i][2]});
export const IDLE=[.15,.1,.35,0];
// hold a pose between times: [[t0,pose],[t1,pose]] helper
export const hold=(t0,t1,p,rest=IDLE,e=.25)=>[[t0,p],[t1,p],[t1+e,rest]];
export function lamp(sc,x,y,z,col='#ffd98a',s=3,li=2.2){const g=G(cap(mat('#3a3a44',.5),.05,y-.3,[0,(y-.3)/2,0]),ball(new THREE.MeshBasicMaterial({color:col}),[0,y,0],.2));at(g,x,0,z);sc.add(g);glow(sc,col,s,[x,y,z],.9);const p=new THREE.PointLight(col,li,9,1.6);p.position.set(x,y,z+.3);sc.add(p);return p}
export const SC=.76;export const actor=(c,D,w,A={})=>{if(A.pos)A.pos=A.pos.map(k=>[k[0],[k[1],k[2]]]);if(A.h)A.h=A.h.map(k=>[k[0],k.slice(1)]);if(A.look)A.look=A.look.map(k=>[k[0],k.slice(1)]);if(!A.sc)A.sc=[[0,SC]];return K.actor(c,D,w,A)};
export function studio(sc,wall,floor,rug,acc){const{box,cyl,plane}=K;box(sc,wall,[40,22,.3],[0,8,-5]);box(sc,wall,[.3,22,30],[-14,8,5]);box(sc,wall,[.3,22,30],[14,8,5]);plane(sc,floor,60,40,0,[0,0]);cyl(sc,rug,3.6,3.6,.06,[0,.03,.8]);cyl(sc,acc,2.9,2.9,.07,[0,.04,.8]);cyl(sc,rug,2.2,2.2,.08,[0,.05,.8]);
 const win=G(Q.rrect(2.4,3.0,.6,.12,mat('#fff6e6',.6)),at(Q.rrect(2.05,2.65,.5,.12,new THREE.MeshBasicMaterial({color:'#9bdcf2'})),0,0,.07));at(win,-5.2,4.6,-4.8);sc.add(win);
 box(sc,'#a9744a',[3.2,.18,.8],[5.4,3.2,-4.5]);box(sc,'#a9744a',[3.2,.18,.8],[5.4,4.6,-4.5]);for(let i=0;i<6;i++){box(sc,['#e8493e','#ffc531','#2fa7a5','#7d6bd0'][i%4],[.28,.9,.5],[4.4+i*.35,3.7,-4.5]);box(sc,['#ff8fa8','#6fcf97','#ffc531'][i%3],[.28,.7,.5],[4.5+i*.4,5.05,-4.5])}
 cyl(sc,'#c06a3a',.3,.22,.5,[-9,.25,-3.6]);for(let i=0;i<5;i++)sc.add(ball(mat('#4f9a52'),[-9+Math.sin(i*1.3)*.4,.9+i*.12,-3.6+Math.cos(i*1.3)*.3],.34));}
export const lab=(x,txt,X,Y,a,o={})=>pill(x,txt,X,Y,{a:Math.min(1,a),...o});
export const sit=(c,h=.55,sw=1.45,kn=.25)=>{c.L.forEach(l=>l.pose(sw,kn));c.hips.position.y=h};
export function dkCap(x,t,D,o={}){const{band='10,12,44',gold='#ffe9b0',title=null,tr='',fade=true,y1=1470,y2=1610}=o;const W=Q.W;
 const bg=x.createLinearGradient(0,1250,0,1920);bg.addColorStop(0,`rgba(${band},0)`);bg.addColorStop(.35,`rgba(${band},.5)`);bg.addColorStop(1,`rgba(${band},.62)`);x.fillStyle=bg;x.fillRect(0,1250,1080,670);
 x.lineJoin='round';x.strokeStyle='rgba(16,14,48,.8)';x.lineWidth=12;x.textAlign='center';x.textBaseline='middle';
 const s=D.sents.find(s=>t>=s[1]-.2&&t<s[2]+.55);if(s){const a=ss(s[1]-.2,s[1]+.25,t)*(1-ss(s[2]+.2,s[2]+.55,t));x.globalAlpha=a;x.shadowColor='rgba(8,10,40,.9)';x.shadowBlur=26;x.fillStyle=gold;x.font='76px Nas';x.direction='rtl';x.strokeText(s[4],W/2,y1);x.fillText(s[4],W/2,y1);x.direction='ltr';x.fillStyle='#ffffff';x.font='56px Lilita';x.strokeText(s[3],W/2,y2);x.fillText(s[3],W/2,y2);x.shadowBlur=0}
 if(title&&t<2.7){const a=ss(.35,.9,t)*(1-ss(2.2,2.7,t));x.globalAlpha=a;x.shadowColor='rgba(8,10,40,.9)';x.shadowBlur=30;x.fillStyle=gold;x.font='140px Nas';x.fillText(title,W/2,1440);x.fillStyle='#fff';x.font='58px Lilita';x.fillText(tr,W/2,1650);x.shadowBlur=0}
 if(fade){const f=1-ss(0,.5,t)+ss(D.total-.7,D.total-.05,t);if(f>0){x.globalAlpha=clamp(f);x.fillStyle='#0b1033';x.fillRect(0,0,W,Q.H)}}x.globalAlpha=1}
