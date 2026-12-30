import * as K from './studio.js';
const {THREE,PI,clamp,lerp,ss,out,candle}=K;let S,T,M,h0,cs=[],pt,pt2,gl=[],L=[];
const P=[[.72,-.15,.82],[-.78,-.55,1.15],[1.35,-1.05,1.3],[-1.45,-1.35,.95],[.12,-1.3,1.5],[.75,-2.0,1.75],[-.7,-2.1,1.85],[1.75,-2.4,1.6],[-1.9,-2.7,1.55],[0,-3.0,2.1]];
window.load=async()=>{S=await K.init('candle');T=S.T;M=K.MATS();const g=document.createElement('canvas');g.width=g.height=128;const q=g.getContext('2d'),r=q.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,196,110,.8)');r.addColorStop(.25,'rgba(255,150,50,.3)');r.addColorStop(1,'rgba(255,140,40,0)');q.fillStyle=r;q.fillRect(0,0,128,128);const tx=new THREE.CanvasTexture(g);
 const mk=h=>{const c=candle(M.ivory,h);const s=new THREE.Sprite(new THREE.SpriteMaterial({map:tx,transparent:true,depthWrite:false,toneMapped:false,blending:THREE.AdditiveBlending}));c.add(s);c.glow=s;c.h=h;c.flame.castShadow=false;const i=new THREE.Mesh(new THREE.SphereGeometry(.034,20,20),new THREE.MeshBasicMaterial({color:'#fff6cf',toneMapped:false}));i.scale.set(1,1.15,1);i.position.set(0,-.022,.035);c.flame.add(i);S.root.add(c);return c};
 h0=mk(1);cs=P.map(p=>{const c=mk(p[2]);c.position.set(p[0],0,p[1]);return c});pt=new THREE.PointLight('#ffb35c',5,9,1.8);pt2=new THREE.PointLight('#ffb35c',0,14,1.6);S.sc.add(pt,pt2);
 const a=T[2]+1.75;L=[a,T[4]+.05,T[7]+.05,T[7]+.3,T[8]+.05,T[8]+.3,T[9]+.05,T[9]+.3,T[11]-.1,T[11]+.2]};
const lit=(c,k,t,p)=>{const f=k*(1+.05*Math.sin(t*11+p*5)+.04*Math.sin(t*17.3+p));c.flame.visible=c.glow.visible=k>.01;c.flame.scale.set(k*(1+.04*Math.sin(t*13+p)),2.1*Math.max(.01,f),k);c.flame.position.x=.006*Math.sin(t*6+p);c.glow.position.set(0,c.h+.22,0);c.glow.scale.setScalar(1.25*Math.max(.01,f))};
window.frame=t=>{const on=i=>t>=T[i]-.12,seg=(a,b)=>clamp((t-a)/(b-a));let n=0;cs.forEach((c,i)=>{const d=t-L[i],k=d<0?0:ss(0,.35,d)*(1+.35*Math.exp(-6*d)*Math.sin(d*18));lit(c,Math.max(0,k),t,i+1);n+=clamp(d/.5)});lit(h0,1,t,0);
 // the first candle leans over to light the others, then stands back up
 let bx=-.3,by=0,bz=.45,an=0;const touch=(i,at,s)=>{const k=ss(at-1.05,at-.1,t)*(1-ss(at+.35,at+1.15,t));if(k<=0)return;const A=.95*k*s,tx=P[i][0]-.05*s,ty=P[i][2]+.17,tz=P[i][1];const bX=tx-Math.sin(.95*s)*1.18,bY=ty-Math.cos(.95)*1.18;bx=lerp(bx,bX,k);by=lerp(0,Math.max(0,bY),k)+.18*Math.sin(k*PI);bz=lerp(bz,tz,k);an=A};touch(0,L[0],1);touch(1,L[1],-1);
 h0.position.set(bx,by,bz);h0.rotation.z=-an;h0.flame.rotation.z=an;
 const e=n/10;pt.position.set(bx+Math.sin(an)*1.2,by+Math.cos(an)*1.25+.1,bz+.35);pt.intensity=2.3+.2*Math.sin(t*12);pt2.position.set(0,2.6,-.6);pt2.intensity=9*e;S.key.intensity=lerp(3,62,e);S.rim.intensity=lerp(.05,.8,e);S.sc.environmentIntensity=lerp(.05,.42,e);S.key.angle=.8;S.key.target.position.set(0,.6,-.6);K.steamAt(t);
 if(!on(1)){const q=ss(0,T[1],t);K.shot([.25-.35*q,1.45,3.4+.9*q],[-.3,1.02-.1*q,.45])}
 else if(!on(2)){const q=ss(T[1]-.1,T[2],t);K.shot([lerp(-.1,.2,q),lerp(1.6,1.9,q),lerp(8,11,q)],[0,.55,0])}
 else if(!on(4)){const q=ss(T[2],L[0],t);K.shot([lerp(.9,.3,q),lerp(1.55,1.5,q),lerp(6.6,5.4,q)],[.2,.78,.1])}
 else if(!on(5)){const q=seg(T[4],T[5]);K.shot([-.6+.3*q,1.8,7.2],[-.15,.72,-.1])}
 else if(!on(6)){const q=seg(T[5],T[6]);K.shot([-.75+.35*q,1.4,4.3-.5*q],[-.3,.95,.45])}
 else if(!on(7)){const q=seg(T[6],T[7]);K.shot([1.4-.5*q,1.9,8.6],[0,.7,-.4])}
 else if(!on(8)){const q=seg(T[7],T[8]);K.shot([2.2-.2*q,1.9,5.4],[.6,1.0,-1.1])}
 else if(!on(9)){const q=seg(T[8],T[9]);K.shot([-.9+.2*q,2.2,5.4],[.35,1.2,-1.6])}
 else if(!on(10)){const q=seg(T[9],T[10]);K.shot([-1.9+.3*q,2.1,6.4],[-.3,1.15,-1.8])}
 else if(!on(11)){const q=seg(T[10],T[11]);K.shot([-.5+.25*q,1.5,4.9],[-.25,.95,.3])}
 else{const q=ss(T[11]-.1,S.D.total,t);K.shot([.9-.9*q,lerp(2.0,2.9,q),lerp(8.6,12.2,q)],[0,lerp(.85,.6,q),-.8])}
 return K.render(t,{warm:.15+.85*e,hz:.4,bokeh:e>.55,hot:/^(one|nothing|shares|flame|light|another|lost|helping|kind|skill|door|shrink|brighter)$/})};
