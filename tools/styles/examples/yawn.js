// Worked example: style ancient-human-2, five shots, voice + natural sound only.
import{X,W,H,PI,ss,lerp,clamp,back,at,ell,curve,rr}from'./s2.js';import{toon}from'./toon.js';import{backdrop,finish}from'./sets.js';import{env,blink,capsFrom,drawCap}from'./lib.js';
let D,C,T,B,B2;window.load=async()=>{D=await fetch('yawn.json').then(r=>r.json());C=capsFrom(D);T=D.sents.map(s=>s[1]);B=backdrop('huts','stone');B2=backdrop('field','stone',{seed:8})};
const yawn=(t,a)=>ss(a,a+.45,t)*(1-ss(a+1.15,a+1.6,t));                      // 0..1..0
const cam=(x,z,cx,cy,f)=>{x.save();x.translate(W/2,900);x.scale(z,z);x.translate(-cx,-cy);f(x);x.restore()};
const cave=(x,px,y,l,p,s=1.1)=>at(x,px,y,1,0,x=>toon(x,l,{s,...p}));
const zed=(x,a,b,t)=>{for(let i=0;i<3;i++){const u=(t*.7+i/3)%1;ell(x,a+u*70+Math.sin(u*9)*12,b-u*190,7+u*17,null,`rgba(255,255,255,${.8*(1-u)})`)}};
window.frame=t=>{const x=X,y0=yawn(t,.15),shot=T.findLastIndex(q=>t>=q-.12);const breath=Math.sin(t*2.2)*.012;
 const Y=y=>({mood:y>.3?'neutral':'sleepy',talk:y*1.35,open:y>.35?0:.9,A:[[.25+y*1.9,.35+y*.7],[.25+y*2.0,.3+y*.6]],head:-y*.18,lean:-y*.06+breath});
 if(shot<=0)cam(x,1.75-.2*ss(0,1.6,t),540,1010,x=>{x.drawImage(B,-150-t*12,0);cave(x,540,1380,'caveman2',Y(y0));if(y0>.5)zed(x,600,860,t)});
 else if(shot==1){const u=t-T[1],y=yawn(t,T[1]+.55);cam(x,1.12+u*.03,540,960,x=>{x.drawImage(B,-190-u*14,0);cave(x,330,1380,'caveman2',{...Y(0),mood:'happy',turn:.6,look:[.8,0]});cave(x,780,1390,{...looksB},{...Y(y),mood:y>.3?'neutral':'worried',turn:-.4,look:[-.7,0]})})}
 else if(shot==2){const u=t-T[2];cam(x,1+u*.025,540,960,x=>{x.drawImage(B2,-120-u*16,0);[0,1,2,3,4].forEach(i=>{const y=yawn(t,T[2]+.25+i*.32);cave(x,130+i*205,1330+(i%2)*90,i%2?looksB:i==2?looksC:'caveman2',{...Y(y),talk:y*1.35},.82)})})}
 else if(shot==3){const u=t-T[3],y=yawn(t,T[3]+.35),y2=yawn(t,T[3]+1.0);cam(x,1.2,540,980,x=>{x.drawImage(B2,-60-u*16,0);cave(x,320,1390,{...{head:'monkey',skin:'#3d3029',muz:'#d9a688',top:'none',hair:'none',size:.95,line:'#0d0b0a',lw:9}, top:'tee',topC:'#3d3029',pants:'#3d3029',hand:'#d9a688',shoes:null,legC:'#3d3029'},Y(y));dog(x,770,1400,y2,t)})}
 else{const u=t-T[4],y=yawn(t,T[4]+1.25);cam(x,1.95+ss(0,2.5,u)*.15,540,960,x=>{x.drawImage(B,-150-u*8,0);cave(x,540,1380,'caveman2',{...Y(y),mood:y>.3?'neutral':'smug',look:[0,0],A:[[.25,.3],[1.05-y*.3,1.7+y*.4]]})})}
 finish(x,'none',t);drawCap(x,C,t,{y:1560,size:96,hot:/^(yawn|yawning|contagious|chimpanzees|dogs|too)$/});return x.c.toDataURL('image/jpeg',.94)};
const looksB={head:'round',headR:100,lw:10,hair:'long',hairC:'#5a2f1a',skin:'#e8ab7e',top:'fur',topC:'#a8683a',pants:null,legC:'#e8ab7e',eyes:'round',shoes:null,line:'#0d0b0a',lash:1},looksC={...looksB,hair:'messy',hairC:'#8d8a86',beard:1,lash:0,topC:'#7a6a52'};
function dog(x,a,b,y,t){at(x,a,b,1.15,0,x=>{const c='#c98a4a',O='#0d0b0a';curve(x,[[120,-120],[175,-170],[190,-230+Math.sin(t*11)*16]],O,42);curve(x,[[120,-120],[175,-170],[190,-230+Math.sin(t*11)*16]],c,24);ell(x,40,-105,115,100,c,O,10);for(const s of[-60,-10,95])rr(x,s-18,-70,42,72,18,c,O,9);at(x,-40,-230,1,-y*.25,x=>{ell(x,0,0,92,82,c,O,10);for(const s of[-1,1])ell(x,s*82,-8,28,58,'#7a4a24',O,9,s*.25);ell(x,0,34,52,38+y*16,'#f0d3a8',O,8);if(y>.15)ell(x,0,50,28,8+y*30,'#6d1a30',O,7);ell(x,0,12,18,13,O);for(const s of[-1,1])y>.35?curve(x,[[s*36-15,-20],[s*36,-29],[s*36+15,-20]],O,8):ell(x,s*36,-22,10,14,O)})})}
