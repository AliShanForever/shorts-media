// Jungle Ka Boss: Zippu Ki Hansi, style animal-documentary (beast engine)
import{X,W,H,PI,ss,lerp,clamp,back,at,ell,curve,rr,lin,rad}from'./s2.js';import{load as sload,lion,zebra,strip,dust,L,getSky}from'./savanna.js';import{env,blink,capsFrom,drawCap}from'./lib.js';
let D,C,T;window.load=async()=>{D=await fetch('jkb1.json').then(r=>r.json());C=capsFrom(D);T=D.sents.map(s=>s[1]);sload()};
const cam=(x,z,cx,cy,f)=>{x.save();x.translate(W/2,900);x.scale(z,z);x.translate(-cx,-cy);f(x);x.restore()};
function bg(x,t,gold){const sk=getSky(),o=t*6;x.fillStyle=lin(x,0,-300,0,820,[0,'#3f8fc4'],[1,'#fbe3ae']);x.fillRect(-700,-600,2500,1500);x.drawImage(sk,-500-o*.3,-170,3520,1728);x.fillStyle=lin(x,0,1480,0,1920,[0,'#d9a94b'],[1,'#a8702a']);x.fillRect(-700,1480,2500,600);
 x.drawImage(L.trees,-500-o*.5,250,2860,572);strip(x,L.g1,-o*.8,790,2400,1.15);strip(x,L.g2,-o*1.2+300,880,2400,1.0)}
const fg=(x,t)=>{strip(x,L.g3,-t*14,1560,2600,1.0)};
const Z=(x,px,py,s,p,o=0,rot=0,gr=0,fl=0,amt=0)=>{x.save();if(fl){x.translate(px,0);x.scale(-1,1);x.translate(-px,0)}zebra(x,px,py,s,p,amt,rot,gr,o);x.restore()};
const LN=(x,px,py,s,p,o=0,amt=0,fl=0)=>{x.save();if(fl){x.translate(px,0);x.scale(-1,1);x.translate(-px,0)}lion(x,px,py,s,p,amt,0,0,0,true,o>.15,1);x.restore()};
const laugh=(t,a,b)=>t>a&&t<b?(.5+.5*Math.sin(t*24))*.9:0;
window.frame=t=>{const x=X,e0=D.sents[0][2],e4=D.sents[4][2],s5=D.sents[5][1],e5=D.sents[5][2],s6=D.sents[6][1],sh=T.findLastIndex(q=>t>=q-.1);
 const eA=env(D,t,'A'),eZ=env(D,t,'Z'),eS=env(D,t,'S');x.setTransform(1,0,0,1,0,0);
 if(t<T[1]-.1){const z=lerp(1.05,2.5,ss(.2,e0-1.2,t)),hon=laugh(t,e0-1.1,e0);cam(x,z,lerp(620,780,ss(0,e0,t)),lerp(1000,1090,ss(0,e0,t)),x=>{bg(x,t);[[150,1230,1.15,.5],[330,1250,1.2,2]].forEach(([a,b,s,p])=>Z(x,a,b,s,p,0,Math.sin(t*3+p)*.01));Z(x,640,1300,1.6,t*2,hon,Math.sin(t*24)*.02*(hon>0?1:0)+.03*Math.sin(t*5)*(1-(hon>0?1:0)));fg(x,t)})}
 else if(t<T[2]-.1){const u=t-T[1];cam(x,1.1+u*.03,520,1030,x=>{bg(x,t);[[120,1210,1.15],[300,1250,1.2],[480,1220,1.15]].forEach(([a,b,s],i)=>Z(x,a+Math.sin(t*20+i)*3,b,s,t*2+i,0,-.05-.02*Math.sin(t*14+i)));Z(x,520,1260,1.25,t*2,eA*.9,0,0,0);Z(x,860,1330,1.1,t*2,0,.02,0,1);fg(x,t)})}
 else if(t<T[3]-.1){const u=t-T[2];cam(x,1.8+u*.04,760,1110,x=>{bg(x,t);Z(x,40-u*40,1230,1.1,t*3,0,0,0,1,.3);Z(x,170-u*50,1250,1.2,t*3,0,0,0,1,.3);Z(x,700,1360,1.7,t,eZ*.9,.02,1);fg(x,t)})}
 else if(t<T[4]-.1){const u=t-T[3],wk=clamp(1-u/1.4),sx=lerp(-80,400,ss(0,1.4,u));cam(x,1.2+u*.02,560,1070,x=>{bg(x,t);LN(x,sx,1290,1.35,t*4,eS,wk*.5);Z(x,820,1320,1.35,t,0,0,1,1);fg(x,t)})}
 else if(t<e4+.05){const u=t-T[4];cam(x,2.3+u*.02,540,1040,x=>{bg(x,t);LN(x,200,1330,1.45,t,eS,0);Z(x,880,1360,1.2,t,0,0,1,1);fg(x,t)})}
 else if(t<s5-.1){const u=t-e4,h=u>.35?laugh(t,e4+.35,s5):0;cam(x,1.15,540,1080,x=>{bg(x,t);[[60,1230],[250,1250],[440,1235]].forEach(([a,b],i)=>Z(x,a,b+Math.abs(Math.sin(t*9+i))*-8,1.15,t*2+i,h,Math.sin(t*20+i)*.04));Z(x,820,1340,1.5,t,h,Math.sin(t*20)*.06+.05*h);LN(x,640,1250,.8,t,0,0,1);fg(x,t)})}
 else if(t<e5+.1){const u=t-s5;cam(x,2.1+u*.03,540,1050,x=>{bg(x,t);LN(x,200,1330,1.45,t,eS,0);Z(x,880,1380,1.25,t,0,0,0,1);fg(x,t)})}
 else if(t<s6-.1){const sq=(.5+.5*Math.sin(t*34))*.4,u=t-e5;cam(x,2.9,330,1010,x=>{bg(x,t);LN(x,200,1330,1.45,t,sq,0);fg(x,t)})}
 else{const u=t-s6;cam(x,1.45-u*.05,540,1080,x=>{bg(x,t);[[60,1230],[250,1250]].forEach(([a,b],i)=>Z(x,a,b,1.15,t*2+i,0,Math.sin(t*4+i)*.02));LN(x,500,1320,1.3,t,eS,0);Z(x,860,1340,1.1,t,0,Math.sin(t*5)*.03,0,1);fg(x,t)})}
 x.save();x.globalCompositeOperation='soft-light';x.globalAlpha=.4;x.fillStyle=lin(x,0,0,W,H,[0,'#ffe9b0'],[1,'#8a4a2a']);x.fillRect(0,0,W,H);x.restore();x.fillStyle=rad(x,W/2,H/2,1300,[.55,'rgba(50,20,5,0)'],[1,'rgba(50,20,5,.45)']);x.fillRect(0,0,W,H);
 drawCap(x,C,t,{y:1560,size:96,hot:/^(zippu|hansi|gadhe|apni|raunak|gudgudi|pain|jungle)\W*$/i});return x.c.toDataURL('image/jpeg',.94)};
