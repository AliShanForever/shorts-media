"""Dil Ki Dhun: Mitti Ki Khushboo (father returns to the village). usage: dkd_mitti_scenes.py song_vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dkd_common import *
vo, out, BAR, TOT, LIB = header()
LIBX = r"""
function dusk2(){sky([[0,'#2a2250'],[.45,'#c0506a'],[1,'#ffb060']]);}
function road(){g.fillStyle='#8a6a4a';g.fillRect(-200,1180,W+400,800);const gr=g.createLinearGradient(0,1180,0,1920);gr.addColorStop(0,'#b88a58');gr.addColorStop(1,'#6a4a30');g.fillStyle=gr;g.fillRect(-200,1180,W+400,800);g.strokeStyle=OUT;g.lineWidth=LW;g.beginPath();g.moveTo(-200,1182);g.lineTo(W+200,1182);g.stroke();g.fillStyle='rgba(60,36,16,.35)';for(let i=0;i<10;i++){g.beginPath();g.ellipse(80+i*110,1300+(i%3)*90,50,12,0,0,7);g.fill();}}
function bus(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.lineWidth=9;g.strokeStyle=OUT;g.fillStyle='#e8503a';g.beginPath();g.roundRect(-260,-250,520,230,28);g.fill();g.stroke();g.fillStyle='#fff3d0';for(let i=0;i<4;i++){g.fillRect(-230+i*105,-215,80,70);g.strokeRect(-230+i*105,-215,80,70);}g.fillStyle='#f2c230';g.fillRect(-260,-120,520,24);g.fillStyle='#222';[-150,150].forEach(w=>{g.beginPath();g.arc(w,-14+Math.sin(t*20)*2,46,0,7);g.fill();g.stroke();g.fillStyle='#aaa';g.beginPath();g.arc(w,-14,18,0,7);g.fill();g.fillStyle='#222';});g.restore();}
function suitcase2(x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.lineWidth=9;g.strokeStyle=OUT;g.fillStyle='#6a4a8a';g.beginPath();g.roundRect(-70,-90,140,90,14);g.fill();g.stroke();g.beginPath();g.moveTo(-26,-90);g.lineTo(-26,-112);g.lineTo(26,-112);g.lineTo(26,-90);g.stroke();g.fillStyle='#e0b020';g.fillRect(-50,-70,12,50);g.fillRect(38,-70,12,50);g.restore();}
function well(x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.lineWidth=9;g.strokeStyle=OUT;g.fillStyle='#a8a090';g.beginPath();g.ellipse(0,-60,110,36,0,0,7);g.fill();g.stroke();g.fillStyle='#8a8272';g.fillRect(-110,-60,220,70);g.strokeRect(-110,-60,220,70);g.fillStyle='#2a3a4a';g.beginPath();g.ellipse(0,-60,86,24,0,0,7);g.fill();g.fillStyle='#6b4423';g.fillRect(-100,-250,16,190);g.fillRect(84,-250,16,190);g.fillRect(-110,-262,220,18);g.strokeRect(-110,-262,220,18);g.restore();}
function mudhouse(x,y,w,h,open,t){g.fillStyle='#c8905a';g.lineWidth=LW;g.strokeStyle=OUT;g.fillRect(x,y-h,w,h);g.strokeRect(x,y-h,w,h);g.fillStyle='#8a5a30';g.beginPath();g.moveTo(x-30,y-h);g.lineTo(x+w/2,y-h-w*.38);g.lineTo(x+w+30,y-h);g.closePath();g.fill();g.stroke();g.fillStyle='#2a1a10';g.fillRect(x+w*.36,y-h*.62,w*.28,h*.62);if(open>0){glowAt(x+w*.5,y-h*.3,260*open,'rgba(255,200,110,.9)');g.fillStyle='rgba(255,215,130,'+open+')';g.fillRect(x+w*.36,y-h*.62,w*.28,h*.62);}g.strokeRect(x+w*.36,y-h*.62,w*.28,h*.62);g.fillStyle='#d8c8a0';for(let i=0;i<6;i++){g.beginPath();g.arc(x+30+i*(w-60)/5,y-h+14,9,0,7);g.fill();}}
function chimney(x,y,t){g.strokeStyle='rgba(235,235,235,.6)';g.lineWidth=12;g.lineCap='round';for(let i=0;i<3;i++){const k=(t*.3+i/3)%1;g.globalAlpha=Math.sin(k*3.14)*.8;g.beginPath();g.moveTo(x+Math.sin(k*5+i)*16,y-k*200);g.quadraticCurveTo(x+30+Math.sin(k*4)*20,y-k*200-40,x+Math.sin(k*5+1)*26,y-k*200-90);g.stroke();}g.globalAlpha=1;}
"""
SC = {}
SC["A"] = r"""
function frame(t){const k=sst(0,E_DUR*.8,t);camT(t,[540,900,1.0],[540,870,1.1]);dusk2();sunmoon(780,980,90,'#ffd9a0','rgba(255,180,100,.8)');cloud(200+t*8,420,1.0,'#ffc8a0');road();
 bus(lerp(1500,520,sst(0,2.4,t)),1210,.9,t);dots(t,16,3,'rgba(220,180,130,.6)',1050,1250,1.5);
 const f=sst(2.2,3.6,t);if(f>0)fig({x:lerp(560,330,f),y:1220,s:1.0,lean:.1,cap:'#3a5a8a',mouth:'flat',aL:.4,aR:.3,lL:Math.sin(t*6)*.25,lR:-Math.sin(t*6)*.25,t,face:-.6});}
"""
SC["B"] = r"""
function frame(t){const k=sst(.4,2.6,t);camT(t,[540,1000,1.05],[540,1060,1.25]);dusk2();sunmoon(800,990,90,'#ffd9a0','rgba(255,180,100,.8)');road();tree(140,1190,.9,Math.sin(t)*.05,'#4f7a3a','#6a9a4a');
 suitcase2(340,1240,1.0);fig({x:560,y:1240,s:1.05,lean:lerp(.05,.45,k),cap:'#3a5a8a',mouth:'sad',aL:.5,aR:lerp(.4,1.4,k),lL:.05,lR:-.05,t,face:-.4,bob:0});
 for(let i=0;i<8;i++){const q=((t*.4+i/8)%1);g.globalAlpha=(1-q)*.8*k;g.fillStyle='#d8b078';g.beginPath();g.arc(640+i*14+q*40,1250-q*80,5+q*6,0,7);g.fill();g.globalAlpha=1;}}
"""
SC["C"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[520,980,1.0],[760,960,1.12]);dusk2();sunmoon(900,1000,90,'#ffd9a0','rgba(255,180,100,.8)');road();tree(760,1190,1.3,Math.sin(t)*.04,'#4f7a3a','#6a9a4a');well(300,1240,1.0);
 leaves(t,8,9,'#6a9a4a',.5);const x=lerp(80,700,k);fig({x:x,y:1250,s:1.0,lean:.15,cap:'#3a5a8a',mouth:'sad',aL:.5,aR:.4,lL:Math.sin(t*5)*.3,lR:-Math.sin(t*5)*.3,t,face:.6,bob:Math.abs(Math.sin(t*5))*5});suitcase2(x+80,1255,.7);
 g.fillStyle='rgba(30,16,40,.28)';g.beginPath();g.ellipse(x+20,1262,120,16,0,0,7);g.fill();}
"""
SC["D"] = r"""
function frame(t){const o=sst(2.2,3.6,t);camT(t,[600,960,1.0],[640,940,1.2]);dusk2();road();mudhouse(520,1190,420,300,o,t);chimney(900,880,t);tree(160,1190,1.1,Math.sin(t)*.04,'#4f7a3a','#6a9a4a');
 fig({x:lerp(180,380,sst(0,2,t)),y:1260,s:1.0,lean:.1,cap:'#3a5a8a',mouth:'smile',aL:.5,aR:.3,lL:Math.sin(t*5)*.25*(t<2),lR:-Math.sin(t*5)*.25*(t<2),t,face:.7});
 if(o>0)fig({x:700,y:1190,s:.5,mouth:'smile',aL:2.7,aR:2.7,t,face:-.5,alpha:o,cap:'#e8607a'});}
"""
SC["E"] = r"""
function frame(t){const k=sst(.4,2.6,t);camT(t,[620,960,1.05],[600,930,1.2]);dusk2();road();mudhouse(560,1190,420,300,1,t);chimney(940,880,t);
 const x=lerp(760,480,k);fig({x:x,y:1250,s:.55,mouth:'smile',aL:2.8,aR:2.8,lL:Math.sin(t*14)*.5*(k<1),lR:-Math.sin(t*14)*.5*(k<1),t,face:-.6,cap:'#e8607a'});
 fig({x:380,y:1250,s:1.05,lean:.05,cap:'#3a5a8a',mouth:'smile',aL:lerp(.5,2.2,k),aR:lerp(.3,2.0,k),t,face:.7});suitcase2(180,1260,.7);
 for(let i=0;i<7;i++){const q=((t*.25+i/7)%1);g.globalAlpha=Math.sin(q*3.14)*.9;heart(330+((i*97)%360),1000-q*400,.4+q*.2,'#ff8aa8');g.globalAlpha=1;}}
"""
SC["F"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[600,920,1.0],[560,860,.92]);sky([[0,'#0e1038'],[.5,'#3a2a6a'],[1,'#c0506a']]);stars(t,70,4);road();mudhouse(520,1190,420,300,1,t);chimney(900,880,t);suitcase2(240,1270,.8);
 fig({x:430,y:1250,s:.9,lean:.02,cap:'#3a5a8a',mouth:'smile',aL:2.4,aR:1.9,t,face:.6});fig({x:540,y:1250,s:.5,mouth:'smile',aL:2.8,aR:.9,t,face:-.6,cap:'#e8607a'});
 glowAt(720,990,320,'rgba(255,200,110,.6)');g.fillStyle='rgba(8,8,30,'+(.55*sst(E_DUR-1.2,E_DUR,t))+')';g.fillRect(-300,-300,2000,2600);}
"""
build(vo, out, BAR, TOT, LIB, LIBX, SC, "dm")
