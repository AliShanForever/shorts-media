"""Dil Ki Dhun: Maa Ki Rasoi (village kitchen at dawn, mother + daughter home from the city). usage: dkd_rasoi_scenes.py song_vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dkd_common import *
vo, out, BAR, TOT, LIB = header()
LIBX = r"""
function tawa(x,y,w){g.fillStyle='#2a2a30';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.ellipse(x,y,w/2,22,0,0,7);g.fill();g.stroke();}
function rotiD(x,y,r,puff){const R=r*(1+puff*.12);g.fillStyle='#f0c27a';g.lineWidth=LW*.7;g.strokeStyle=OUT;g.beginPath();g.ellipse(x,y-puff*r*.25,R,R*(.42+puff*.35),0,0,7);g.fill();g.stroke();g.fillStyle='rgba(150,80,30,.5)';[[-.4,.1],[.2,-.1],[.5,.2],[-.1,.15]].forEach(([a,b])=>{g.beginPath();g.arc(x+a*R,y-puff*r*.25+b*R*.4,6,0,7);g.fill();});}
function chulha(x,y,t){g.fillStyle='#b87a4a';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(x-170,y);g.lineTo(x-130,y-190);g.lineTo(x+130,y-190);g.lineTo(x+170,y);g.closePath();g.fill();g.stroke();g.fillStyle='#2a1810';g.beginPath();g.ellipse(x,y-70,76,60,0,Math.PI,0);g.lineTo(x+76,y);g.lineTo(x-76,y);g.fill();flame(x,y-6,1.15,t);}
function thaali(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#d8d8e0';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.ellipse(0,0,190,54,0,0,7);g.fill();g.stroke();rotiD(-60,-6,64,0);[[90,-4,'#e8b030'],[135,12,'#b8402a']].forEach(([a,b,c])=>{g.fillStyle=c;g.beginPath();g.ellipse(a,b,40,17,0,0,7);g.fill();g.stroke();});g.restore();}
function bangles(x,y,t){for(let i=0;i<4;i++){g.strokeStyle=i%2?'#e3b53a':'#d8403a';g.lineWidth=10;g.beginPath();g.ellipse(x,y+i*15+Math.sin(t*8+i)*3,28,11,0,0,7);g.stroke();}}
function pots(){[[120,470,60],[250,540,48],[860,430,56],[980,520,44]].forEach(([x,y,r],i)=>{g.fillStyle=i%2?'#c9a23a':'#b8b8c0';g.lineWidth=7;g.strokeStyle=OUT;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(x,y-r);g.lineTo(x,y-r-90);g.stroke();});}
function suitcase(x,y){box2(x-55,y,110,80,'#3a7ab5',10);g.beginPath();g.moveTo(x-20,y);g.lineTo(x-20,y-16);g.lineTo(x+20,y-16);g.lineTo(x+20,y);g.stroke();}
function mom(x,t,o={}){return fig(Object.assign({x,y:1180,s:1.08,cap:'#9a9a9a',scarf:'#d8403a',mouth:'smile',t,face:-.3},o));}
function girl(x,t,o={}){return fig(Object.assign({x,y:1180,s:1.0,cap:'#2a1a14',scarf:'#3a7ab5',mouth:'smile',t,face:.3},o));}
"""
SC = {}
SC["A"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[540,900,1.0],[480,920,1.12]);sky([[0,'#2e2a5e'],[.45,'#c0607a'],[1,'#ffd9a0']]);sunmoon(780,lerp(1100,880,k),90,'#fff0c0','rgba(255,200,120,.9)');ground('#8a6a4a','#5a3a22');hut(260,1180,400,270,'#d9b48a','#b4602a');tree(900,1180,.8,t);
 for(let i=0;i<5;i++){const q=((t*.25+i/5)%1);g.globalAlpha=.6*(1-q);g.fillStyle='#f4f4f4';g.beginPath();g.arc(430+Math.sin(q*6+i)*30+q*80,820-q*340,26+q*40,0,7);g.fill();}g.globalAlpha=1;crow(180+t*40,420,t,1);crow(260+t*40,470,t+1,.8);
 const x=lerp(-140,720,sst(.2,E_DUR-.3,t));girl(x,t,{lL:Math.sin(t*6)*.4,lR:-Math.sin(t*6)*.4,aL:.4,aR:.2,bob:Math.abs(Math.sin(t*6))*5});suitcase(x+80,1010);}
"""
SC["B"] = r"""
function frame(t){camT(t,[540,880,1.0],[460,900,1.18]);room('#d8a566','#b0703c','#c58f50');win(720,320,260,330,'#ffd9a0','#ff9a6a');pots();chulha(330,1180,t);tawa(330,1010,250);rotiD(330,985,74,.5+.5*Math.sin(t*2));steam(330,980,t);glowAt(330,1100,300,'rgba(255,170,70,.45)');
 mom(640,t,{lean:-.1,aL:-1.25,aR:-1.05,bob:Math.sin(t*3)*3});bangles(520,1000+Math.sin(t*5)*10,t);}
"""
SC["C"] = r"""
function frame(t){camT(t,[540,880,1.0],[520,900,1.12]);sky([[0,'#3e3a6e'],[.5,'#d8806a'],[1,'#ffd9a0']]);ground('#8a6a4a','#5a3a22');g.fillStyle='#d9b48a';g.fillRect(430,360,700,820);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(430,360,700,820);
 g.fillStyle='#ffcf8a';g.fillRect(500,470,330,710);g.strokeRect(500,470,330,710);glowAt(660,900,420,'rgba(255,200,110,.6)');mom(690,t,{alpha:.95,aL:-.5,aR:.5,bob:Math.sin(t*2)*3});
 g.fillStyle='rgba(255,200,110,.35)';g.beginPath();g.moveTo(500,1180);g.lineTo(830,1180);g.lineTo(380,1500);g.lineTo(-100,1500);g.closePath();g.fill();
 const hs=Math.sin(t*2);girl(330,t,{lean:.04+hs*.02,aL:.3,aR:.2,face:.5,mouth:'sad'});suitcase(410,1010);if(t>1){heart(560,760-Math.sin(t*2)*10,.6,'#d94a5a',sst(1,2,t));}}
"""
SC["D"] = r"""
function frame(t){camT(t,[540,900,1.0],[580,920,1.14]);room('#d8a566','#b0703c','#c58f50');win(120,300,240,310,'#ffd9a0','#ff9a6a');chulha(830,1180,t);tawa(830,1000,240);rotiD(830,975,72,.5+.5*Math.sin(t*2.2));steam(830,970,t);glowAt(830,1100,300,'rgba(255,170,70,.45)');
 g.fillStyle='#8a5a2e';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.ellipse(520,1160,150,34,0,0,7);g.fill();g.stroke();rotiD(520,1138,92,0);const rp=Math.sin(t*4)*60;g.strokeStyle=OUT;g.lineWidth=22;g.lineCap='round';g.beginPath();g.moveTo(450+rp,1090);g.lineTo(600+rp,1090);g.stroke();g.strokeStyle='#e8c88a';g.lineWidth=12;g.beginPath();g.moveTo(450+rp,1090);g.lineTo(600+rp,1090);g.stroke();
 mom(380,t,{sit:true,y:1190,lean:.15,aL:1.2,aR:1.0});girl(690,t,{sit:true,y:1190,face:-.4,aL:-.8,aR:-.6});for(let i=0;i<4;i++){const q=((t*.3+i/4)%1);g.globalAlpha=Math.sin(q*3.14);heart(300+i*150,820-q*300,.5,'#d94a5a');g.globalAlpha=1;}}
"""
SC["E"] = r"""
function frame(t){camT(t,[540,940,1.0],[540,1060,1.2]);room('#d8a566','#b0703c','#c58f50');win(760,320,240,300,'#ffd9a0','#ff9a6a');pots();
 g.fillStyle='#8a5a2e';g.lineWidth=LW;g.strokeStyle=OUT;g.fillRect(180,1150,720,40);g.strokeRect(180,1150,720,40);
 const lift=sst(.3,2.2,t);thaali(lerp(700,470,lift),lerp(1090,1120,lift)-Math.sin(lift*3.14)*50,1.25,t);steam(470,1060,t);
 mom(820,t,{aL:-1.2,aR:-1.0,lean:-.08,bob:Math.sin(t*3)*3});girl(190,t,{sit:true,y:1190,face:.4,aL:1.2,aR:1.0});bangles(720,1000+Math.sin(t*4)*8,t);
 for(let i=0;i<3;i++){const q=((t*.35+i/3)%1);g.globalAlpha=Math.sin(q*3.14);heart(240+i*60,860-q*260,.45,'#f29bb0');g.globalAlpha=1;}}
"""
SC["F"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[540,900,1.12],[540,900,.92]);room('#d8a566','#b0703c','#c58f50');win(300,250,480,430,lerp('#ffb87a',0xff,0)?'#ffcf8a':'#ffcf8a','#ffe9b0');glowAt(540,500,600,'rgba(255,220,140,.55)');
 g.fillStyle='rgba(255,230,160,.25)';g.beginPath();g.moveTo(300,680);g.lineTo(780,680);g.lineTo(1000,1500);g.lineTo(80,1500);g.closePath();g.fill();
 mom(400,t,{sit:true,y:1200,lean:.05,aL:.8,aR:.6,face:.3});girl(660,t,{sit:true,y:1200,face:-.3,aL:.8,aR:.6});thaali(540,1250,1.4,t);steam(540,1210,t);
 for(let i=0;i<6;i++){const q=((t*.3+i/6)%1);g.globalAlpha=Math.sin(q*3.14);heart(260+((i*151)%560),900-q*520,.45+q*.3,'#d94a5a');g.globalAlpha=1;}}
"""
build(vo, out, BAR, TOT, LIB, LIBX, SC, "rs")
