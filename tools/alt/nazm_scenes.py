"""Dil Ki Dhun director scenes (Canvas 2D, stick-figure look): 'Neem Ka Jhoola'. usage: nazm_scenes.py song_vo.json outdir"""
import json, sys, os
vo = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
BAR = vo["bar"]; TOT = vo["total"]
LIB = r"""
const W=1080,H=1920; const cv=document.createElement('canvas'); cv.width=W; cv.height=H; cv.style.cssText='position:absolute;left:0;top:0;width:1080px;height:1920px'; document.body.style.cssText='margin:0;width:1080px;height:1920px;overflow:hidden;background:#000'; document.body.appendChild(cv); const g=cv.getContext('2d');
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,k)=>a+(b-a)*k, sst=(a,b,x)=>{const k=clamp((x-a)/(b-a));return k*k*(3-2*k)};
function rnd(seed){let a=seed|0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const OUT='#1a1210'; const LW=9;
function sky(stops){const gr=g.createLinearGradient(0,0,0,1250);stops.forEach(([k,c])=>gr.addColorStop(k,c));g.fillStyle=gr;g.fillRect(0,0,W,H);}
function ground(c1,c2){g.fillStyle=c1;g.fillRect(0,1180,W,740);const gr=g.createLinearGradient(0,1180,0,1920);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fillRect(0,1180,W,740);g.strokeStyle=OUT;g.lineWidth=LW;g.beginPath();g.moveTo(0,1182);g.lineTo(W,1182);g.stroke();}
function blobp(x,y,r,fill,sq=1){g.beginPath();g.ellipse(x,y,r,r*sq,0,0,7);g.fillStyle=fill;g.fill();g.lineWidth=LW;g.strokeStyle=OUT;g.stroke();}
function cloud(x,y,s,fill='#fff'){[[0,0,60],[55,-22,52],[110,0,58],[55,18,46]].forEach(([dx,dy,r])=>{g.beginPath();g.arc(x+dx*s,y+dy*s,r*s,0,7);g.fillStyle=fill;g.fill();});g.lineWidth=LW;g.strokeStyle=OUT;[[0,0,60],[55,-22,52],[110,0,58]].forEach(([dx,dy,r])=>{g.beginPath();g.arc(x+dx*s,y+dy*s,r*s,Math.PI*.9,Math.PI*2.1);g.stroke();});}
function hut(x,y,w,h,wall,roof){g.fillStyle=wall;g.fillRect(x,y-h,w,h);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(x,y-h,w,h);g.beginPath();g.moveTo(x-20,y-h);g.lineTo(x+w/2,y-h-w*.5);g.lineTo(x+w+20,y-h);g.closePath();g.fillStyle=roof;g.fill();g.stroke();g.fillStyle='#3b2416';g.fillRect(x+w*.38,y-h*.55,w*.24,h*.55);g.strokeRect(x+w*.38,y-h*.55,w*.24,h*.55);}
function tree(x,y,s,sway,leaf1='#4f8a3a',leaf2='#6aa84f'){g.lineWidth=LW;g.strokeStyle=OUT;g.fillStyle='#6b4423';g.beginPath();g.moveTo(x-34*s,y);g.lineTo(x-22*s,y-420*s);g.lineTo(x+22*s,y-420*s);g.lineTo(x+34*s,y);g.closePath();g.fill();g.stroke();
 g.beginPath();g.moveTo(x,y-330*s);g.quadraticCurveTo(x-150*s,y-390*s,x-300*s,y-340*s);g.moveTo(x,y-330*s);g.quadraticCurveTo(x+150*s,y-390*s,x+300*s,y-340*s);g.lineWidth=18*s;g.strokeStyle='#6b4423';g.stroke();g.lineWidth=LW;g.strokeStyle=OUT;
 [[-200,-560,150],[0,-640,190],[200,-560,150],[-80,-470,130],[110,-480,130],[-290,-450,100],[290,-450,100]].forEach(([dx,dy,r],i)=>{blobp(x+dx*s+Math.sin(sway+i)*8*s,y+dy*s+Math.cos(sway*1.1+i)*5*s,r*s,i%2?leaf1:leaf2);});}
function swing(x,topY,len,ang,s=1){const bx=x+Math.sin(ang)*len, by=topY+Math.cos(ang)*len;g.lineWidth=LW*.8;g.strokeStyle=OUT;g.beginPath();g.moveTo(x-45*s,topY);g.lineTo(bx-45*s,by);g.moveTo(x+45*s,topY);g.lineTo(bx+45*s,by);g.stroke();g.fillStyle='#b9833e';g.lineWidth=LW;g.beginPath();g.rect(bx-62*s,by,124*s,20*s);g.fill();g.stroke();return [bx,by];}
function ladder(){}
function fig(o){ // stick figure: x,y feet, s scale, pose
 const {x,y,s=1,lean=0,aL=2.6,aR=.5,lL=.12,lR=-.12,cap=null,scarf=null,alpha=1,sit=false,face=0,mouth='flat',closed=false,bob=0}=o; g.save();g.globalAlpha=alpha;g.lineCap='round';g.lineJoin='round';
 const hip=[x,y-130*s+bob], neck=[x+lean*60*s,y-235*s+bob], head=[neck[0]+lean*12*s,neck[1]-40*s];
 g.strokeStyle=OUT;g.lineWidth=13*s;
 const limb=(p,a1,l1,a2,l2)=>{const m=[p[0]+Math.sin(a1)*l1,p[1]+Math.cos(a1)*l1];const e=[m[0]+Math.sin(a2)*l2,m[1]+Math.cos(a2)*l2];g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(m[0],m[1]);g.lineTo(e[0],e[1]);g.stroke();return e;};
 if(sit){limb(hip,1.45,70*s,.1,70*s);limb(hip,1.55,70*s,.2,70*s);}else{limb(hip,lL,70*s,lL*.5,62*s);limb(hip,lR,70*s,lR*.5,62*s);}
 g.beginPath();g.moveTo(hip[0],hip[1]);g.lineTo(neck[0],neck[1]);g.stroke();
 const sh=[neck[0],neck[1]+16*s]; const eL=limb(sh,aL,52*s,aL+.3,48*s), eR=limb(sh,aR,52*s,aR-.3,48*s);
 if(scarf){g.strokeStyle=scarf;g.lineWidth=16*s;g.beginPath();g.moveTo(neck[0]-24*s,neck[1]+4*s);g.lineTo(neck[0]+24*s,neck[1]+4*s);g.stroke();g.lineWidth=14*s;g.beginPath();g.moveTo(neck[0]+20*s,neck[1]+4*s);g.quadraticCurveTo(neck[0]+80*s,neck[1]+30*s+Math.sin(o.t*5)*14*s,neck[0]+140*s,neck[1]+10*s+Math.sin(o.t*4)*20*s);g.stroke();g.strokeStyle=OUT;}
 g.fillStyle='#fffaf0';g.lineWidth=11*s;g.beginPath();g.arc(head[0],head[1],40*s,0,7);g.fill();g.stroke();
 if(cap){g.fillStyle=cap;g.beginPath();g.arc(head[0],head[1],40*s,Math.PI*1.05,Math.PI*1.95);g.closePath();g.fill();g.stroke();}
 g.fillStyle=OUT;const ex=head[0]+face*10*s;if(closed){g.lineWidth=5*s;g.beginPath();g.moveTo(ex-20*s,head[1]-2*s);g.lineTo(ex-8*s,head[1]-2*s);g.moveTo(ex+8*s,head[1]-2*s);g.lineTo(ex+20*s,head[1]-2*s);g.stroke();}else{g.beginPath();g.arc(ex-14*s,head[1]-4*s,5*s,0,7);g.arc(ex+14*s,head[1]-4*s,5*s,0,7);g.fill();}
 g.lineWidth=5*s;g.beginPath();if(mouth==='sad'){g.arc(ex,head[1]+24*s,12*s,Math.PI*1.15,Math.PI*1.85);}else if(mouth==='smile'){g.arc(ex,head[1]+8*s,16*s,.15*Math.PI,.85*Math.PI);}else{g.moveTo(ex-12*s,head[1]+16*s);g.lineTo(ex+12*s,head[1]+16*s);}g.stroke();
 g.restore();return {head,neck,hip,eL,eR};}
function heart(x,y,s,fill='#d94a5a',a=1){g.save();g.globalAlpha=a;g.translate(x,y);g.scale(s,s);g.beginPath();g.moveTo(0,30);g.bezierCurveTo(-70,-20,-40,-70,0,-30);g.bezierCurveTo(40,-70,70,-20,0,30);g.closePath();g.fillStyle=fill;g.fill();g.lineWidth=LW/s;g.strokeStyle=OUT;g.stroke();g.restore();}
function leaves(t,n,seed,col='#6aa84f',wind=1){const r=rnd(seed);for(let i=0;i<n;i++){const x0=r()*W,y0=r()*900+300,sp=40+r()*90,ph=r()*6;const x=(x0+t*sp*wind)%(W+100)-50,y=y0+Math.sin(t*2+ph)*50+t*20;g.save();g.translate(x,y%1300);g.rotate(t*3+ph);g.fillStyle=col;g.lineWidth=5;g.strokeStyle=OUT;g.beginPath();g.ellipse(0,0,16,8,0,0,7);g.fill();g.stroke();g.restore();}}
function stars(t,n,seed){const r=rnd(seed);g.fillStyle='#fff6c9';for(let i=0;i<n;i++){const x=r()*W,y=r()*700,tw=.5+.5*Math.sin(t*2+i);g.globalAlpha=.4+.6*tw;g.beginPath();g.arc(x,y,3+tw*3,0,7);g.fill();}g.globalAlpha=1;}
function crow(x,y,t,s=1){g.lineWidth=7*s;g.strokeStyle=OUT;g.beginPath();const f=Math.sin(t*9)*14*s;g.moveTo(x-30*s,y-f);g.quadraticCurveTo(x-12*s,y-10*s,x,y);g.quadraticCurveTo(x+12*s,y-10*s,x+30*s,y-f);g.stroke();}
function sunmoon(x,y,r,col,glow){const gr=g.createRadialGradient(x,y,r*.4,x,y,r*3);gr.addColorStop(0,glow);gr.addColorStop(1,'rgba(255,240,200,0)');g.fillStyle=gr;g.fillRect(0,0,W,1300);blobp(x,y,r,col);}
function vign(a=.35){const gr=g.createRadialGradient(540,960,500,540,960,1250);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,`rgba(20,8,20,${a})`);g.fillStyle=gr;g.fillRect(0,0,W,H);}
function camT(t,a,b,e=1){const k=sst(0,e,t/E_DUR);const z=lerp(a[2],b[2],k),cx=lerp(a[0],b[0],k),cy=lerp(a[1],b[1],k);g.setTransform(z,0,0,z,540-cx*z,960-cy*z);}
window.seek=async function(t){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);frame(t);g.setTransform(1,0,0,1,0,0);vign();};
"""
SC = {}
SC["A"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,860,1.12]);sky([[0,'#2a2a6a'],[.5,'#b0578a'],[1,'#f6b26a']]);stars(t,26,3);sunmoon(820,1040,70,'#ffd9a0','rgba(255,190,120,.7)');
 cloud(180+t*10,380,1.0,'#ffd6cf');cloud(640-t*8,520,.8,'#ffd6cf');crow(300+t*60,300+Math.sin(t)*20,t);crow(420+t*55,340,t+1,.8);crow(200+t*65,360,t+2,.7);
 ground('#a8774a','#6b4a2a');hut(60,1180,200,150,'#e7c38a','#b9833e');hut(800,1180,210,160,'#e7c38a','#b9833e');
 tree(440,1180,1.0,t*1.4);const ang=Math.sin(t*1.3)*.07;swing(440,720,300,ang);
 const k=sst(1.4,4.2,t);fig({x:lerp(-80,700,k),y:1180+Math.abs(Math.sin(t*6))*(k<1&&k>0?6:0)*-1,s:1.0,lean:.1,cap:'#d9473a',mouth:'sad',aL:2.7,aR:.4,lL:Math.sin(t*6)*.3*(k<1&&k>0),lR:-Math.sin(t*6)*.3*(k<1&&k>0),t,face:-.3});leaves(t,12,5,'#d9a441');}
"""
SC["B"] = r"""
function frame(t){camT(t,[500,880,1.08],[470,850,1.18]);sky([[0,'#5a3a8a'],[.55,'#e9809a'],[1,'#ffcf8a']]);sunmoon(860,1020,76,'#ffd9a0','rgba(255,190,120,.8)');cloud(120+t*9,400,1.0,'#ffd6cf');cloud(700-t*7,560,.8,'#ffd6cf');
 ground('#b4814f','#6f4c2c');hut(820,1180,200,150,'#e7c38a','#b9833e');tree(380,1180,1.0,t*1.4);
 const ang=Math.sin(t*2.1)*.5;const [bx,by]=swing(380,720,300,ang);
 fig({x:bx,y:by+18,s:.62,sit:true,lean:-.05,alpha:.55,scarf:'#f6d54a',t,mouth:'smile',aL:1.7,aR:-1.7,face:.6});
 const push=Math.sin(t*2.1);fig({x:640,y:1180,s:1.0,lean:.1,cap:'#d9473a',mouth:'smile',aL:lerp(2.2,1.6,(push+1)/2),aR:lerp(.9,1.5,(push+1)/2),t,face:-.5});
 for(let i=0;i<3;i++){const k=((t*.5+i/3)%1);g.globalAlpha=1-k;heart(560+i*30,640-k*180,.5+k*.3,'#f29bb0');g.globalAlpha=1;}
 const bt=sst(1.3,1.8,t);if(bt>0){g.save();g.globalAlpha=bt;g.fillStyle='#fff';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.ellipse(660,520,150,80,0,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(600,590);g.lineTo(560,650);g.lineTo(650,596);g.closePath();g.fill();g.stroke();for(let i=0;i<3;i++){g.beginPath();g.arc(600+i*60,520,12,0,7);g.fillStyle=OUT;g.fill();}g.restore();}
 leaves(t,10,6,'#d9a441');}
"""
SC["C"] = r"""
function frame(t){camT(t,[560,880,1.1],[500,860,1.2]);sky([[0,'#3a2f7a'],[.5,'#d46a8a'],[1,'#ffb36a']]);sunmoon(300,1060,80,'#ffb87a','rgba(255,150,100,.85)');cloud(500+t*10,380,1.0,'#ffc2cc');cloud(100-t*6,540,.8,'#ffc2cc');
 ground('#a8774a','#6b4a2a');tree(780,1180,1.0,t*3.2);swing(780,720,300,Math.sin(t*1.6)*.12);hut(40,1180,200,150,'#e7c38a','#b9833e');
 const w=Math.sin(t*3)*.5+.5;fig({x:470,y:1180,s:1.05,lean:.0+w*.12,cap:'#d9473a',mouth:'smile',closed:true,aL:2.0,aR:1.1,t,face:.3,scarf:'#6ad0c8'});
 fig({x:640,y:1180,s:1.0,lean:-.04,alpha:.5,scarf:'#f6d54a',mouth:'smile',aL:2.5,aR:.8,t,face:-.5});
 g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=7;g.lineCap='round';for(let i=0;i<9;i++){const y=520+i*80,x=((t*320+i*170)%1300)-100;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+60,y-24,x+130,y);g.stroke();}
 for(let i=0;i<4;i++){const k=((t*.45+i/4)%1);g.globalAlpha=(1-k)*.9;g.fillStyle='#fff';g.lineWidth=5;g.strokeStyle=OUT;g.beginPath();g.arc(520+k*60+i*8,940-k*120,14+k*18,0,7);g.fill();g.stroke();}g.globalAlpha=1;
 leaves(t,24,7,'#6aa84f',2.5);leaves(t,10,8,'#d9a441',2.2);}
"""
SC["D"] = r"""
function frame(t){const swell=sst(.2,1.2,t);camT(t,[540,900,1.0],[540,860,1.22]);sky([[0,'#1c1a4a'],[.55,'#8a4a8a'],[1,'#e9936a']]);stars(t,34,9);sunmoon(820,330,70,'#fff6d6','rgba(255,240,200,.7)');
 ground('#8a6240','#563a22');tree(540,1180,1.1,t*1.5);const ang=Math.sin(t*1.1)*.28;const [bx,by]=swing(540,700,320,ang,1.1);
 fig({x:250,y:1180,s:1.0,lean:.22,cap:'#d9473a',mouth:'sad',aL:2.9,aR:2.7,t,face:.9});
 const hy=860+Math.sin(t*3)*8+swell*40;g.strokeStyle=OUT;g.lineWidth=7;g.beginPath();g.moveTo(272,930);g.lineTo(272,hy-30);g.stroke();heart(272,hy+10,1.5,'#9a3a4a');
 blobp(272,hy+80,34,'#8a8a96',.8);g.lineWidth=5;g.beginPath();g.moveTo(256,hy+70);g.lineTo(272,hy+84);g.lineTo(290,hy+68);g.stroke();
 for(let i=0;i<5;i++){const k=((t*.35+i/5)%1);g.globalAlpha=(1-k)*swell;heart(300+Math.sin(i*2)*160+k*80,1040-k*500,.4+k*.4,'#f29bb0');g.globalAlpha=1;}
 g.globalAlpha=.25*swell;sunmoon(bx,by-40,60,'#ffe9a0','rgba(255,233,160,.9)');g.globalAlpha=1;leaves(t,14,10,'#d9a441',1.4);}
"""
SC["E"] = r"""
function frame(t){camT(t,[540,880,1.05],[640,860,1.2]);sky([[0,'#2a3a8a'],[.5,'#9a6ab0'],[1,'#ffc08a']]);sunmoon(760,980,60,'#ffd9a0','rgba(255,190,120,.7)');cloud(160+t*8,420,1.0,'#ffd6cf');cloud(660-t*6,560,.8,'#ffd6cf');
 g.fillStyle='#403a6a';[[600,150],[680,230],[760,180],[840,280],[920,200],[1000,260]].forEach(([x,h],i)=>{g.fillRect(x,1030-h,70,h);g.lineWidth=7;g.strokeStyle=OUT;g.strokeRect(x,1030-h,70,h);for(let j=0;j<5;j++){g.fillStyle=(i+j)%2?'#ffe9a0':'#554f85';g.fillRect(x+12+(j%2)*28,1030-h+20+Math.floor(j/2)*44,16,22);}g.fillStyle='#403a6a';});
 ground('#a8774a','#6b4a2a');g.fillStyle='#d9b27a';g.beginPath();g.moveTo(380,1920);g.lineTo(700,1920);g.lineTo(640,1180);g.lineTo(600,1180);g.closePath();g.fill();g.lineWidth=LW;g.strokeStyle=OUT;g.stroke();
 g.setLineDash([26,22]);g.strokeStyle='#fff6d0';g.lineWidth=8;g.beginPath();g.moveTo(540,1900);g.lineTo(620,1190);g.stroke();g.setLineDash([]);
 const k=sst(.4,5.0,t);const bx=lerp(560,640,k),by=lerp(1500,1195,k),bs=lerp(1.0,.2,k);g.save();g.translate(bx,by);g.scale(bs,bs);g.fillStyle='#e8c43c';g.lineWidth=LW/bs;g.strokeStyle=OUT;g.beginPath();g.rect(-110,-150,220,150);g.fill();g.stroke();g.fillStyle='#bfe0dc';for(let i=0;i<3;i++){g.fillRect(-92+i*62,-128,50,50);g.strokeRect(-92+i*62,-128,50,50);}blobp(-70,0,24,'#333');blobp(70,0,24,'#333');g.restore();
 for(let i=0;i<5;i++){const kk=((t*.9+i/5)%1);g.globalAlpha=(1-kk)*.8;blobp(bx-60*bs*(1+kk*2)-i*3,by-40*bs-kk*30,(14+kk*34)*bs,'#e3c692');g.globalAlpha=1;}
 fig({x:250,y:1180,s:1.0,lean:.18,cap:'#d9473a',mouth:'sad',aL:2.6,aR:.5,t,face:.9});const hx=250+10+36*0,hy=1180-235-40;
 const ex=Math.sin(t*.8)*8;g.fillStyle='#fff';g.lineWidth=7;g.strokeStyle=OUT;g.beginPath();g.ellipse(250+70,hy-110,90,50,0,0,7);g.fill();g.stroke();g.fillStyle=OUT;g.beginPath();g.arc(250+70+lerp(-24,30,k),hy-110,13,0,7);g.fill();
 leaves(t,8,11,'#d9a441');}
"""
SC["F"] = r"""
function frame(t){const dawn=sst(3.5,8,t);camT(t,[560,880,1.05],[540,850,1.16]);
 const top=[lerp(0x2a,0x7a,dawn),lerp(0x2a,0xc0,dawn),lerp(0x6a,0xf0,dawn)].map(Math.round),mid=[lerp(0xa0,0xff,dawn),lerp(0x60,0xb0,dawn),lerp(0x90,0x80,dawn)].map(Math.round);
 sky([[0,`rgb(${top})`],[.55,`rgb(${mid})`],[1,'#ffd9a0']]);if(dawn<.6){g.globalAlpha=1-dawn/.6;stars(t,26,12);g.globalAlpha=1;}sunmoon(540,lerp(1250,980,dawn),lerp(60,92,dawn),'#ffe3a0','rgba(255,220,150,.8)');
 cloud(120+t*6,420,1.0,'#ffe6e0');cloud(700-t*5,560,.8,'#ffe6e0');ground('#a8774a','#6b4a2a');hut(40,1180,200,150,'#e7c38a','#b9833e');hut(820,1180,200,160,'#e7c38a','#b9833e');
 tree(560,1180,1.1,t*1.6+dawn*2);const [bx,by]=swing(560,700,320,Math.sin(t*1.3)*(.25-.2*dawn),1.1);
 const k=sst(.3,5.5,t);const fx=lerp(1250,760,k);const walking=k>0&&k<1;fig({x:fx,y:1180,s:lerp(.55,1.0,k),lean:-.08,scarf:'#f6d54a',mouth:'smile',aL:2.6+Math.sin(t*6)*.3*walking,aR:.5-Math.sin(t*6)*.3*walking,lL:Math.sin(t*6)*.4*walking,lR:-Math.sin(t*6)*.4*walking,t,face:-.8,alpha:Math.min(1,.45+k)});
 const sit=sst(5.6,6.4,t);fig({x:lerp(340,bx-26,sit),y:lerp(1180,by+16,sit),s:lerp(1.0,.7,sit),sit:sit>.9,lean:.05,cap:'#d9473a',mouth:sit>.5?'smile':'sad',aL:2.6,aR:.5,t,face:.8});
 for(let i=0;i<4;i++){const kk=((t*.4+i/4)%1);g.globalAlpha=(1-kk)*dawn;heart(540+Math.sin(i*2.4)*160,860-kk*360,.45+kk*.4,'#f29bb0');g.globalAlpha=1;}
 leaves(t,12,13,'#d9a441',1.2);}
"""
TIMES = [("A", 0, 2 * BAR), ("B", 2 * BAR, 4 * BAR), ("C", 4 * BAR, 6 * BAR), ("D", 6 * BAR, 8 * BAR), ("E", 8 * BAR, 10 * BAR), ("F", 10 * BAR, TOT)]
# note: lines are on bars 2.. -> scene B = lines 0-1 (bars 2,3) ... F = lines 8-9 + tail
TIMES = [("A", 0, 2 * BAR), ("B", 2 * BAR, 4 * BAR), ("C", 4 * BAR, 6 * BAR), ("D", 6 * BAR, 8 * BAR), ("E", 8 * BAR, 10 * BAR), ("F", 10 * BAR, TOT)]
for n, (k, a, b) in enumerate(TIMES, 1):
    dur = b - a
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>nazm {k}</title></head><body><script>
window.DURATION={dur:.3f}; const E_DUR={dur:.3f};
{LIB}
{SC[k]}
window.seek(0);</script></body></html>"""
    open(f"{out}/nscene{n}.html", "w").write(html); print(n, k, round(a, 2), round(dur, 2))
