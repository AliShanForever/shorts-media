"""Dil Ki Dhun: Ek Kitaab, Do Naam (rainy old bookshop, two strangers). usage: dkd_kitaab_scenes.py song_vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dkd_common import *
vo, out, BAR, TOT, LIB = header()
LIBX = r"""
function rain(t,n=120,sp=1){g.strokeStyle='rgba(200,220,255,.55)';g.lineWidth=4;const r=rnd(5);for(let i=0;i<n;i++){const x=r()*W*1.2-100,y0=r()*1500,s=900*sp;const y=(y0+t*s)%1500;g.beginPath();g.moveTo(x+y*.12,y);g.lineTo(x+y*.12-12,y+40);g.stroke();}}
function shelf(x,y,w,rows,seed,t){const r=rnd(seed);g.lineWidth=LW;g.strokeStyle=OUT;g.fillStyle='#5a3a24';g.fillRect(x,y,w,rows*190+30);g.strokeRect(x,y,w,rows*190+30);const cols=['#c0392b','#2a7fc0','#f2c230','#2fa86a','#8a4ac0','#e8803a','#3aa8a0'];for(let k=0;k<rows;k++){const yy=y+20+k*190;g.fillStyle='#3a2414';g.fillRect(x+10,yy+160,w-20,16);let xx=x+16;while(xx<x+w-50){const bw=26+r()*30,bh=110+r()*44;g.fillStyle=cols[Math.floor(r()*7)];g.fillRect(xx,yy+160-bh,bw,bh);g.strokeRect(xx,yy+160-bh,bw,bh);xx+=bw+3;}}}
function lamp2(x,y,s,t){glowAt(x,y,340*s,'rgba(255,210,120,.7)');g.lineWidth=8;g.strokeStyle=OUT;g.fillStyle='#2a6a5a';g.beginPath();g.moveTo(x-50*s,y);g.lineTo(x-24*s,y-60*s);g.lineTo(x+24*s,y-60*s);g.lineTo(x+50*s,y);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(x,y);g.lineTo(x,y+120*s);g.stroke();g.fillStyle='#ffe9a0';g.beginPath();g.arc(x,y+6*s,14*s,0,7);g.fill();}
function openBook(x,y,s,lit,t){g.save();g.translate(x,y);g.scale(s,s);g.lineWidth=8;g.strokeStyle=OUT;g.fillStyle='#8a2a2a';g.fillRect(-250,-10,500,26);g.fillStyle='#f6ecd0';g.beginPath();g.moveTo(0,-40);g.quadraticCurveTo(-120,-80,-240,-40);g.lineTo(-240,-10);g.quadraticCurveTo(-120,-50,0,-10);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(0,-40);g.quadraticCurveTo(120,-80,240,-40);g.lineTo(240,-10);g.quadraticCurveTo(120,-50,0,-10);g.closePath();g.fill();g.stroke();g.restore();}
function pageName(x,y,txt,col,a,s=1){g.save();g.globalAlpha=a;g.fillStyle=col;g.font='italic bold '+(70*s)+'px serif';g.textAlign='center';g.fillText(txt,x,y);g.strokeStyle=col;g.lineWidth=5;g.beginPath();g.moveTo(x-100*s,y+16);g.quadraticCurveTo(x,y+30,x+100*s,y+14);g.stroke();g.restore();}
function sign(x,y,txt,t){g.lineWidth=LW;g.strokeStyle=OUT;g.fillStyle='#2a1a3a';g.fillRect(x-230,y-60,460,120);g.strokeRect(x-230,y-60,460,120);g.fillStyle='#ffd36a';g.font='bold 70px sans-serif';g.textAlign='center';g.fillText(txt,x,y+24);glowAt(x,y,300,'rgba(255,210,110,.28)');}
function raincoat(x,y,s,col,t,o={}){return fig(Object.assign({x,y,s,cap:col,scarf:col,mouth:'smile',t,face:.3},o));}
"""
SC = {}
SC["A"] = r"""
function frame(t){const k=sst(0,E_DUR*.8,t);camT(t,[540,900,1.0],[540,880,1.12]);sky([[0,'#1a1a3a'],[.6,'#3a3a6a'],[1,'#6a5a7a']]);g.fillStyle='#2a2438';g.fillRect(-200,1180,W+400,800);g.fillStyle='#3a3050';g.fillRect(-200,700,320,480);g.fillRect(860,640,400,540);
 g.fillStyle='#5a3a2a';g.fillRect(260,560,560,620);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(260,560,560,620);g.fillStyle='#ffe3a0';g.fillRect(300,780,300,300);g.strokeRect(300,780,300,300);g.fillRect(640,780,140,400);glowAt(450,930,380,'rgba(255,215,130,.65)');sign(540,680,'KITAAB GHAR',t);
 g.fillStyle='rgba(255,215,130,.25)';g.beginPath();g.moveTo(300,1080);g.lineTo(100,1500);g.lineTo(700,1500);g.lineTo(600,1080);g.fill();
 raincoat(lerp(-100,300,k),1240,1.0,'#f2c230',t,{lL:Math.sin(t*6)*.3,lR:-Math.sin(t*6)*.3,aL:.5,aR:.5,face:.6});raincoat(lerp(1200,780,k),1240,1.0,'#e8503a',t,{lL:Math.sin(t*6)*.3,lR:-Math.sin(t*6)*.3,aL:.5,aR:.5,face:-.6});rain(t,140,1);}
"""
SC["B"] = r"""
function frame(t){const k=sst(.8,2.6,t);camT(t,[540,900,1.0],[540,880,1.15]);g.fillStyle='#3a2a2a';g.fillRect(-300,-300,2000,2600);g.fillStyle='#4a3428';g.fillRect(-300,1180,2000,800);shelf(60,200,960,5,3,t);lamp2(900,420,.7,t);
 g.lineWidth=LW;g.strokeStyle=OUT;g.fillStyle='#e8a030';g.fillRect(500,330,34,120);g.strokeRect(500,330,34,120);
 raincoat(lerp(200,420,k),1240,1.0,'#f2c230',t,{aL:lerp(.5,2.5,k),aR:.4,lean:.12,face:.4});raincoat(lerp(900,640,k),1240,1.0,'#e8503a',t,{aL:.4,aR:lerp(.5,-2.6,k),lean:-.12,face:-.4});
 if(k>.8){glowAt(520,420,200,'rgba(255,230,150,.8)');for(let i=0;i<4;i++)heart(470+i*30,280-((t*60+i*40)%140),.3,'#ff8aa8',.8);}}
"""
SC["C"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,860,1.2]);g.fillStyle='#2e2020';g.fillRect(-300,-300,2000,2600);g.fillStyle='#6a4a30';g.fillRect(-200,1100,W+400,900);lamp2(940,500,.9,t);
 openBook(540,1060,2.0,1,t);const a=sst(.6,1.6,t),b=sst(2.4,3.4,t);pageName(310,980,'Aman','#2a3a8a',a,1.0);pageName(780,980,'Meher','#8a2a4a',b,1.0);
 g.globalAlpha=a*.7;glowAt(310,960,160,'rgba(255,230,150,.8)');g.globalAlpha=b*.7;glowAt(780,960,160,'rgba(255,200,230,.8)');g.globalAlpha=1;
 g.fillStyle='#fff6d0';g.font='bold 56px sans-serif';g.textAlign='center';g.globalAlpha=a;g.fillText('first page',310,1180);g.globalAlpha=b;g.fillText('last page',780,1180);g.globalAlpha=1;}
"""
SC["D"] = r"""
function frame(t){const k=sst(0,3,t);camT(t,[540,880,1.0],[540,860,1.12]);g.fillStyle='#3a2a2a';g.fillRect(-300,-300,2000,2600);g.fillStyle='#4a3428';g.fillRect(-300,1180,2000,800);shelf(60,160,960,3,8,t);
 raincoat(380,1240,1.1,'#f2c230',t,{face:.5,aL:.4,aR:1.1,lean:.08});raincoat(700,1240,1.1,'#e8503a',t,{face:-.5,aR:.4,aL:-1.1,lean:-.08});pageName(380,820,'Aman','#ffe27a',k,.9);pageName(700,820,'Meher','#ff9ac0',k,.9);
 g.strokeStyle='rgba(255,200,230,'+(.8*k)+')';g.lineWidth=6;g.setLineDash([16,14]);g.beginPath();g.moveTo(440,800);g.quadraticCurveTo(540,700+Math.sin(t*3)*20,640,800);g.stroke();g.setLineDash([]);
 for(let i=0;i<5;i++){const q=((t*.3+i/5)%1);g.globalAlpha=Math.sin(q*3.14)*.9*k;heart(480+i*30,760-q*220,.35,'#ff8aa8');g.globalAlpha=1;}lamp2(920,420,.7,t);}
"""
SC["E"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[540,940,1.15],[540,900,1.0]);g.fillStyle='#2e2424';g.fillRect(-300,-300,2000,2600);g.fillStyle='#6a4a30';g.fillRect(-200,1180,W+400,800);win(620,240,360,480,'#2a3a6a','#4a5a8a');rain(t*.6,40,.7);
 lamp2(300,520,.9,t);g.fillStyle='#8a5a3a';g.fillRect(260,1100,560,40);g.strokeStyle=OUT;g.lineWidth=LW;g.strokeRect(260,1100,560,40);g.fillRect(300,1140,30,140);g.fillRect(750,1140,30,140);openBook(540,1100,1.0,1,t);
 raincoat(400,1180,1.0,'#f2c230',t,{sit:true,face:.4,aL:1.6,aR:1.2,mouth:'smile'});raincoat(690,1180,1.0,'#e8503a',t,{sit:true,face:-.4,aL:1.2,aR:1.6});
 for(let i=0;i<7;i++){const q=((t*.22+i/7)%1);g.globalAlpha=Math.sin(q*3.14)*.9;heart(340+((i*101)%400),960-q*460,.4+q*.2,'#ff8aa8');g.globalAlpha=1;}}
"""
SC["F"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[540,900,1.0],[540,880,.92]);sky([[0,'#14143a'],[.6,'#3a3a6a'],[1,'#7a5a7a']]);g.fillStyle='#2a2438';g.fillRect(-200,1180,W+400,800);g.fillStyle='#5a3a2a';g.fillRect(40,560,560,620);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(40,560,560,620);g.fillStyle='#ffe3a0';g.fillRect(80,780,300,300);g.strokeRect(80,780,300,300);sign(320,680,'KITAAB GHAR',t);glowAt(230,930,380,'rgba(255,215,130,.65)');
 raincoat(lerp(620,900,k),1240,1.0,'#f2c230',t,{lL:Math.sin(t*6)*.3,lR:-Math.sin(t*6)*.3,aL:.5,aR:1.4,face:.6});raincoat(lerp(720,1000,k),1240,1.0,'#e8503a',t,{lL:Math.sin(t*6)*.3,lR:-Math.sin(t*6)*.3,aL:.9,aR:.5,face:.6});rain(t,120,1);
 g.fillStyle='rgba(8,8,30,'+(.55*sst(E_DUR-1.2,E_DUR,t))+')';g.fillRect(-300,-300,2000,2600);}
"""
build(vo, out, BAR, TOT, LIB, LIBX, SC, "dk")
