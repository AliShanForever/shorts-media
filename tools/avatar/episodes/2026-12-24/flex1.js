import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,stars,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,SC,lab,V} from './base.js';
let S,D,C,sh,lb,acts,coins=[],R0=rng(21),spots=[];
window.load=async()=>{D=await J('flex1.json');C=Q.capsFrom(D);S=Q.stage({sh:9,ki:1.6,env:.45,key:'#ffe6b0',kp:[-5,9,7],rim:'#ffb35a',ri:1.8});const sc=S.sc;sky(sc,'#0b0f2e','#3a2a6a',['#1c1a48',14,60]);stars(sc,120,3);
 plane(sc,'#1b1a2e',80,80,0);box(sc,'#e9e2d0',[12,.12,8],[0,.06,.5],null,.2);for(let i=0;i<6;i++)box(sc,i%2?'#d8cfb8':'#f4eddc',[2,.02,8],[-5+i*2,.13,.5],null,.2);box(sc,'#b81f33',[3.2,.03,8],[0,.15,.6],null,.9);
 for(let i=0;i<14;i++){const h=3+R0()*7,x=-16+i*2.6;box(sc,['#222a55','#2c2f66','#1f2650'][i%3],[2.2,h,2],[x,h/2,-14-R0()*4]);for(let k=0;k<h*1.2;k++)if(R0()<.55)box(sc,'#ffd98a',[.28,.34,.05],[x-.7+(k%2)*.8,.8+Math.floor(k/2)*.9,-12.95])}
 box(sc,'#d4af37',[.12,3.4,.12],[-5.6,1.7,-2.4]);box(sc,'#d4af37',[.12,3.4,.12],[5.6,1.7,-2.4]);for(let i=0;i<12;i++){const x=-5.6+i*1.02;sph(sc,'#fff1b0',.1,[x,3.35-Math.sin(i/11*PI)*.4,-2.4]).material=new THREE.MeshBasicMaterial({color:'#fff1b0'});glow(sc,'#ffd27a',.9,[x,3.35-Math.sin(i/11*PI)*.4,-2.4],.8)}
 for(const x of[-4.5,4.5]){cyl(sc,'#d4af37',.35,.4,1.6,[x,.8,-1.6],null,.3);for(let k=0;k<3;k++)sph(sc,'#d4af37',.3,[x+(k-1)*.2,1.8+k*.0,-1.6],[.3,.14,.3]);}
 for(let i=0;i<4;i++){const s=new THREE.SpotLight('#fff0c0',90,30,.35,.6,1);s.position.set(-6+i*4,9,3);s.target.position.set(0,1.5,.6);sc.add(s,s.target);spots.push(s)}
 for(let i=0;i<70;i++){const c=M(new THREE.CylinderGeometry(.16,.16,.035,18),mat('#ffcf3a',.25,{metalness:.8}));c.userData={x:(R0()-.5)*7,z:R0()*4-1.5,s:3+R0()*2.5,o:R0()*10};sc.add(c);coins.push(c)}
 sh=A.sheru();lb=make('lambu',0);sc.add(sh.g,lb.g);const m=sn(D);
 acts=[actor(sh,D,'S',{pos:[[0,-.95,.9]],ry:[[0,.2],[m.a(4),.1]],y:[[0,.15]],h:[[0,0,0,0],[m.a(1),-.1,.1,0],[m.a(4),-.15,0,0]],
   a1:[[m.a(1)-.2,IDLE],[m.a(1)+.25,[1.3,.4,.5,0]],[m.b(1)+.2,[1.3,.4,.5,0]],[m.b(1)+.7,IDLE],[m.a(4)-.1,[.5,1.1,1.2,0]],[m.b(4),[.5,1.1,1.2,0]],[m.b(4)+.6,IDLE]],
   a0:[[m.a(1)-.2,IDLE],[m.a(1)+.25,[1.3,.4,.5,0]],[m.b(1)+.2,[1.3,.4,.5,0]],[m.b(1)+.7,IDLE],[m.a(3),[.3,.5,1.6,0]],[m.b(3),[.3,.5,1.6,0]],[m.b(3)+.5,IDLE]]}),
  actor(lb,D,'T',{pos:[[0,1.25,.4]],ry:[[0,-.25]],y:[[0,.15]],mood:[[0,'proud'],[m.a(0)+.5,'laughing'],[m.a(1)+.3,'shocked'],[m.a(2),'angry'],[m.a(3)+.3,'sad'],[m.a(4)+.5,'shy']],h:[[0,-.1,-.1,0],[m.a(2),-.15,.2,.05],[m.a(3)+.4,.3,0,.1]],lean:[[0,0],[m.a(3)+.4,.2]],
   a0:[[m.a(0)+.2,IDLE],[m.a(0)+.5,[1.2,.5,.8,0]],[m.b(0),[1.2,.5,.8,0]],[m.b(0)+.4,IDLE],[m.a(2),[.7,.9,1.0,0]],[m.b(2),[.7,.9,1.0,0]],[m.b(2)+.4,IDLE]],a1:[[m.a(0)+.2,IDLE],[m.a(0)+.5,[1.3,.4,.5,0]],[m.b(0),[1.3,.4,.5,0]],[m.b(0)+.4,IDLE]]})];
};
window.frame=t=>{const m=sn(D),a=m.a,b=m.b;acts.forEach(f=>f(t));
 sh.shades(ss(b(4)-.6,b(4)-.3,t));const rain=ss(a(4)-.2,a(4)+.3,t);
 coins.forEach((c,i)=>{const u=c.userData;c.visible=rain>.02;c.position.set(u.x,((9-(t-(a(4)-.2))*u.s-u.o*.4)%10+10)%10,u.z);c.rotation.set(t*6+i,t*4,0)});
 cam(S,[[b(0)+.15,[.6,3.0,10.6],[.1,2.6,0],[.2,2.8,8.6],[.1,2.7,.4],32],
  [b(1)+.15,[-2.2,1.0,5.8],[-.95,2.9,.9],[-1.6,1.1,4.8],[-.95,3.0,.9],32],
  [b(2)+.15,[3.2,2.8,7.4],[1.25,3.4,.4],[2.5,2.8,6.4],[1.25,3.5,.4],32],
  [b(3)+.15,[-1.9,2.0,6.0],[-.95,2.8,.9],[-1.3,2.2,4.8],[-.95,2.9,.9],32],
  [99,[-1.5,.9,5.8],[-.95,3.0,.9],[-.9,1.0,4.6],[-.95,3.1,.9],33]],t,.0);
 return S.out(x=>{Q.drawCap(x,C,t,{hot:/^(million|billion|trillion|dollar|rutba|bank|dil|sheru|keemat)/i,y:1560,size:110});
  const P=(txt,t0,t1,X,Y,o)=>lab(x,txt,X,Y,Math.min(ss(t0,t0+.25,t),1-ss(t1-.3,t1,t)),o);
  P('$1,000,000 WATCH',a(0)+.2,a(0)+1.7,540,330,{fg:'#ffe27a',size:56});P('$1,000,000,000 BUNGALOW',a(0)+1.7,b(0)+.2,540,330,{fg:'#ffe27a',size:50});
  P('$1,000,000,000,000 RUTBA',a(1),b(1)+.6,540,330,{bg:'#b81f33',fg:'#ffe27a',size:64});P('BANK? 🏦',a(2)+.3,b(2),540,330,{fg:'#9be7a8',size:60});P('PRICELESS 👑',a(4),D.total,540,330,{bg:'#b81f33',fg:'#ffe27a',size:78});})};
