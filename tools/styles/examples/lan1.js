// Lantern Tales: Why Is the Ocean Salty? style stick-history-warm
import{X,W,H,PI,ss,lerp,clamp,back,at,ell,curve,rr,poly,blob,lin,rad,rng}from'./s2.js';import{toon,LOOKS}from'./toon.js';import{backdrop,finish}from'./sets.js';import{env,blink,capsFrom,drawCap}from'./lib.js';
let D,C,T,E;window.load=async()=>{D=await fetch('lan1.json').then(r=>r.json());C=capsFrom(D);T=D.sents.map(s=>s[1]);E=D.sents.map(s=>s[2])};
const cam=(x,z,cx,cy,f)=>{x.save();x.translate(W/2,900);x.scale(z,z);x.translate(-cx,-cy);f(x);x.restore()};
const KING={...LOOKS.stick_king,hat:'crown',hatC:'#f2b82e',topC:'#b3382c'};
const RV=[[560,840],[470,960],[640,1060],[500,1170],[560,1260]];
const rp=u=>{const n=RV.length-1,k=clamp(u)*n,i=Math.min(n-1,k|0),f=k-i,a=RV[i],b=RV[i+1];return[lerp(a[0],b[0],f),lerp(a[1],b[1],f)]};
function lab(x,s,px,py,a=1){x.save();x.globalAlpha=a;x.font='60px Lilita';x.textAlign='center';x.textBaseline='middle';const w=x.measureText(s).width+50;rr(x,px-w/2,py-45,w,90,26,'#fff6dd','#3a2412',7);x.fillStyle='#3a2412';x.fillText(s,px,py+3);x.restore()}
function world(x,t,k){x.fillStyle=lin(x,0,-100,0,1260,[0,'#f1c27a'],[1,'#fbe6b8']);x.fillRect(-300,-300,1700,1700);
 ell(x,900,260,90,null,'#ffd45a','#a8641c',8);for(let i=0;i<14;i++){const a=i/14*PI*2+t*.3;curve(x,[[900+Math.cos(a)*115,260+Math.sin(a)*115],[900+Math.cos(a)*150,260+Math.sin(a)*150]],'#e0952c',8)}
 blob(x,[[-100,1000],[120,700],[300,520],[470,330],[560,300],[660,360],[820,620],[1000,860],[1200,1000],[1200,1300],[-100,1300]],'#a9764a','#3a2412',9);blob(x,[[450,380],[560,300],[640,350],[590,400],[520,380]],'#f6efe2','#3a2412',6);
 for(let i=0;i<12;i++){const r=rng(i+3);ell(x,200+r()*700,640+r()*500,10+r()*14,8,'rgba(80,45,20,.25)')}
 const cl=[[300,420],[760,520]];cl.forEach(([a,b],i)=>{for(const[dx,dy,r]of[[0,0,70],[70,-20,85],[150,10,65],[75,25,70]])ell(x,a+dx+Math.sin(t*.5+i)*12,b+dy,r,r*.7,'#f4f0ea','#3a2412',6)});
 const rainOn=ss(T[1]-.2,T[1]+.4,t)*(1-ss(E[1]+.5,E[1]+1,t));if(rainOn>0)for(let i=0;i<34;i++){const r=rng(i*9),a=250+r()*620,b=470+((t*420*(.6+r())+r()*600)%520);curve(x,[[a,b],[a-10,b+36]],`rgba(70,130,200,${.8*rainOn})`,6)}
 const rv=[];for(let i=0;i<=24;i++)rv.push(rp(i/24));curve(x,rv,'#3a2412',84);curve(x,rv,'#5fb0e8',68);
 const flow=ss(T[2]-.5,T[2],t);for(let i=0;i<22;i++){const u=((t*.18+i/22)%1),[a,b]=rp(u);ell(x,a+Math.sin(i*5)*14,b,9,null,'#fff','#3a2412',3)}
 const sea=ss(0,1,1);x.save();x.beginPath();x.moveTo(-300,1290);for(let a=-300;a<=1400;a+=40)x.lineTo(a,1290+Math.sin(a*.02+t*2)*10);x.lineTo(1400,2200);x.lineTo(-300,2200);x.closePath();x.fillStyle=lin(x,0,1290,0,1900,[0,'#3f93d4'],[1,'#1d4f8f']);x.fill();x.strokeStyle='#3a2412';x.lineWidth=7;x.stroke();x.restore();
 const vap=ss(T[3]-.2,T[3]+.5,t);if(vap>0)for(let i=0;i<9;i++){const u=((t*.3+i/9)%1),a=300+i*60+Math.sin(u*8+i)*22,b=1280-u*700;curve(x,[[a,b],[a+16,b-30],[a-12,b-60]],`rgba(255,255,255,${vap*(1-u)})`,8)}
 const sal=ss(T[4],T[4]+.5,t);for(let i=0;i<20;i++){const r=rng(i+40);ell(x,100+r()*880,1330+r()*400+Math.sin(t*2+i)*8,7,null,'#fff','#3a2412',2)}}
function grid(x,t){const a=ss(T[4]-.1,T[4]+.5,t)*(1-ss(E[4]+.5,E[4]+.9,t));if(a<=0)return;x.save();x.globalAlpha=a;rr(x,60,520,960,860,40,'#1d4f8f','#fff6dd',10);const n=1000,k=clamp((t-T[4])/2.4);for(let i=0;i<n;i++){const c=i%40,r=(i/40|0),X0=104+c*22.2,Y0=580+r*29;const salt=(i*37%1000)<35;ell(x,X0,Y0,salt&&k>.2?8:5,null,salt&&k>.2?'#ffe48a':'rgba(160,210,255,.65)')}x.restore();if(a>.5)lab(x,'35 salt in every 1000',540,1450,a)}
window.frame=t=>{const x=X,sh=T.findLastIndex(q=>t>=q-.1),u=t-T[Math.max(sh,0)];let z=1.0,cx=540,cy=1000;
 if(sh<=0){z=1.15;cx=420;cy=1130}else if(sh==1){z=1.2;cx=540;cy=640+u*14}else if(sh==2){z=1.1;cx=540;cy=lerp(900,1200,ss(0,E[2]-T[2],u))}else if(sh==3){z=1.0;cx=540;cy=1000}else if(sh==4){z=1.05;cx=540;cy=1000}else{z=1.25;cx=360;cy=1130}
 cam(x,z,cx,cy,x=>{world(x,t,sh);const kt=env(D,t,'N');
  at(x,170,1296,1,0,x=>toon(x,KING,{s:.8,mood:sh==0&&u>2.4?'shocked':sh==5&&u>2.2?'happy':'neutral',talk:kt,A:[[.3,.4],[sh==0&&u>2.2?2.6:1.2,sh==0&&u>2.2?.3:.6]],look:[1,-.2],lean:.04}));
  if(sh==0){lab(x,'RIVER: fresh',640,1010,ss(.6,1,u));lab(x,'SEA: salty',700,1400,ss(1.2,1.6,u))}
  if(sh==1)lab(x,'RAIN + ROCK',540,860,ss(.2,.6,u));if(sh==2)lab(x,'SALT TRAVELS',560,1030,.9);if(sh==3)lab(x,'SUN LIFTS WATER',540,1440,ss(.2,.6,u));if(sh==5)lab(x,'dissolved rock',640,1500,ss(.5,1,u))});
 grid(x,t);finish(x,'grain',t);drawCap(x,C,t,{y:1560,size:96,hot:/^(salty|salt|rock|rain|sun|rivers|sea|thirty-five)\W*$/i});return x.c.toDataURL('image/jpeg',.94)};
