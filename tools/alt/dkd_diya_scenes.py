"""Dil Ki Dhun: Raah Dekhta Hai Diya (old lighthouse keeper waits for a boat). usage: dkd_diya_scenes.py song_vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dkd_common import *
vo, out, BAR, TOT, LIB = header()
LIBX = r"""
function sea(y,t,c1,c2,amp=14){const gr=g.createLinearGradient(0,y,0,1920);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fillRect(-200,y,W+400,1920-y);g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=6;g.lineCap='round';for(let r=0;r<9;r++){const yy=y+40+r*r*9;for(let i=0;i<6;i++){const x=((i*260+r*90+t*(30+r*6))%1400)-150;g.beginPath();g.moveTo(x,yy+Math.sin(t*2+i+r)*amp*.4);g.quadraticCurveTo(x+60,yy-amp*(.5+r*.05)+Math.sin(t*2+i)*4,x+130,yy);g.stroke();}}}
function rocks(x,y,w){g.fillStyle='#5a5560';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(x-w,y+60);g.lineTo(x-w*.7,y-30);g.lineTo(x-w*.3,y-70);g.lineTo(x+w*.4,y-50);g.lineTo(x+w*.8,y-10);g.lineTo(x+w,y+60);g.closePath();g.fill();g.stroke();}
function lighthouse(x,y,s,t,on,ang){ // y = base
 g.lineWidth=LW;g.strokeStyle=OUT;const h=700*s,wb=130*s,wt=84*s;for(let i=0;i<5;i++){const y0=y-h*i/5,y1=y-h*(i+1)/5,w0=lerp(wb,wt,i/5),w1=lerp(wb,wt,(i+1)/5);g.fillStyle=i%2?'#f4f0e8':'#c0392b';g.beginPath();g.moveTo(x-w0,y0);g.lineTo(x-w1,y1);g.lineTo(x+w1,y1);g.lineTo(x+w0,y0);g.closePath();g.fill();g.stroke();}
 const ty=y-h; g.fillStyle='#2a2a30';g.fillRect(x-wt-14*s,ty-14*s,2*wt+28*s,16*s);g.strokeRect(x-wt-14*s,ty-14*s,2*wt+28*s,16*s);
 g.fillStyle=on?'#ffe9a0':'#8aa0b8';g.fillRect(x-wt*.7,ty-110*s,wt*1.4,98*s);g.strokeRect(x-wt*.7,ty-110*s,wt*1.4,98*s);g.fillStyle='#c0392b';g.beginPath();g.moveTo(x-wt,ty-110*s);g.lineTo(x,ty-190*s);g.lineTo(x+wt,ty-110*s);g.closePath();g.fill();g.stroke();
 g.fillStyle='#3b2416';g.fillRect(x-22*s,y-110*s,44*s,110*s);g.strokeRect(x-22*s,y-110*s,44*s,110*s);
 if(on){const cx=x,cy=ty-60*s;glowAt(cx,cy,320*s+60,'rgba(255,230,150,.85)');const a=ang;[[a,.16],[a+Math.PI,.16]].forEach(([aa,sp])=>{const L=1500;g.fillStyle='rgba(255,240,170,.28)';g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+Math.cos(aa-sp*.4)*L,cy+Math.sin(aa-sp*.4)*L*.18);g.lineTo(cx+Math.cos(aa+sp*.4)*L,cy+Math.sin(aa+sp*.4)*L*.18+80);g.closePath();g.fill();});}}
function boat(x,y,s,t,lit){g.save();g.translate(x,y+Math.sin(t*2)*8*s);g.rotate(Math.sin(t*1.7)*.05);g.scale(s,s);g.fillStyle='#8a4a2a';g.lineWidth=LW/s;g.strokeStyle=OUT;g.beginPath();g.moveTo(-120,-20);g.lineTo(130,-20);g.lineTo(90,40);g.lineTo(-90,40);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(0,-20);g.lineTo(0,-210);g.stroke();g.fillStyle='#f4efe0';g.beginPath();g.moveTo(8,-205);g.lineTo(100,-40);g.lineTo(8,-40);g.closePath();g.fill();g.stroke();if(lit){g.fillStyle='#ffe9a0';g.beginPath();g.arc(-90,-40,12,0,7);g.fill();}g.restore();}
function oldman(x,t,o={}){return fig(Object.assign({x,y:1180,s:1.05,cap:'#d9d9d9',scarf:'#7a4a2a',mouth:'sad',t,face:.2},o));}
function son(x,t,o={}){return fig(Object.assign({x,y:1180,s:1.0,cap:'#2a1a14',scarf:'#d8403a',mouth:'smile',t,face:-.2},o));}
function dusk(){sky([[0,'#1a1840'],[.55,'#6a3a6a'],[1,'#ffb070']]);}
function night(t){sky([[0,'#0a0a28'],[.6,'#1e2250'],[1,'#3a3470']]);stars(t,90,3);sunmoon(220,330,66,'#fff6d0','rgba(255,240,190,.7)');}
"""
SC = {}
SC["A"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[540,900,1.0],[580,880,1.1]);dusk();sunmoon(300,1010,80,'#ffd9a0','rgba(255,170,90,.8)');sea(1100,t,'#3a4a8a','#1a1840');rocks(780,1180,330);lighthouse(780,1160,.95,t,k>.5,t*.8);
 crow(220+t*30,520,t,1);crow(320+t*30,570,t+1,.8);oldman(lerp(330,640,k),t,{lL:Math.sin(t*5)*.3,lR:-Math.sin(t*5)*.3,aL:.3,aR:.2,y:1150,mouth:'flat'});}
"""
SC["B"] = r"""
function frame(t){camT(t,[560,900,1.0],[600,880,1.15]);dusk();sea(1130,t,'#3a4a8a','#1a1840');rocks(700,1190,420);g.fillStyle='#d9b48a';g.fillRect(150,880,360,260);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(150,880,360,260);g.fillStyle='#8a4a2a';g.beginPath();g.moveTo(120,880);g.lineTo(330,760);g.lineTo(540,880);g.closePath();g.fill();g.stroke();g.fillStyle='#ffd980';g.fillRect(200,940,100,100);g.strokeRect(200,940,100,100);
 lighthouse(850,1150,.8,t,false,0);const lit=sst(1.0,3.0,t);oldman(620,t,{y:1150,aL:-1.2,aR:-.9,lean:-.08,mouth:'smile'});const dx=530,dy=980;glowAt(dx,dy,260*lit+10,'rgba(255,200,110,.8)');g.fillStyle='#c8683a';g.lineWidth=7;g.beginPath();g.moveTo(dx-36,dy);g.quadraticCurveTo(dx,dy+36,dx+36,dy);g.closePath();g.fill();g.stroke();g.save();g.translate(dx,dy);g.scale(lit*(1+Math.sin(t*9)*.1),lit);g.fillStyle='#ffd36a';g.beginPath();g.moveTo(0,-60);g.quadraticCurveTo(20,-30,0,-4);g.quadraticCurveTo(-20,-30,0,-60);g.fill();g.restore();}
"""
SC["C"] = r"""
function frame(t){const k=sst(.2,E_DUR-.3,t);camT(t,[540,lerp(1250,700,k),1.0],[540,lerp(1150,600,k),1.1]);g.fillStyle='#6a5a60';g.fillRect(-100,-200,1300,2400);g.lineWidth=LW;g.strokeStyle=OUT;for(let i=0;i<14;i++){const yy=1500-i*130;g.fillStyle=i%2?'#8a7a80':'#9a8a90';g.beginPath();g.moveTo(100,yy);g.lineTo(980,yy-60);g.lineTo(980,yy-20);g.lineTo(100,yy+40);g.closePath();g.fill();g.stroke();}
 g.fillStyle='#3b2416';g.fillRect(40,-200,70,2400);g.fillRect(970,-200,70,2400);win(420,800,240,320,'#ffb070','#6a3a6a');win(420,300,240,320,'#3a4a8a','#1a1840');
 const y=lerp(1440,520,k)+0,x=lerp(260,820,k);oldman(x,t,{y:y+50,lL:Math.sin(t*6)*.4,lR:-Math.sin(t*6)*.4,aL:.4,aR:-.2,bob:Math.abs(Math.sin(t*6))*5,mouth:'flat'});g.fillStyle='#ffe9a0';g.beginPath();g.arc(x+70,y-120,16,0,7);g.fill();glowAt(x+70,y-120,160,'rgba(255,220,130,.6)');}
"""
SC["D"] = r"""
function frame(t){camT(t,[540,860,1.0],[540,820,1.08]);night(t);sea(1150,t,'#1e2a5a','#0a0a28');rocks(540,1190,520);lighthouse(540,1170,1.15,t,true,t*.9);boat(180+t*22,1270,.45,t,true);
 for(let i=0;i<4;i++){const q=((t*.3+i/4)%1);g.globalAlpha=Math.sin(q*3.14)*.8;heart(840+Math.sin(q*6+i)*40,1000-q*300,.4,'#ffd36a');g.globalAlpha=1;}}
"""
SC["E"] = r"""
function frame(t){camT(t,[540,900,1.0],[600,900,1.14]);room('#3a3050','#4a3a30');win(560,320,380,460,'#1e2250','#3a3470');g.fillStyle='#fff6d0';g.beginPath();g.arc(700,480,46,0,7);g.fill();for(let i=0;i<14;i++){g.fillStyle='rgba(255,255,255,.7)';g.fillRect(560+((i*53)%360),330+((i*97)%420),4,4);}
 g.fillStyle='#6b4423';g.lineWidth=LW;g.strokeStyle=OUT;g.fillRect(100,1040,380,26);g.strokeRect(100,1040,380,26);g.fillRect(140,1066,26,114);g.fillRect(420,1066,26,114);box2(130,880,90,120,'#d9b48a');g.fillStyle='#2a1a14';g.beginPath();g.arc(175,925,18,0,7);g.fill();g.fillRect(160,945,30,40);
 const lampx=330,lampy=1030;glowAt(lampx,lampy-30,260,'rgba(255,200,110,.7)');g.fillStyle='#c8683a';g.beginPath();g.moveTo(lampx-30,lampy);g.quadraticCurveTo(lampx,lampy+30,lampx+30,lampy);g.closePath();g.fill();g.stroke();g.save();g.translate(lampx,lampy);g.scale(1+Math.sin(t*9)*.1,1);g.fillStyle='#ffd36a';g.beginPath();g.moveTo(0,-50);g.quadraticCurveTo(16,-26,0,-3);g.quadraticCurveTo(-16,-26,0,-50);g.fill();g.restore();
 oldman(640,t,{y:1190,face:.6,aL:-1.1,aR:-1.3,lean:.07,mouth:'sad'});const k=sst(1,3,t);for(let i=0;i<3;i++){const q=((t*.25+i/3)%1);g.globalAlpha=Math.sin(q*3.14)*.7*k;g.fillStyle='#c8d8ff';g.beginPath();g.arc(760+i*40,640-q*60,10+i*2,0,7);g.fill();}g.globalAlpha=1;}
"""
SC["F"] = r"""
function frame(t){const k=sst(0,E_DUR*.7,t);camT(t,[540,900,1.12],[540,900,.95]);sky([[0,'#7ab4e8'],[.55,'#ffd9a0'],[1,'#ffe9c0']]);sunmoon(760,lerp(1100,820,k),90,'#fff0c0','rgba(255,220,140,.9)');sea(1140,t,'#5a9ad0','#2a5a9a');rocks(200,1190,300);lighthouse(160,1170,.7,t,false,0);
 g.fillStyle='#d8b078';g.beginPath();g.moveTo(-100,1500);g.lineTo(-100,1250);g.quadraticCurveTo(540,1180,1200,1260);g.lineTo(1200,1500);g.fill();g.stroke();
 boat(lerp(1000,640,k),1190,.5,t,false);const hx=lerp(380,520,k);oldman(hx,t,{y:1280,aL:2.6,aR:2.2,lL:Math.sin(t*6)*.3,lR:-Math.sin(t*6)*.3,mouth:'smile',face:.5});son(lerp(860,640,k),t,{y:1280,aL:2.6,aR:.5,mouth:'smile'});
 for(let i=0;i<6;i++){const q=((t*.3+i/6)%1);g.globalAlpha=Math.sin(q*3.14);heart(380+((i*131)%420)+Math.sin(t+i)*20,1000-q*500,.45+q*.3,'#d94a5a');g.globalAlpha=1;}}
"""
build(vo, out, BAR, TOT, LIB, LIBX, SC, "dy")
