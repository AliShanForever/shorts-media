import * as Q from './lib.js';import * as A from './avatars.js';
const {THREE,G,at,ball,cap,M,mat,PI,ss,lerp,clamp,back,rng,env,blink}=Q;let rear,S,D,C,sh,ck,hn,b1,b2,eyes=[],bush=[];
const j=f=>fetch(f).then(r=>r.json());
window.load=async()=>{D=await j('sheru.json');C=Q.capsFrom(D);
 S=Q.stage({sh:7,ki:2.9,env:.55,kp:[-5,8,6]});const sc=S.sc,R=rng(4);sc.background=new THREE.Color('#ffd9a0');sc.fog=new THREE.Fog('#ffd9a0',13,42);
 sc.add(M(new THREE.PlaneGeometry(90,90),mat('#7fae48',1),null,null,[-PI/2,0,0]));const road=M(new THREE.PlaneGeometry(3.7,80),mat('#dba468',1),[0,.01,-20],null,[-PI/2,0,0]);sc.add(road);
 const t1=mat('#8a5a34',.9),g1=[mat('#5c9440',.85),mat('#79ad46',.85),mat('#4b8343',.85)];
 for(let i=0;i<26;i++){const s=i%2?1:-1;const t=Q.tree(t1,g1[i%3],R,1.1+R()*.6);at(t,s*(4.1+R()*3.4),0,2-i*1.15);sc.add(t)}
 for(let i=0;i<16;i++){const s=i%2?1:-1,g=G();for(let k=0;k<4;k++)g.add(ball(g1[(i+k)%3],[(k-1.5)*.32,.3+(k%2)*.18,R()*.2],.42));at(g,s*(2.45+R()*.35),0,2.4-i*1.05);sc.add(g);bush.push(g);
  if(i%3!=1){const e=G();for(const q of[-1,1]){const y=Q.eye(.11,['#7a3b1c','#2f6f4f','#3a3a8c'][i%3],'#6b4a36',{big:1.3});at(y,q*.13,0,0);e.add(y);y.set(1)}at(e,-s*.12,.5,.42);g.add(e);eyes.push(e)}}
 for(let i=0;i<60;i++){sc.add(ball(mat(['#e6b679','#c98f55','#f0c78d'][i%3],1),[(R()-.5)*3.4,.02,3-R()*14],.03+R()*.05))}
 rear=G();for(let i=0;i<10;i++){const s=i%2?1:-1;const q=Q.tree(t1,g1[i%3],R,1.2);at(q,s*(2.6+R()*2.4),0,8+i*.9);rear.add(q);const b=G();for(let k=0;k<4;k++)b.add(ball(g1[(i+k)%3],[(k-1.5)*.32,.3+(k%2)*.18,0],.42));at(b,s*(1.9+R()),0,6+i*.5);rear.add(b)}sc.add(rear);
 // bunting over the road
 for(let r=0;r<4;r++){const z=-1.8-r*4,p=[];for(let i=0;i<=16;i++){const u=i/16;p.push([(u-.5)*8,4.9-Math.sin(u*PI)*.75,z])}sc.add(Q.tube(mat('#7a4a2a'),p,.015,40));p.forEach((q,i)=>{if(i&&i<16){const f=M(new THREE.ConeGeometry(.19,.4,3),mat(['#e8453c','#ffc531','#2fa7a5','#f7f2e8'][i%4],.8),[q[0],q[1]-.2,q[2]],[1,1,.1],[PI,0,0]);sc.add(f)}})}
 sh=A.sheru();ck=A.chick();hn=A.hen();b1=A.chick('#ffe27a');b2=A.chick('#ffbf47');for(const c of[ck,hn,b1,b2])sc.add(c.g);sc.add(sh.g);b1.g.scale.setScalar(.8);b2.g.scale.setScalar(.72);
};
window.frame=t=>{
 const v=env(D,t,'S'),vc=env(D,t,'C');S.x.filter='none';
 // Sheru walks in, stops for the chick, then steps back and bows them through
 const stop=4.75,p=Math.min(t,stop)*1.75,z=lerp(-9.2,0,clamp(t/stop)),step=ss(15.95,16.7,t);
 if(t<stop){Q.walk(sh,p,.5);sh.hips.rotation.z=Math.sin(p*PI)*.05;sh.hips.rotation.y=-Math.sin(p*PI)*.13;sh.chest.rotation.y=Math.sin(p*PI)*.2;sh.head.rotation.set(-.05,-Math.sin(p*PI)*.1,-Math.sin(p*PI)*.05);sh.g.position.set(0,0,z)}
 else{const k=t-stop,look=ss(5.1,5.7,t)*(1-ss(10.0,10.4,t))+ss(17.2,17.8,t)*.75;sh.g.position.set(-1.05*step,0,-.95*step);sh.L.forEach(l=>l.pose(0,.02));const w=ss(15.95,16.32,t)*(1-ss(16.35,16.72,t));sh.L[0].pose(.35*w,.5*w);sh.hips.position.y=sh.hipY;sh.hips.rotation.set(0,.12*step,0);
  const br=Math.sin(t*2.2)*.012,talk=t>10.2&&t<15.85;const bow=ss(16.6,17.05,t)*.0;
  sh.chest.rotation.set(.06*look+br+.2*step*(1-ss(17.4,18,t)*.4),0,0);
  sh.head.rotation.set(.42*look-.04+(talk?Math.sin(t*5.2)*.04-v*.05:0),(talk?Math.sin(t*1.7)*.1:0)+.35*step*ss(17.3,17.8,t),(talk?Math.sin(t*2.6)*.05:0));
  const poc=1-step;const a1=ss(10.3,10.7,t)*(1-ss(13.1,13.5,t)),a2=ss(13.55,13.9,t)*(1-ss(15.75,16.0,t));
  // right arm (screen right): points, then opens out; left arm rests, then sweeps the way
  sh.A[1].pose(lerp(.2,.35,a1)+a2*.55+step*.62,.15+a1*(1.15+Math.sin(t*6)*.12)+a2*.75+step*.55,.35+a1*.95+a2*.5+step*.1,-(a1*.2)+a2*.7+step*.3);
  sh.A[0].pose(lerp(.2,.28,a1)+a2*.1+step*.15,.1+step*.75,lerp(.35,.6,a1)+step*.35,step*.1);
  if(step>0)sh.A[0].pose(.25,.1+step*.55,.45+step*1.15,-.75*step);
 }
 sh.tail.rotation.y=Math.sin(t*2.3)*.35;sh.talk(clamp(v*1.15));sh.br.forEach((b,i)=>b.position.y=.3+ss(5.3,5.6,t)*(1-ss(6.9,7.2,t))*.06+(i==1?ss(18.9,19.1,t)*.05:0));
 const peek=ss(9.45,9.75,t)*(1-ss(10.05,10.3,t)),tip=ss(19.0,19.35,t);sh.shades(Math.max(peek*.8,tip));sh.E.forEach((e,i)=>e.set(i==0&&t>19.75&&t<20.35?0:blink(t,[5.5,9.9,20.9]),0,.15));
 // chick: stands its ground, then follows its mum
 const go=ss(17.1,17.2,t),dx=clamp((t-16.55)/2.75);const mv=ss(17.3,18.1,t);ck.g.visible=t>4.9;ck.g.position.set(.42*mv,0,lerp(1.75,.35,mv));
 const turn=ss(9.9,10.3,t)*0;ck.g.rotation.y=lerp(lerp(PI+.25,PI*1.5+.45,ss(16.05,16.4,t)),lerp(PI+.2,PI*2-.95,ss(17.95,18.2,t)),ss(17.2,17.4,t));
 if(t>17.3&&t<18.1)ck.walk((t-17.3)*7);else{ck.walk(0);ck.b.position.y=.4+vc*.035+Math.max(0,Math.sin((t-19.3)*9))*ss(19.3,19.4,t)*(1-ss(20.2,20.4,t))*.09}
 ck.talk(vc);ck.head.rotation.x=t>5&&t<16?-.38:t>18.2?-.35:0;ck.wings(t>7.3&&t<9.4?.55+Math.sin(t*24)*.3*vc+.2:.12+vc*.6);ck.E.forEach(e=>e.set(blink(t,[6.3,8.4,18.6,20.7])));
 // mum and the little ones cross
 const hx=-3.5+(t-16.05)*3.15,w=(t-16)*5.5;[[hn,0],[b1,-1.15],[b2,-1.8]].forEach(([c,o],i)=>{c.g.visible=t>16;c.g.position.set(hx+o,0,1.0+(i?.08:0));c.g.rotation.y=PI/2;c.walk(w*(i?1.5:1))});hn.E.forEach(e=>e.set(blink(t,[17.5,19.2])));b1.E.concat(b2.E).forEach(e=>e.set(blink(t,[18,20])));
 bush.forEach((b,i)=>{b.rotation.z=Math.sin(t*22+i*2)*.02*(t<4.6?1:0);b.position.y=0});eyes.forEach((e,i)=>{e.position.y=.38+.3*back((t-.25-i*.13)/.3)-.0;e.children.forEach(y=>y.set(blink(t,[1.1+i*.31,3.2+i*.17,8+i*.4]),clamp((z+1.5)*.0+Math.sin(i)*.3,-.4,.4),0))});
 // shots
 const thud=t<stop?Math.max(0,1-((p*1+.5)%1)/.25)*.018:0;
 if(t<2.55)S.shot([.0,.62,lerp(4.6,3.9,t/2.55)],[0,lerp(1.9,1.75,t/2.55)+thud,-5],30);
 else if(t<4.98){const q=sh.g.position.z;S.shot([.75,1.95,q+4.6],[0,2.35+thud,q],30)}
 else if(t<7.18){const k=ss(4.98,7.18,t);S.shot([2.5-.25*k,.75,7.4-.45*k],[.22,1.62,.6],34)}
 else if(t<9.42){const k=ss(7.18,9.42,t);S.shot([-.75+.15*k,.95,-.95+.12*k],[.05,.72,1.75],30);}
 else if(t<13.42){const k=ss(9.42,13.42,t);S.shot([-.35+.25*k,2.35,4.55-.55*k],[.02,2.62,0],30)}
 else if(t<15.95){const k=ss(13.42,15.95,t);S.shot([.8-.2*k,2.3,5.7-.3*k],[0,2.35,0],30)}
 else if(t<17.95){const k=ss(15.95,17.95,t);S.shot([.15,1.75,8.9-.5*k],[-.1,1.55,.4],30)}
 else{const k=ss(17.95,21,t);S.shot([.25-.1*k,1.45,8.5-.55*k],[-.42,1.72,0],32)}
 const D2=t>=7.18&&t<9.42;sh.g.visible=!D2;rear.visible=D2;S.key.position.set(-5,8,D2?-7:6);
 return S.out(x=>Q.drawCap(x,C,t,{hot:/^(badshah|khaali|chooza|pehle|mummy|boss|raasta|sheru|bhai)$/,y:t>=7.18&&t<9.42?1500:1480}))};
