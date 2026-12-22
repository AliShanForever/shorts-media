"""Dil Ki Dhun: Ek Cycle, Do Dost (two kids on a bicycle through mustard fields to school). usage: dkd_cycle_scenes.py song_vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dkd_common import *
vo, out, BAR, TOT, LIB = header()
LIBX = r"""
function wheel(cx,cy,r,ang,flat){g.save();g.translate(cx,cy+(flat?r*.18:0));g.scale(1,flat?.78:1);g.lineWidth=11;g.strokeStyle=OUT;g.beginPath();g.arc(0,0,r,0,7);g.stroke();g.lineWidth=3;for(let i=0;i<8;i++){const a=ang+i*Math.PI/4;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*r,Math.sin(a)*r);g.stroke();}g.fillStyle=OUT;g.beginPath();g.arc(0,0,9,0,7);g.fill();g.restore();}
function bicycle(x,y0,t,spin,flat){const r=95,rx=x-150,fx=x+150,cy=y0-r;wheel(rx,cy,r,spin,flat);wheel(fx,cy,r,spin,false);g.strokeStyle='#c0392b';g.lineWidth=12;g.lineCap='round';g.lineJoin='round';
 g.beginPath();g.moveTo(rx,cy);g.lineTo(x-20,y0-60);g.lineTo(x-50,y0-250);g.lineTo(rx,cy);g.moveTo(x-20,y0-60);g.lineTo(x+105,y0-250);g.lineTo(x-50,y0-250);g.moveTo(x+105,y0-250);g.lineTo(fx,cy);g.stroke();
 g.strokeStyle=OUT;g.lineWidth=9;g.beginPath();g.moveTo(x-90,y0-262);g.lineTo(x-10,y0-262);g.moveTo(x+105,y0-250);g.lineTo(x+95,y0-300);g.lineTo(x+145,y0-305);g.stroke();g.fillStyle='#e3b53a';g.beginPath();g.arc(x+150,y0-312,14,0,7);g.fill();g.stroke();const pa=spin*1.5;g.beginPath();g.moveTo(x-20+Math.cos(pa)*40,y0-60+Math.sin(pa)*40);g.lineTo(x-20-Math.cos(pa)*40,y0-60-Math.sin(pa)*40);g.stroke();
 g.fillStyle='#1a1210';g.fillRect(x-150,y0-215,90,12);}
function riders(x,y0,t,o={}){const s=.85;const b=fig({x:x-50,y:y0-140,s,sit:true,cap:'#2a1a14',scarf:'#2a7fc0',aL:1.25,aR:1.1,mouth:'smile',t,face:.5,bob:Math.sin(t*10)*3});
 const gx=x-135;const gr=fig({x:gx,y:y0-120,s:.8,sit:true,cap:'#2a1a14',scarf:'#e8507a',aL:(o.bell?2.7:.9),aR:.6,mouth:'smile',t,face:.3,bob:Math.sin(t*10+1)*3});
 if(o.bell){g.strokeStyle='#e3b53a';g.lineWidth=6;[1,2].forEach(i=>{g.beginPath();g.arc(x+150,y0-312,28+i*18+Math.sin(t*14)*5,-1.2,.2);g.stroke();});}}
function mustardBg(t,horizon=1000){sky([[0,'#7ab4e8'],[.6,'#d9ecf4'],[1,'#fff6d0']]);cloud(150,260,1.1,'#fff');cloud(700,360,.9,'#fff');g.fillStyle='#8fbf7a';g.beginPath();g.moveTo(-50,horizon);g.quadraticCurveTo(300,horizon-90,620,horizon-20);g.quadraticCurveTo(900,horizon-100,1150,horizon);g.lineTo(1150,horizon+60);g.lineTo(-50,horizon+60);g.fill();
 const gr=g.createLinearGradient(0,horizon,0,1920);gr.addColorStop(0,'#f2c230');gr.addColorStop(1,'#c9962a');g.fillStyle=gr;g.fillRect(-50,horizon+20,W+100,1920);const r=rnd(7);for(let i=0;i<150;i++){const y=horizon+30+Math.pow(r(),1.6)*800,x=r()*W;g.fillStyle=r()>.5?'#ffe05a':'#e8a81a';g.beginPath();g.arc(x+Math.sin(t*2+i)*4,y,5+(y-horizon)/60,0,7);g.fill();}}
function path(y0,y1){g.fillStyle='#c9a27a';g.beginPath();g.moveTo(-100,y1);g.lineTo(W+100,y1);g.lineTo(W+100,y1+0);g.lineTo(-100,y0);g.closePath();g.fill();g.fillStyle='#c9a27a';g.fillRect(-100,y0,W+200,y1-y0);g.strokeStyle=OUT;g.lineWidth=LW;g.beginPath();g.moveTo(-100,y0);g.lineTo(W+100,y0);g.stroke();}
function stalks(t,y,n,seed,s=1){const r=rnd(seed);for(let i=0;i<n;i++){const x=r()*W,h=(120+r()*90)*s;g.strokeStyle='#4f8a3a';g.lineWidth=7*s;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.sin(t*2+i)*14,y-h);g.stroke();g.fillStyle='#ffd835';g.beginPath();g.arc(x+Math.sin(t*2+i)*14,y-h,18*s,0,7);g.fill();}}
function birds(t,n){for(let i=0;i<n;i++)crow(100+((i*210+t*50)%1000),300+(i%3)*70,t+i,.8);}
"""
SC = {}
SC["A"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[540,900,1.0],[540,930,1.1]);mustardBg(t);const sx=lerp(-300,1300,k);g.fillStyle='#ffe9a0';g.beginPath();g.arc(840,360,70,0,7);g.fill();hut(80,1010,170,110,'#d9b48a','#b4602a');path(1150,1290);bicycle(sx,1290,t,t*7);riders(sx,1290,t);stalks(t,1920,40,3,1.5);birds(t,4);}
"""
SC["B"] = r"""
function frame(t){camT(t,[540,940,1.0],[540,980,1.08]);mustardBg(t,960);path(1230,1400);const sx=540+Math.sin(t*1.2)*60;bicycle(sx,1390,t,t*8);riders(sx,1390,t);stalks(t,1920,34,5,1.6);for(let i=0;i<5;i++){const q=((t*.4+i/5)%1);g.fillStyle='rgba(210,170,120,.5)';g.beginPath();g.arc(sx-250-q*200,1390-q*40,20+q*30,0,7);g.fill();}birds(t,3);}
"""
SC["C"] = r"""
function frame(t){camT(t,[480,1130,1.3],[500,1100,1.5]);mustardBg(t,940);path(1230,1400);const sx=540;bicycle(sx,1390,t,t*7);riders(sx,1390,t,{bell:true});for(let i=0;i<6;i++){const q=((t*.5+i/6)%1);g.globalAlpha=Math.sin(q*3.14);heart(330+i*70,1000-q*260,.4,'#f29bb0');g.globalAlpha=1;}
 g.globalAlpha=.8*(Math.sin(t*14)>0?1:.3);g.fillStyle=OUT;g.font='bold 54px sans-serif';g.fillText('ting!',sx+170,1010);g.globalAlpha=1;stalks(t,1500,18,8,1.4);}
"""
SC["D"] = r"""
function frame(t){camT(t,[540,940,1.0],[540,900,1.05]);sky([[0,'#7ab4e8'],[.6,'#d9ecf4'],[1,'#fff6d0']]);cloud(100,280,1.0);cloud(760,220,.8);g.fillStyle='#8fbf7a';g.fillRect(-50,1000,W+100,300);const gr=g.createLinearGradient(0,1130,0,1920);gr.addColorStop(0,'#3a8ab8');gr.addColorStop(1,'#1a5a88');g.fillStyle=gr;g.fillRect(-50,1130,W+100,800);
 g.strokeStyle='rgba(255,255,255,.45)';g.lineWidth=5;for(let i=0;i<12;i++){const x=((i*140+t*40)%1300)-100,y=1350+(i%5)*70;g.beginPath();g.moveTo(x,y);g.lineTo(x+70,y);g.stroke();}
 g.fillStyle='#d9b48a';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(-50,1140);g.quadraticCurveTo(540,900,1130,1140);g.lineTo(1130,1230);g.lineTo(-50,1230);g.closePath();g.fill();g.stroke();
 const k=sst(0,E_DUR,t),sx=lerp(100,980,k),sy=1140-Math.sin(k*3.14)*190+60;g.save();g.translate(sx,sy-1140+1140);g.rotate(Math.cos(k*3.14)*.33*-1);g.translate(-sx,-sy);bicycle(sx,sy,t,t*8);riders(sx,sy,t);g.restore();
 for(let i=0;i<5;i++){const q=((t*.3+i/5)%1);g.globalAlpha=Math.sin(q*3.14);heart(200+i*150,820-q*300,.5,'#d94a5a');g.globalAlpha=1;}birds(t,5);}
"""
SC["E"] = r"""
function frame(t){camT(t,[540,940,1.0],[540,980,1.06]);mustardBg(t,960);path(1230,1400);const h=E_DUR*.45;
 if(t<h){const sx=520;bicycle(sx,1390,t,0,true);g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=6;for(let i=0;i<4;i++){const q=((t*.8+i/4)%1);g.globalAlpha=1-q;g.beginPath();g.moveTo(sx-150+i*8,1390-q*80);g.lineTo(sx-170+i*8,1390-q*110);g.stroke();}g.globalAlpha=1;
  fig({x:sx-300,y:1390,s:.85,cap:'#2a1a14',scarf:'#2a7fc0',aL:.8,aR:1.1,lean:.1,mouth:'sad',t,face:.6});fig({x:sx+280,y:1390,s:.8,cap:'#2a1a14',scarf:'#e8507a',aL:2.7,aR:.4,mouth:'smile',t,face:-.4,bob:Math.abs(Math.sin(t*9))*8});g.fillStyle=OUT;g.font='bold 54px sans-serif';g.fillText('pssss...',sx-260,1130);}
 else{const k=(t-h)/(E_DUR-h),sx=lerp(300,900,k);bicycle(sx,1390,t,t*3,true);const sw=Math.sin(t*5)*.35;fig({x:sx-330,y:1390,s:.85,cap:'#2a1a14',scarf:'#2a7fc0',aL:1.2,aR:1.0,lL:sw,lR:-sw,mouth:'smile',t,face:.6});fig({x:sx+330,y:1390,s:.8,cap:'#2a1a14',scarf:'#e8507a',aL:.5,aR:-.2,lL:-sw,lR:sw,mouth:'smile',t,face:-.4});for(let i=0;i<4;i++){const q=((t*.4+i/4)%1);g.globalAlpha=Math.sin(q*3.14);heart(sx-120+i*80,1000-q*220,.4,'#f29bb0');g.globalAlpha=1;}}
 stalks(t,1920,30,9,1.5);}
"""
SC["F"] = r"""
function frame(t){const k=sst(0,E_DUR*.8,t);camT(t,[540,930,1.12],[540,900,.95]);sky([[0,'#7ab4e8'],[.55,'#ffe0b0'],[1,'#fff0d0']]);ground('#c9a27a','#8a6a4a');
 g.fillStyle='#d98a5a';g.lineWidth=LW;g.strokeStyle=OUT;g.fillRect(480,720,520,460);g.strokeRect(480,720,520,460);g.fillStyle='#b4602a';g.beginPath();g.moveTo(450,720);g.lineTo(740,590);g.lineTo(1030,720);g.closePath();g.fill();g.stroke();g.fillStyle='#fff6d0';g.fillRect(560,800,100,120);g.fillRect(820,800,100,120);g.strokeRect(560,800,100,120);g.strokeRect(820,800,100,120);g.fillStyle='#2a7fc0';g.fillRect(660,640,160,60);g.strokeRect(660,640,160,60);
 g.fillStyle='#3b2416';g.fillRect(40,820,40,360);g.fillRect(360,820,40,360);g.fillRect(40,800,360,40);const bx=210,by=900+Math.sin(t*20)*(t<3?6:1);g.fillStyle='#e3b53a';g.beginPath();g.arc(bx,by+40,34,0,7);g.fill();g.stroke();
 const sx=lerp(-200,300,k);bicycle(sx,1290,t,t*2.5*(1-k));fig({x:sx-70,y:1290,s:.9,cap:'#2a1a14',scarf:'#2a7fc0',aL:2.7,aR:.5,mouth:'smile',t,face:.4});fig({x:sx+130,y:1290,s:.85,cap:'#2a1a14',scarf:'#e8507a',aL:2.6,aR:.5,mouth:'smile',t,face:-.2});
 for(let i=0;i<6;i++){const q=((t*.3+i/6)%1);g.globalAlpha=Math.sin(q*3.14);heart(200+((i*131)%700),1000-q*520,.45+q*.3,'#d94a5a');g.globalAlpha=1;}g.strokeStyle='#e3b53a';g.lineWidth=6;[1,2,3].forEach(i=>{g.beginPath();g.arc(bx,by+40,50+i*20+Math.sin(t*14)*4,-.6,.6);g.stroke();});}
"""
build(vo, out, BAR, TOT, LIB, LIBX, SC, "cy")
