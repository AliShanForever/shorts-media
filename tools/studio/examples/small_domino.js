import * as K from './studio.js';
const {THREE,PI,clamp,lerp,ss,box,pillar,ball,coin,cup,card,candle,hourglass,sprout}=K;let S,T,M,d=[],h=[],X=[];const TH=.16;
window.load=async()=>{S=await K.init('small_domino');T=S.T;M=K.MATS();let x=-1.9;for(let i=0;i<7;i++){const H=.34*Math.pow(1.45,i),w=H*.5,t=H*TH;const o=box(i==6?M.gold2:i==0?M.ivory:M.roy,t,H,w,.012+i*.004);o.position.set(x,0,0);S.root.add(o);d.push(o);h.push(H);X.push(x);x+=H*.52+t}};
window.frame=t=>{const on=i=>t>=T[i]-.12,t0=T[5]+1.55,seg=(a,b)=>clamp((t-a)/(b-a));
 // each piece falls, then leans on the next one (pivot at its lower front edge)
 d.forEach((o,i)=>{const k=clamp((t-t0-i*.2)/.42),a=k*k*(i==6?PI/2:1.02+.02*Math.sin(i));o.rotation.z=-a;const w=h[i]*TH/2;o.position.x=X[i]+w-Math.cos(a)*w;o.position.y=Math.sin(a)*w});
 S.key.target.position.set(.4,.8,0);S.key.angle=.8;S.key.intensity=190;K.steamAt(t);
 if(!on(1)){const q=ss(0,T[1],t);K.shot([X[0]+.3-.4*q,.5,2.5-.3*q],[X[0]+.03,.1,0])}
 else if(!on(2)){const q=ss(T[1],T[2],t);K.shot([-5.2+.5*q,1.0+.5*q,8.6+.8*q],[.75,.75,0],34)}
 else if(!on(3)){const q=seg(T[2],T[3]);K.shot([X[0]-.4+.35*q,.65,3.0],[X[0]+.25,.15,0])}
 else if(!on(4)){const q=ss(T[3],T[4],t);K.shot([lerp(X[1],X[4],q)-.5,1.1+.4*q,3.6+2.6*q],[lerp(X[1],X[4],q)+.1,.3+.3*q,0])}
 else if(!on(5)){const q=seg(T[4],T[5]);K.shot([X[6]-2.2+.3*q,.5,6.2-.5*q],[X[6]-.1,1.15,0],32)}
 else{const q=ss(T[5]+1.2,t0+1.7,t);K.shot([lerp(X[0]-.5,-7.6,q),lerp(.55,3.2,q),lerp(2.9,11.5,q)],[lerp(X[0]+.1,1.5,q),lerp(.12,.1,q),0],lerp(28,34,q))}
 return K.render(t,{warm:.75,hot:/^(smaller|never|slightly|bigger|next|biggest|smallest|push)$/})};
