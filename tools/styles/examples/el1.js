// Lantern Tales: Why do we hiccup? style vector-health (flat vector, bold black outline, white bg, red/green cues). Visual metaphor.
import{X,W,H,PI,ss,lerp,clamp,back,at,ell,curve,rr,poly,blob,lin,rad,limb}from'./s2.js';import{toon,LOOKS}from'./toon.js';import{backdrop,finish}from'./sets.js';import{env,blink,capsFrom,drawCap}from'./lib.js';
let D,C,T,E,B;window.load=async()=>{D=await fetch('el1.json').then(r=>r.json());C=capsFrom(D);T=D.sents.map(s=>s[1]);E=D.sents.map(s=>s[2]);B=backdrop('plain','white',{seed:3,sun:0})};
const O='#111318',P=(x,l,px,py,p,s=1)=>at(x,px,py,1,0,x=>toon(x,l,{s,...p}));
const HL={...LOOKS.health,hairC:'#3b2a20',topC:'#e2574c'};
const cam=(x,z,cx,cy,f)=>{x.save();x.translate(W/2,900);x.scale(z,z);x.translate(-cx,-cy);f(x);x.restore()};
function lab(x,s,px,py,c='#111318',sz=44){x.save();x.font=`${sz}px Lilita`;x.textAlign='center';x.fillStyle='#fff';x.strokeStyle=O;x.lineWidth=10;x.lineJoin='round';x.strokeText(s,px,py);x.fillStyle=c;x.fillText(s,px,py);x.restore()}
const bad=(x,px,py,s,t)=>at(x,px,py,s*(1+.04*Math.sin(t*8)),0,x=>{ell(x,0,0,64,null,'#f2352f',O,9);for(const q of[-1,1])curve(x,[[-26*q,-26],[26*q,26]],'#fff',18)});
const good=(x,px,py,s,t)=>at(x,px,py,s*(1+.04*Math.sin(t*8)),0,x=>{ell(x,0,0,64,null,'#23c268',O,9);x.beginPath();x.moveTo(-28,4);x.lineTo(-6,26);x.lineTo(30,-22);x.strokeStyle='#fff';x.lineWidth=18;x.stroke()});
// torso cutaway. k: hiccup pull 0..1, g: glottis closed 0..1, br: breath
function torso(x,cx,cy,s,k,g,br,airK){at(x,cx,cy,s,0,x=>{
 blob(x,[[-170,-330],[-210,-120],[-190,160],[-120,330],[120,330],[190,160],[210,-120],[170,-330],[90,-390],[-90,-390]],'#f6c19b',O,10);
 rr(x,-34,-520,68,220,20,'#f6c19b',O,10);ell(x,0,-560,70,null,'#f6c19b',O,10);
 rr(x,-16,-500,32,260,10,'#c8d4e4',O,6);
 for(const q of[-1,1]){const sz=1+br*.08-k*.0;blob(x,[[q*20,-250],[q*130,-290],[q*160,-120],[q*140,30],[q*40,60]],'#f19aa8',O,9)}
 curve(x,[[-16,-230],[-60,-170],[-110,-120]],O,6);curve(x,[[16,-230],[60,-170],[110,-120]],O,6);
 // glottis gate
 const gw=lerp(15,-1,g);rr(x,-16-gw+4,-400,gw+12,22,6,'#7a2f3a',O,5);rr(x,4,-400,gw+12,22,6,'#7a2f3a',O,5);
 // diaphragm dome
 const dy=lerp(40,150,k);blob(x,[[-190,150],[-120,dy-40],[0,dy-70],[120,dy-40],[190,150],[120,dy+20],[0,dy+10],[-120,dy+20]],k>.1?'#f2352f':'#23c268',O,10);
 ell(x,0,240,110,60,'#e8a07a',O,8);
 if(airK>0)for(let i=0;i<4;i++){const u=(airK*1.2+i/4)%1;at(x,0,-540+u*300,1,0,x=>poly(x,[[-18,-10],[18,-10],[0,24]],`rgba(60,130,230,${1-u*.6})`,O,4))}
})}
window.frame=t=>{const x=X,sh=T.findLastIndex(q=>t>=q-.1),u=t-T[Math.max(sh,0)],eN=env(D,t,'N');x.drawImage(B,-160,0);if([1,2,4,5].includes(T.findLastIndex(q=>t>=q-.1))){x.fillStyle='#fff';x.fillRect(0,0,1080,1920)}
 const hic=Math.max(0,Math.sin(t*3.3))>.97||false;
 if(sh<=0){cam(x,1.1,540,1000,x=>{P(x,HL,540,1380,{mood:u<1.6?'neutral':'shocked',talk:eN,hop:u>1.2?Math.max(0,Math.sin((u-1.2)*9))*30:0,A:[[.5,.3],[.5,.3]],head:u>1.2?-Math.max(0,Math.sin((u-1.2)*9))*.1:0},1.15);if(u>1.15){const b=back((u-1.15)/.3);at(x,780,860,b*(1+.05*Math.sin(t*10)),-.15,x=>{poly(x,[[-110,0],[-60,-70],[-20,-20],[10,-90],[40,-20],[90,-60],[80,0],[120,30],[60,50],[70,100],[10,70],[-30,110],[-50,60],[-110,70],[-80,30]],'#f2352f',O,9);lab(x,'HIC!',0,22,'#fff',58)})}})}
 else if(sh==1){const k=ss(.9,1.6,u)*(u<3.2?1:0);cam(x,1.0,540,1000,x=>{torso(x,540,1080,.95,k,0,Math.sin(t*2)*.5+.5,0);lab(x,'DIAPHRAGM',540,1500-60,k>.5?'#f2352f':'#23c268',52);if(k>.5)for(const q of[-1,1])at(x,540+q*250,1180+k*50,1,0,x=>{poly(x,[[-26,-50],[26,-50],[26,10],[50,10],[0,70],[-50,10],[-26,10]],'#f2352f',O,7)})});if(k>.5)bad(x,900,420,1,t);else good(x,900,420,1,t);lab(x,'visual metaphor',540,330,'#6b7a90',36)}
 else if(sh==2){const a=ss(0,1,u),g=ss(1.3,1.6,u);cam(x,1.3,540,900,x=>{torso(x,540,1230,.95,1,g,0,a);if(g>0)lab(x,'SNAP!',540,640,'#f2352f',70)});bad(x,900,420,1,t);lab(x,'visual metaphor',540,330,'#6b7a90',36)}
 else if(sh==3){const b=back(u/.3);cam(x,1.1,540,1000,x=>{P(x,HL,540,1380,{mood:'shocked',talk:eN,hop:Math.max(0,Math.sin(u*9))*26},1.15);at(x,540,820,b*(1+.04*Math.sin(t*12)),0,x=>{for(let i=0;i<4;i++)curve(x,[[-150-i*40,-60-i*20],[-110-i*40,0],[-150-i*40,60+i*20]],'#f2352f',12-i*2);for(let i=0;i<4;i++)curve(x,[[150+i*40,-60-i*20],[110+i*40,0],[150+i*40,60+i*20]],'#f2352f',12-i*2);lab(x,'hic',0,22,'#f2352f',110)})})}
 else if(sh==4){cam(x,1,540,1000,x=>{x.fillStyle='#ffe2de';x.fillRect(0,0,540,1920);x.fillStyle='#dcf6e4';x.fillRect(540,0,540,1920);x.fillStyle=O;x.fillRect(534,0,12,1920);
  // left: fast eating + fizz can
  at(x,270,900,1,0,x=>{rr(x,-70,-170,140,250,26,'#e2574c',O,9);rr(x,-70,-170,140,50,20,'#c8cdd4',O,9);for(let i=0;i<7;i++){const k=(t*.9+i/7)%1;ell(x,-40+(i%4)*26,-200-k*140,10,null,'rgba(255,255,255,.9)',O,4)}rr(x,-120,160,240,40,20,'#f4d28a',O,9);ell(x,0,150,100,40,'#c98d54',O,9)});bad(x,270,560,1,t);lab(x,'FAST + FIZZY',270,1250,'#f2352f',54);
  // right: slow
  at(x,810,880,1,0,x=>{ell(x,0,50,130,100,'#ffffff',O,9);ell(x,0,50,86,66,'#f4d28a',O,8);curve(x,[[-30,40],[0,10],[30,40]],O,7);at(x,150,-100,1,0,x=>{ell(x,0,0,70,null,'#fff',O,9);curve(x,[[0,0],[0,-44]],O,8);curve(x,[[0,0],[34,16]],O,8)})});good(x,810,560,1,t);lab(x,'SLOW + CALM',810,1250,'#23c268',54);})}
 else if(sh==5){cam(x,1,540,1000,x=>{x.fillStyle='#dcf6e4';x.fillRect(0,0,1080,920);x.fillStyle='#ffe2de';x.fillRect(0,920,1080,1000);x.fillStyle=O;x.fillRect(0,914,1080,12);
  at(x,300,600,1,0,x=>{ell(x,0,0,120,null,'#fff',O,10);for(let i=0;i<12;i++){const a=i/12*PI*2;curve(x,[[Math.cos(a)*100,Math.sin(a)*100],[Math.cos(a)*112,Math.sin(a)*112]],O,5)}const a=t*1.2;curve(x,[[0,0],[Math.sin(a)*80,-Math.cos(a)*80]],O,9);curve(x,[[0,0],[Math.sin(a*.1)*50,-Math.cos(a*.1)*50]],O,9)});lab(x,'A FEW MINUTES',700,560,'#23c268',58);good(x,930,420,.8,t);
  at(x,300,1250,1,0,x=>{rr(x,-130,-130,260,250,18,'#fff',O,10);rr(x,-130,-130,260,70,18,'#f2352f',O,10);for(let i=0;i<12;i++)ell(x,-90+(i%4)*60,-20+(i>>2)*60,10,null,O)});lab(x,'DAYS? ASK A DOCTOR',700,1230,'#f2352f',50);bad(x,930,1050,.8,t)})}
 else{cam(x,1.1,540,1000,x=>{P(x,HL,540,1380,{mood:'smug',talk:eN,hop:u>1.1?Math.max(0,Math.sin((u-1.1)*9))*26:0,A:[[.5,.3],[1.0,.8]],head:Math.sin(t*3)*.04},1.15);if(u>1.1){const b=back((u-1.1)/.3);lab(x,'hic!',760,860,'#f2352f',70*b)}})}
 finish(x,'none',t);drawCap(x,C,t,{y:1560,size:96,hot:/^(hiccup|diaphragm|snap|hic|vocal|minutes|doctor)\W*$/i});return x.c.toDataURL('image/jpeg',.94)};
