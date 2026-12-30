// papercut: the approved 5 s landscape demo (04). load() once, then the exported parts draw on any context; frame(t) draws the whole 1920x1080 demo on the world canvas X.
import{PI,clamp,lerp,ss,back,rng,cv as cv_,spl,fs,blob,curve,poly,ell,rr,limb,hull,lin,rad,at,noiseTex}from'./s2.js';
const W=1920,H=1080,cv=(w=W,h=H)=>cv_(w,h),X=cv();
// layered paper-cut stop motion: ancient Egypt pop-up, 12fps
let grain,tx={};const st=t=>Math.floor(t*12+1e-6)/12,R0=rng(2);
const wob=(p,seed,a=2.2)=>{const R=rng(seed),o=[];for(let i=0;i<p.length;i++){const q=p[i],n=p[(i+1)%p.length],L=Math.hypot(n[0]-q[0],n[1]-q[1]),k=Math.max(1,L/46|0);for(let j=0;j<k;j++)o.push([lerp(q[0],n[0],j/k)+(j?(R()-.5)*a:0),lerp(q[1],n[1],j/k)+(j?(R()-.5)*a:0)])}return o};
let sid=0;function cut(x,p,col,o={}){const q=o.raw?p:wob(p,o.seed||p.length*7+(p[0][0]|0));x.save();x.shadowColor='rgba(70,35,20,.42)';x.shadowBlur=o.b??16;x.shadowOffsetX=o.d??9;x.shadowOffsetY=(o.d??9)*1.15;x.beginPath();if(o.sm)spl(x,q,true);else{q.forEach((v,i)=>i?x.lineTo(...v):x.moveTo(...v));x.closePath()}x.fillStyle=col;x.fill();x.restore();x.save();x.clip();x.lineWidth=5;x.strokeStyle='rgba(255,250,235,.55)';x.translate(1.5,1.5);x.stroke();x.restore()}
const circ=(r,n=40)=>Array.from({length:n},(_,i)=>[Math.cos(i/n*6.283)*r,Math.sin(i/n*6.283)*r]);
const load=()=>{grain=cv(960,540);const a=noiseTex(960,540,64,4);grain.drawImage(a,0,0);grain.globalAlpha=.5;grain.drawImage(noiseTex(240,135,70,8),0,0,960,540);grain.globalAlpha=.16;const R=rng(9);for(let i=0;i<1500;i++){grain.strokeStyle=R()<.5?'#fff':'#000';grain.lineWidth=.7;const p=R()*960,q=R()*540;grain.beginPath();grain.moveTo(p,q);grain.quadraticCurveTo(p+R()*9,q+R()*9-4,p+R()*18-9,q+R()*14-7);grain.stroke()}};
const wave=(y,amp,per,ph,w=2200)=>{const p=[];for(let a=-140;a<=w;a+=per/2){p.push([a+ph,y+((Math.round((a+140)/(per/2))%2)?amp:-amp)])}p.push([w+200,H+120],[-200,H+120]);return p};
function wavecut(x,y,amp,per,ph,c){const q=wave(y,amp,per,ph);x.save();x.shadowColor='rgba(40,40,60,.42)';x.shadowBlur=16;x.shadowOffsetY=-5;x.beginPath();spl(x,q.slice(0,-2));x.lineTo(...q.at(-2));x.lineTo(...q.at(-1));x.closePath();x.fillStyle=c;x.fill();x.restore();x.save();x.clip();x.lineWidth=7;x.strokeStyle='rgba(255,255,245,.6)';x.stroke();x.restore()}
function pyramid(x,w,h,c1,c2,seed){cut(x,[[-w/2,0],[0,-h],[w*.16,0]],c1,{seed});cut(x,[[0,-h],[w/2,0],[w*.16,0]],c2,{seed:seed+1,d:5});for(let i=1;i<7;i++){const k=i/7;x.strokeStyle='rgba(120,70,30,.28)';x.lineWidth=3;x.beginPath();x.moveTo(-w/2*k,-h*(1-k));x.lineTo(w*.16*k,-h*(1-k));x.lineTo(w/2*k,-h*(1-k));x.stroke()}}
function palm(x,s,sw){cut(x,[[-15,0],[-9,-120],[6,-250],[24,-246],[14,-120],[17,0]],'#a9744a',{d:6});for(let i=0;i<6;i++){x.strokeStyle='rgba(80,45,25,.4)';x.lineWidth=4;x.beginPath();x.moveTo(-11+i*2,-30-i*36);x.lineTo(13+i*2,-34-i*36);x.stroke()}const L=[[-2.75,150,'#5f8f6a'],[-.4,150,'#5f8f6a'],[-2.35,140,'#7fae7c'],[-.8,140,'#7fae7c'],[-1.9,125,'#93bd86'],[-1.2,125,'#93bd86'],[-3.2,125,'#4f7d5e'],[.05,125,'#4f7d5e']];L.forEach(([a,l,c],i)=>at(x,14,-248,1,a+sw*(i%2?1:-1)*.05+sw*.04,x=>{const p=[[0,-8]];for(let k=1;k<8;k++)p.push([l*k/8,-20*Math.sin(k/8*PI)-2],[l*k/8+6,-8*Math.sin(k/8*PI)]);p.push([l,16]);for(let k=7;k>0;k--)p.push([l*k/8,18*Math.sin(k/8*PI)+8*k/8]);cut(x,p,c,{raw:1,d:5,b:9})}));for(const s of[-9,9])at(x,14+s,-240,1,0,x=>cut(x,circ(10,14),'#b5563c',{d:3,b:5}))}
function person(x,c,o,row){ // side figure seated/standing facing right
 cut(x,[[-22,0],[-26,-78],[-10,-96],[14,-96],[26,-78],[22,0]],o.robe,{d:5,b:8});cut(x,[[-25,-34],[23,-34],[23,-22],[-25,-22]],o.belt,{d:2,b:3});if(o.collar)cut(x,[[-25,-84],[-8,-100],[14,-100],[27,-82],[2,-66]],o.collar,{d:3,b:4});
 at(x,3,-122,1,Math.sin(row)*.05,x=>{cut(x,[[-19,18],[-20,-14],[-6,-26],[14,-23],[20,-8],[27,2],[19,8],[17,20],[0,26]],'#b87850',{d:3,b:5});cut(x,[[-30,34],[-33,-14],[-14,-37],[12,-35],[21,-16],[-3,-14],[-8,4],[-8,36]],o.hair,{d:3,b:5});if(o.band)cut(x,[[-31,-14],[20,-19],[21,-11],[-31,-5]],o.band,{d:1,b:2});x.fillStyle='#2b1a14';x.beginPath();x.ellipse(12,-4,4,3,0,0,7);x.fill();x.strokeStyle='#2b1a14';x.lineWidth=2.5;x.beginPath();x.moveTo(8,-4);x.lineTo(0,-3);x.stroke()});
 }
function boat(x,t){const row=t*5.2;
 // mast + sail
 cut(x,[[-6,-60],[-5,-420],[7,-420],[8,-60]],'#8b5a37',{d:5});const b=Math.sin(t*2.6)*10;at(x,2,-400,1,0,x=>{cut(x,[[-150,6],[-152,-8],[160,-8],[158,6]],'#8b5a37',{d:5});cut(x,[[-142,4],[150,4],[166+b,110],[140,236],[-132,236],[-120+b,110]],'#f6ead0',{d:9});cut(x,[[-131+b*.7,70],[160+b*.8,70],[164+b,116],[-122+b,116]],'#d9674a',{d:3,b:4,raw:1});at(x,18+b,166,1,0,x=>{cut(x,circ(29,26),'#e8b04a',{d:3,b:4})});cut(x,[[-142,228],[150,228],[150,241],[-142,241]],'#8b5a37',{d:5})});
 // oars behind
 cut(x,[[-300,-96],[-236,-52],[-120,-32],[130,-32],[240,-54],[312,-120],[338,-168],[352,-160],[338,-96],[276,-6],[190,34],[-170,34],[-262,-10],[-330,-88],[-346,-150],[-330,-154]],'#c98a4c',{d:12,b:20});
 const S=[[-190,{robe:'#f3e3c4',belt:'#4f8f96',hair:'#2f2426',collar:'#4f8f96'}],[-108,{robe:'#e9cfa2',belt:'#c9563f',hair:'#2f2426',band:'#c9563f'}],[96,{robe:'#f3e3c4',belt:'#e0a83e',hair:'#2f2426',collar:'#e0a83e',band:'#e0a83e'}],[182,{robe:'#e2b98a',belt:'#4f8f96',hair:'#f0dfbd',collar:'#c9563f'}]];
 S.forEach(([a,o],i)=>{const r=row+i*.25;at(x,a,-22,1,Math.sin(r)*.1,x=>person(x,0,o,r))});
 cut(x,[[-318,-66],[-250,-26],[-160,-8],[180,-8],[262,-34],[318,-92],[300,-50],[262,6],[180,44],[-160,44],[-256,4]],'#b4713a',{d:7,b:10});for(let i=0;i<9;i++)at(x,-170+i*42,18,1,.78,x=>cut(x,[[-9,-9],[9,-9],[9,9],[-9,9]],i%2?'#e8b04a':'#4f8f96',{d:2,b:3}));at(x,268,-68,1,-.4,x=>{x.fillStyle='#f6ead0';x.beginPath();x.ellipse(0,0,17,9,0,0,7);x.fill();x.fillStyle='#2b1a14';x.beginPath();x.arc(2,0,6,0,7);x.fill()});
 S.forEach(([a,o],i)=>{const r=row+i*.25,g=-.5+Math.sin(r)*.42,l=Math.max(0,Math.cos(r))*16;const hx=a+34+Math.sin(r)*12,hy=-74-l*.4;cut(x,[[a+4+Math.sin(r)*8,-104],[a+18+Math.sin(r)*8,-100],[hx+6,hy-4],[hx+3,hy+9],[a+8,-84]],'#b87850',{d:4,b:5});at(x,a+42,-34,1,g,x=>{cut(x,[[-6,-62],[5,-62],[6,120-l],[-6,120-l]],'#8b5a37',{d:5,b:7});cut(x,[[-15,112-l],[15,112-l],[18,170-l],[0,186-l],[-18,170-l]],'#e8b04a',{d:5,b:7})})})}
const frame=tt=>{const t=st(tt),x=X,f=Math.floor(t*12),jt=k=>(rng(f*13+k)()-.5);x.setTransform(1,0,0,1,0,0);x.fillStyle='#f3cfa4';x.fillRect(0,0,W,H);const z=1.02+tt*.016;x.translate(W/2,H/2);x.scale(z,z);x.translate(-W/2,-H/2);
 const pop=(k,d=.34)=>back((t-k)/d);
 [['#f0c092',150],['#eeb184',300],['#eaa277',430]].forEach(([c,y],i)=>at(x,0,0,1,0,x=>wavecut(x,y+(1-clamp(t/.3+.4*(2-i)))*0,13,300-i*30,(i*70+t*14*(i+1))%150-150,c)));
 const s=pop(.05,.4);if(s>0)at(x,1180,lerp(620,290,clamp(s,0,1.06)),1,t*.12,x=>{for(let i=0;i<16;i++)at(x,0,0,1,i*PI/8,x=>cut(x,[[-15,-142],[0,-190-(i%2)*24],[15,-142]],i%2?'#f6d271':'#f2b75a',{d:5,b:8}));cut(x,circ(135,60),'#f8dc84',{raw:1,d:12});cut(x,circ(103,60),'#fbeaa8',{raw:1,d:6})});
 for(const [a,y,k,v] of[[360,170,.35,16],[1560,130,.45,-13],[820,120,.55,10]]){const q=pop(k);if(q>0)at(x,a+t*v,y,q,jt(a)*.01,x=>cut(x,[[-120,30],[-130,2],[-84,-16],[-50,-52],[4,-44],[34,-66],[84,-32],[88,-8],[130,4],[118,32]],'#fdf3df',{sm:1,raw:1}))}
 // birds
 for(let i=0;i<3;i++){const a=((t*190+i*95)%2300)-250,w=(f+i)%2?1:-.4;if(t>.9)at(x,a-300+0,150+i*50-Math.abs(i-1)*40,1.9,0,x=>{cut(x,[[-34,-26*w],[0,2],[34,-26*w],[8,12],[0,16],[-8,12]],'#6b4a46',{raw:1,d:9,b:9})})}
 const hinge=(a,y,k,fn)=>{const q=pop(k,.42);if(q>0)at(x,a,y,[1,q],0,fn)};
 hinge(480,655,.3,x=>pyramid(x,620,400,'#eec277','#c98d4d',11));hinge(1560,655,.5,x=>pyramid(x,480,300,'#f0cb86','#cf9656',21));hinge(980,660,.62,x=>pyramid(x,330,200,'#f3d596','#d6a263',31));
 cut(x,[[-150,650],[260,628],[700,652],[1180,630],[1640,650],[2080,632],[2080,1200],[-150,1200]],'#e3b071',{seed:4});
 [[150,690,.75,1.05],[300,700,.85,.8],[1740,690,.8,1.1],[1880,705,.9,.85],[1250,682,.95,.62]].forEach(([a,y,k,s])=>{const q=pop(k,.4);if(q>0)at(x,a,y,[s,s*q],Math.sin(t*2+a)*.012,x=>palm(x,1,Math.sin(t*3+a)))});
 // small temple blocks
 const tq=pop(.9,.4);if(tq>0)at(x,745,690,[1,tq],0,x=>{cut(x,[[-120,0],[-104,-104],[104,-104],[120,0]],'#efd2a0');for(let i=0;i<4;i++)cut(x,[[-86+i*48,0],[-86+i*48,-80],[-62+i*48,-80],[-62+i*48,0]],'#c9853f',{d:4,b:5});cut(x,[[-122,-100],[-122,-122],[122,-122],[122,-100]],'#d9674a',{d:5})});
 wavecut(x,712,8,130,-((t*40)%130),'#8fc3bd');wavecut(x,772,10,150,((t*55)%150)-150,'#6fadb0');
 const bx=lerp(-480,1150,1-Math.pow(1-clamp((t-.7)/4.6),1.7));at(x,bx,842+Math.sin(t*3.4)*7+jt(1)*2,1.04,Math.sin(t*3.4+1)*.02+jt(2)*.004,x=>boat(x,t));
 wavecut(x,872,12,170,-((t*78)%170),'#569aa3');wavecut(x,950,13,190,((t*95)%190)-190,'#3f8090');
 // papyrus foreground
 [[70,1.0,1.15],[190,1.1,.9],[1800,1.05,1.2],[1690,1.2,.85],[1905,1.25,1]].forEach(([a,k,s],i)=>{const q=pop(k,.4);if(q>0)at(x,a,1120,[s,s*q],Math.sin(t*2.4+i)*.035,x=>{cut(x,[[-7,0],[-4,-330],[5,-330],[9,0]],'#4d7a53',{d:10});for(let j=0;j<9;j++)at(x,0,-326,1,-1.15+j*.29,x=>cut(x,[[-5,0],[-13,-92],[0,-116],[13,-92],[5,0]],j%2?'#7fae6c':'#9cc47e',{raw:1,d:6,b:9}))})});
 x.setTransform(1,0,0,1,0,0);x.save();x.globalCompositeOperation='soft-light';x.globalAlpha=.75;x.drawImage(grain.c,0,0,W,H);x.globalAlpha=.6;x.fillStyle=lin(x,0,0,W,H,[0,'#fff3cf'],[.6,'#c9a27a'],[1,'#7a4a3a']);x.fillRect(0,0,W,H);x.restore()};

export{load,frame,X,cut,wavecut,pyramid,palm,person,boat,circ,wave,wob};
