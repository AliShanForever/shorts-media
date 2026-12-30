// Stickman pattern (Lantern Tales): 6 shots, two people, one macro shot. Every shot hangs on the voice (Q).
import*as K from'./stickkit.js';import{env,capsFrom,drawCap}from'./lib.js';const{GY,W,H,clamp,lerp,ease,seg,kf}=K,S=.95;
const MAYA=K.folk('#8d5a3c','#ffb52e',{hair:'#2a1a22'}),OLI=K.folk('#f1cfa8','#3f8fd2');let D,C,Q;
window.load=async()=>{D=await fetch('toon_rain.json').then(r=>r.json());C=capsFrom(D);Q=D.sents.map(s=>s[1])};
const stand=(x,s,t,o)=>({x,y:K.standY(GY,s),s,face:1,breath:t*2.2,blink:K.blinkAt(t,[.9,3.1,5.4,8.2,11.6,15.5,18.8,21]),...o});
const sniff=t=>Math.max(0,Math.sin(t*5))*.5;
function duo(t,cam,o={}){K.city(cam,o.mood||'storm');const x=K.layer('act',cam);K.lamp(x,1010);const a=stand(300,S,t,o.oli),b=stand(730,S*.93,t,{face:-1,...o.maya});K.softShadow(x,a.x,GY+4,120);K.softShadow(x,b.x,GY+4,110);
 const g=[a.x+(o.reach??90),a.y+100],u=K.umbrellaGeo(g,(o.tilt||0)+Math.sin(t*2)*.012,S);K.handTo(a,'r',g);K.actor(x,'b',MAYA,b,cam,'rgba(210,225,255,1)');K.personRim(x,OLI,a,'rgba(210,225,255,1)');K.drawUmbrella(x,u);K.gripHand(x,g[0],g[1],-.1,OLI,S);K.groundHits(x,t,GY+8,GY+420,40);
 K.rain(cam,t,o.rain??1,u);return K.show(cam,t,{wet:1,rain:(o.rain??1)>0,warm:o.warm||0})}
// macro: cut through the soil, one drop, bubbles, scent rising
function soil(t,x,z=1,cx=540,cy=900){const g=x.createLinearGradient(0,0,0,1000);g.addColorStop(0,'#8fb6c8');g.addColorStop(1,'#dbe9dd');x.fillStyle=g;x.fillRect(0,0,W,H);x.save();x.translate(540,900);x.scale(z,z);x.translate(-cx,-cy);
 x.fillStyle='#7a4b30';x.fillRect(-60,980,W+120,H);const r=K.rng(4);for(let i=0;i<130;i++){const px=r()*1160-40,py=1000+r()*900,q=16+r()*44;x.fillStyle=['#8f5c3b','#6a3f29','#a26d47','#58331f'][i%4];x.beginPath();x.ellipse(px,py,q,q*.7,r()*3,0,7);x.fill()}
 for(let i=0;i<16;i++){const px=60+r()*960,py=1080+r()*330,p=1+.12*Math.sin(t*5+i);x.fillStyle=i%2?'#f6c945':'#7ee0a1';if(i%2){x.beginPath();x.ellipse(px,py,15*p,15*p,0,0,7);x.fill()}else{x.save();x.translate(px,py);x.rotate(i+t*.8);x.beginPath();x.roundRect(-26*p,-11,52*p,22,11);x.fill();x.fillStyle='#17321f';x.beginPath();x.arc(10,-2,3,0,7);x.arc(18,-2,3,0,7);x.fill();x.restore()}}
 for(let i=0;i<9;i++){const px=40+i*130;x.strokeStyle='#5da14d';x.lineWidth=9;x.lineCap='round';for(const k of[-1,0,1]){x.beginPath();x.moveTo(px,985);x.quadraticCurveTo(px+k*10,930,px+k*34+Math.sin(t*2+i)*6,890+Math.abs(k)*26);x.stroke()}}return x}
function drop(x,t,t0){const fall=seg(t,t0-.55,t0),u=t-t0;if(u<0){const y=lerp(-100,930,fall*fall);x.fillStyle='#3f8fe0';x.beginPath();x.moveTo(540,y-120);x.bezierCurveTo(600,y-30,620,y+50,540,y+50);x.bezierCurveTo(460,y+50,480,y-30,540,y-120);x.fill();return}
 const sq=Math.min(1,u*5),w=190+60*sq-20*Math.sin(u*9)*Math.exp(-u*3),h=130-50*sq+30*Math.sin(u*12)*Math.exp(-u*3);x.fillStyle='rgba(63,143,224,.86)';x.beginPath();x.ellipse(540,985,w,h,0,Math.PI,0);x.fill();x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.ellipse(470,930,40,16,-.4,0,7);x.fill();
 for(let i=0;i<10;i++){const a=((u*.5+i*.137)%1),bx=540+(((i*73)%100)/50-1)*w*.7;x.strokeStyle='rgba(255,255,255,.95)';x.lineWidth=5;x.beginPath();x.arc(bx,985-a*h*.8,9+i%3*5,0,7);x.stroke()}}
const scent=(x,t,a)=>{for(let i=0;i<14;i++){const u=(t*.42+i*.0714)%1,px=540+(((i*61)%100)/50-1)*260+Math.sin(u*7+i)*34,py=900-u*720;x.globalAlpha=a*(1-u);x.fillStyle=i%2?'#f6c945':'#7ee0a1';x.beginPath();x.arc(px,py,10+u*16,0,7);x.fill()}x.globalAlpha=1};
window.frame=t=>{if(t>90)t=Q[1]+.9;const k=Q.findLastIndex(q=>t>=q-.15),u=t-(Q[Math.max(0,k)]||0);let x;
 if(k<=0)x=duo(t,{x:560,y:900+u*8,z:1.3+u*.03},{maya:{headY:-8,tilt:-.12-sniff(t)*.05,blink:1,mouth:.7,look:-.3},oli:{look:.8,brow:1.2,mouth:-.1}});
 else if(k==1)x=duo(t,{x:720,y:900,z:1.95+u*.04},{maya:{look:-.35,mouth:.9,brow:1,tilt:-.06,hands:{l:[-60,120]},showH:{l:1}},oli:{look:.9}});
 else if(k==2){x=K.ctx;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;soil(t,x,1.5+u*.06,500+u*16,1130);x.restore();x.c=x.canvas}
 else if(k==3){x=K.ctx;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;soil(t,x,1.05+K.ease(u/1.6)*.95,540,900+K.ease(u/1.6)*70);drop(x,t,Q[3]+.65);x.restore();x.c=x.canvas}
 else if(k==4){x=K.ctx;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;soil(t,x,1.25-u*.03,540,800);drop(x,t,Q[3]+.65);scent(x,t,Math.min(1,u*2));x.restore();x.c=x.canvas}
 else x=duo(t,{x:540,y:940-u*6,z:1.22-u*.02},{mood:'dawn',rain:.35,warm:1,tilt:.05,reach:190,maya:{headY:-10,tilt:-.1,blink:1,mouth:1.1},oli:{headY:-10,tilt:.08,blink:u>.5?1:0,mouth:1,brow:.6}});
 drawCap(x,C,t,{y:1560,size:92,hot:/^(rain|smell|petrichor|bacteria|bubbles|burst|scent|ground)$/});return x.c.toDataURL('image/jpeg',.94)};
