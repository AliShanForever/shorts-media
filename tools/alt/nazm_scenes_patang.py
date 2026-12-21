"""(patang) Dil Ki Dhun director scenes (Canvas 2D, stick-figure look): 'Neem Ka Jhoola'. usage: nazm_scenes.py song_vo.json outdir"""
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
function camT(t,a,b,e=1){const k=sst(0,e,t/E_DUR);const z=lerp(a[2],b[2],k),cx=lerp(a[0],b[0],k),cy=lerp(a[1],b[1],k);g.setTransform(z,0,0,z,540-cx*z,960-cy*z);g.fillStyle='#4a3a8a';g.fillRect(-1500,-2000,4200,2000);}
window.seek=async function(t){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);frame(t);g.setTransform(1,0,0,1,0,0);vign();};
"""

LIB += r"""
function kite(x,y,s,rot,c1,c2,t,tail=7){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);
 g.beginPath();g.moveTo(0,-110);g.lineTo(70,-10);g.lineTo(0,130);g.lineTo(-70,-10);g.closePath();g.fillStyle=c1;g.fill();
 g.beginPath();g.moveTo(0,-110);g.lineTo(70,-10);g.lineTo(0,130);g.closePath();g.fillStyle=c2;g.fill();
 g.lineWidth=7/s*.9;g.strokeStyle=OUT;g.lineJoin='round';g.beginPath();g.moveTo(0,-110);g.lineTo(70,-10);g.lineTo(0,130);g.lineTo(-70,-10);g.closePath();g.stroke();
 g.lineWidth=4/s;g.beginPath();g.moveTo(0,-110);g.lineTo(0,130);g.moveTo(-70,-10);g.lineTo(70,-10);g.stroke();
 g.lineWidth=5/s;g.beginPath();g.moveTo(0,130);for(let i=1;i<=tail;i++)g.lineTo(Math.sin(t*5+i*.9)*20*(.3+i/tail),130+i*30);g.stroke();
 for(let i=1;i<=tail;i+=2){const bx=Math.sin(t*5+i*.9)*20*(.3+i/tail),by=130+i*30;g.fillStyle=i%4==1?c2:c1;g.beginPath();g.ellipse(bx,by,16,9,Math.sin(t*3+i),0,7);g.fill();g.lineWidth=3/s;g.stroke();}
 g.restore();}
function strg(x0,y0,x1,y1,sag){g.save();g.strokeStyle='#4a3a30';g.lineWidth=3.5;g.lineCap='round';g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo((x0+x1)/2,(y0+y1)/2+sag,x1,y1);g.stroke();g.restore();}
function roofs(t,wall='#d7b48a'){[[-60,230,1010],[250,250,980],[560,240,1020],[860,260,990]].forEach(([x,w,y],i)=>{g.fillStyle=wall;g.fillRect(x,y,w,260);g.lineWidth=7;g.strokeStyle=OUT;g.strokeRect(x,y,w,260);g.fillStyle=i%2?'#ffe9a0':'#7a6a8a';g.fillRect(x+40,y+60,44,60);g.fillRect(x+w-90,y+60,44,60);});
 ground('#c9a27a','#8a6a4a');g.fillStyle='#e6c299';g.fillRect(-20,1085,W+40,100);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(-20,1085,W+40,100);g.lineWidth=4;for(let i=0;i<12;i++){g.beginPath();g.moveTo(i*100+(i%2)*30,1085);g.lineTo(i*100+(i%2)*30,1185);g.stroke();}g.beginPath();g.moveTo(-20,1135);g.lineTo(W+20,1135);g.stroke();}
function farkites(t){[[140,520,.32,.3,'#e9b43a','#d9473a'],[420,330,.26,-.2,'#3a8ad9','#f6d54a'],[930,560,.3,.15,'#4fb06a','#f29bb0'],[760,300,.22,-.35,'#d9473a','#fff']].forEach(([x,y,s,r,a,b],i)=>kite(x+Math.sin(t*.8+i)*14,y+Math.sin(t*1.1+i*2)*10,s,r+Math.sin(t+i)*.08,a,b,t+i,5));}
function bubble(x,y,w,h,txt,col='#222'){g.fillStyle='#fff';g.lineWidth=7;g.strokeStyle=OUT;g.beginPath();g.ellipse(x,y,w,h,0,0,7);g.fill();g.stroke();g.fillStyle=col;g.font='bold 90px sans-serif';g.textAlign='center';g.fillText(txt,x,y+30);}
const GIRL={s:1.0,scarf:'#e8607a'};
"""
SC = {}
SC["A"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,850,1.1]);sky([[0,'#3a2a6a'],[.5,'#d0608a'],[1,'#ffb36a']]);sunmoon(260,1020,80,'#ffd9a0','rgba(255,190,120,.8)');cloud(180+t*10,380,1.0,'#ffd0c8');cloud(700-t*8,520,.8,'#ffd0c8');
 farkites(t);crow(300+t*60,260+Math.sin(t)*20,t,.8);roofs(t);
 const k=sst(.6,4,t);const r=fig({x:lerp(-100,420,k),y:1180,s:1,lean:.08,scarf:'#e8607a',mouth:'smile',aL:2.6,aR:2.4,lL:Math.sin(t*6)*.3*(k<1),lR:-Math.sin(t*6)*.3*(k<1),t,face:.5});
 const kx=lerp(380,520,k),ky=lerp(1000,820,k);kite(kx,ky,.9,Math.sin(t*2)*.12,'#d9473a','#f6c23a',t);strg(r.eR[0],r.eR[1],kx,ky+40,60);
 leaves(t,8,5,'#d9a441');}
"""
SC["B"] = r"""
function frame(t){camT(t,[540,860,1.0],[500,780,1.12]);sky([[0,'#4a3a8a'],[.55,'#e9809a'],[1,'#ffcf8a']]);sunmoon(860,1010,76,'#ffd9a0','rgba(255,190,120,.8)');cloud(120+t*9,400,1.0,'#ffd6cf');cloud(700-t*7,560,.8,'#ffd6cf');
 farkites(t);roofs(t);const k=sst(0,5.2,t);const kx=lerp(560,700,k),ky=lerp(900,430,k);
 const r=fig({x:330,y:1180,s:1,lean:.12,scarf:'#e8607a',mouth:'smile',aL:2.7,aR:2.35,t,face:.6});
 kite(kx,ky,1.0,Math.sin(t*2)*.15,'#d9473a','#f6c23a',t);strg(r.eR[0],r.eR[1],kx,ky+40,80);
 fig({x:930,y:1180,s:.8,cap:'#2f7fd0',mouth:'smile',aL:2.6+Math.sin(t*5)*.3,aR:.5,t,face:-.6});
 for(let i=0;i<3;i++){const q=((t*.5+i/3)%1);g.globalAlpha=(1-q)*sst(2,3,t);heart(560+i*40,700-q*200,.5+q*.3,'#f29bb0');g.globalAlpha=1;}leaves(t,10,6,'#d9a441');}
"""
SC["C"] = r"""
function frame(t){camT(t,[560,820,1.05],[520,780,1.18]);sky([[0,'#3a2f7a'],[.5,'#d46a8a'],[1,'#ffb36a']]);sunmoon(300,1050,80,'#ffb87a','rgba(255,150,100,.85)');farkites(t);roofs(t);
 const sw=Math.sin(t*1.8);const kx=700+sw*40,ky=470+Math.sin(t*1.3)*30;
 const r=fig({x:330,y:1180,s:1,lean:.1+.05*sw,scarf:'#e8607a',mouth:t<3?'smile':'smile',aL:2.7,aR:2.35,t,face:.6});
 kite(kx,ky,1.0,sw*.2,'#d9473a','#f6c23a',t);strg(r.eR[0],r.eR[1],kx,ky+40,70);
 g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=7;g.lineCap='round';for(let i=0;i<9;i++){const y=300+i*85,x=((t*340+i*170)%1300)-100;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+60,y-24,x+130,y);g.stroke();}
 if(t<3){bubble(310,560,110,80,'?');g.fillStyle='#fff';g.strokeStyle=OUT;g.beginPath();g.moveTo(400,620);g.lineTo(520,520);g.lineTo(440,600);g.fill();}
 if(t>3){const a=sst(3,3.5,t);g.save();g.globalAlpha=a;g.fillStyle='#fff';g.lineWidth=7;g.strokeStyle=OUT;g.beginPath();g.ellipse(250,760,120,80,0,0,7);g.fill();g.stroke();g.restore();heart(250,760,1.0,'#d94a5a',a);}
 leaves(t,22,7,'#6aa84f',2.5);}
"""
SC["D"] = r"""
function frame(t){const sw=sst(.2,1.5,t);camT(t,[560,760,1.0],[580,700,1.28]);sky([[0,'#5a2f7a'],[.5,'#f08aa0'],[1,'#ffd08a']]);stars(t,20,9);sunmoon(540,1080,90,'#fff0c0','rgba(255,220,150,.9)');
 farkites(t);roofs(t);const kx=640+Math.sin(t*1.4)*30,ky=420+Math.sin(t*1.1)*20;
 g.globalAlpha=.35*sw;heart(kx,ky,6,'#ff8aa8');g.globalAlpha=1;
 const r=fig({x:330,y:1180,s:1,lean:.12,scarf:'#e8607a',mouth:'smile',aL:2.8,aR:2.4,t,face:.6});
 const r2=fig({x:520,y:1180,s:1,lean:.08,cap:'#2f7fd0',mouth:'smile',aL:2.5,aR:2.2,t,face:.4});
 kite(kx,ky,1.3,Math.sin(t*1.4)*.12,'#d9473a','#f6c23a',t,9);strg(r.eR[0],r.eR[1],kx,ky+60,60);strg(r2.eR[0],r2.eR[1],kx+8,ky+60,50);
 heart(kx,ky-5,.8+Math.sin(t*4)*.06,'#fff0f0');
 for(let i=0;i<8;i++){const q=((t*.4+i/8)%1);g.globalAlpha=(1-q)*sw;heart(200+((i*137)%700)+Math.sin(t+i)*20,1000-q*700,.4+q*.4,'#f29bb0');g.globalAlpha=1;}leaves(t,10,10,'#d9a441',1.4);}
"""
SC["E"] = r"""
function frame(t){camT(t,[540,820,1.05],[600,860,1.1]);sky([[0,'#3a3a8a'],[.5,'#c06a9a'],[1,'#ffb88a']]);sunmoon(240,1050,70,'#ffd9a0','rgba(255,190,120,.7)');farkites(t);roofs(t);
 const cut=2.1;const a=sst(.2,cut,t);const cx=lerp(120,700,a),cy=lerp(260,520,a);
 let kx,ky,kr;if(t<cut){kx=700+Math.sin(t*2)*20;ky=500;kr=Math.sin(t*2)*.1;}else{const u=t-cut;kx=700+u*70+Math.sin(u*3)*60;ky=500+u*u*30+u*90;kr=Math.sin(u*3)*.7;}
 const hand=fig({x:330,y:1180,s:1,lean:t<cut?.1:-.1,scarf:'#e8607a',mouth:t<4.0?'sad':'smile',aL:2.7,aR:t<cut?2.35:2.0,t,face:.6});
 if(t<cut)strg(hand.eR[0],hand.eR[1],kx,ky+40,70);else{const u=t-cut;strg(hand.eR[0],hand.eR[1],hand.eR[0]+120,hand.eR[1]-40+u*60,160);}
 kite(kx,ky,1.0,kr,'#d9473a','#f6c23a',t);
 kite(cx+(t>cut?(t-cut)*180:0),cy-(t>cut?(t-cut)*60:0),.9,-.5,'#2f7fd0','#ffffff',t);if(t<cut)strg(cx,cy+60,cx-300,cy+700,-80);
 if(t>cut&&t<cut+.5){g.strokeStyle='#fff';g.lineWidth=8;const q=(t-cut)/.5;for(let i=0;i<6;i++){const an=i*1.05;g.beginPath();g.moveTo(700+Math.cos(an)*30*q,500+Math.sin(an)*30*q);g.lineTo(700+Math.cos(an)*(60+50*q),500+Math.sin(an)*(60+50*q));g.stroke();}}
 const bt=sst(3.1,3.5,t);if(bt>0){const b=fig({x:lerp(1250,880,bt),y:1180,s:.9,cap:'#2f7fd0',mouth:'smile',aL:2.6+Math.sin(t*9)*.3,aR:.4+Math.sin(t*9)*.2,bob:-Math.abs(Math.sin(t*9))*10,t,face:-.6});}
 leaves(t,10,11,'#d9a441');}
"""
SC["F"] = r"""
function frame(t){const dn=sst(0,9,t);camT(t,[560,860,1.0],[540,860,1.14]);
 sky([[0,`rgb(${Math.round(lerp(0x5a,0x1c,dn))},${Math.round(lerp(0x3a,0x1a,dn))},${Math.round(lerp(0x8a,0x4a,dn))})`],[.55,`rgb(${Math.round(lerp(0xe0,0x8a,dn))},${Math.round(lerp(0x7a,0x4a,dn))},${Math.round(lerp(0x9a,0x8a,dn))})`],[1,'#ffb88a']]);
 stars(t,30,12);sunmoon(820,360,64,'#fff6d6','rgba(255,240,200,'+(.2+.6*dn)+')');farkites(t);roofs(t);
 const k=sst(.8,5,t);const bx=lerp(880,470,k);
 const g1=fig({x:330,y:1180,s:1,lean:.05,scarf:'#e8607a',mouth:'smile',aL:2.6,aR:.6,t,face:.6});
 const b=fig({x:bx,y:1180,s:1,cap:'#2f7fd0',mouth:'smile',aL:2.7,aR:.5,lL:Math.sin(t*6)*.3*(k<1&&k>0),lR:-Math.sin(t*6)*.3*(k<1&&k>0),t,face:-.6});
 const fl=sst(5,6.2,t);const kx=lerp(b.eL[0],g1.eR[0]+60,fl),ky=lerp(b.eL[1]-30,g1.eR[1]-110,fl);
 const lying=t<.8;if(lying)kite(880,1130,.8,1.2,'#d9473a','#f6c23a',t,5);else kite(kx,ky,.8,lerp(.4,-.2,fl)+Math.sin(t*2)*.05,'#d9473a','#f6c23a',t,5);
 strg(g1.eR[0],g1.eR[1],kx,ky+30,40);
 for(let i=0;i<7;i++){const q=((t*.3+i/7)%1);g.globalAlpha=(1-q)*sst(3,5,t);heart(300+((i*151)%500)+Math.sin(t+i)*20,900-q*600,.45+q*.4,'#f29bb0');g.globalAlpha=1;}leaves(t,8,13,'#d9a441',1.2);}
"""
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
