"""Dil Ki Dhun: Nani Ki Chaandni (rooftop lori, grandmother + granddaughter). usage: dkd_nani_scenes.py song_vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dkd_common import *
vo, out, BAR, TOT, LIB = header()
LIBX = r"""
function night2(t){sky([[0,'#0b0e2e'],[.6,'#243066'],[1,'#4a4a8a']]);stars(t,110,7);}
function moonBig(x,y,r,t){glowAt(x,y,r*3.2,'rgba(255,240,190,.55)');blobp(x,y,r,'#fff3c4');g.fillStyle='rgba(220,200,140,.5)';[[-.3,-.2,.18],[.25,.1,.22],[-.1,.35,.14]].forEach(([a,b,c])=>{g.beginPath();g.arc(x+a*r,y+b*r,c*r,0,7);g.fill();});}
function roof2(){g.fillStyle='#3a3050';g.fillRect(-200,1180,W+400,800);g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(-200,1182);g.lineTo(W+200,1182);g.stroke();g.fillStyle='#4a3e64';g.fillRect(-200,1120,W+400,62);g.strokeRect(-200,1120,W+400,62);for(let i=0;i<9;i++){g.fillStyle='#5a4e78';g.fillRect(i*140-30,1100,90,24);}}
function charpai(x,y,w,s=1){g.lineWidth=LW;g.strokeStyle=OUT;g.fillStyle='#8a5a3a';[-1,1].forEach(k=>{g.fillRect(x+k*w/2-14*s,y,28*s,90*s);g.strokeRect(x+k*w/2-14*s,y,28*s,90*s);});g.fillStyle='#b8864a';g.fillRect(x-w/2-20*s,y-26*s,w+40*s,34*s);g.strokeRect(x-w/2-20*s,y-26*s,w+40*s,34*s);g.strokeStyle='rgba(60,30,10,.55)';g.lineWidth=4;for(let i=0;i<14;i++){g.beginPath();g.moveTo(x-w/2+i*w/13,y-24*s);g.lineTo(x-w/2+i*w/13,y+4*s);g.stroke();}}
function quilt(x,y,w,h,c1,c2){g.lineWidth=LW;g.strokeStyle=OUT;g.fillStyle=c1;g.beginPath();g.roundRect?g.roundRect(x,y,w,h,24):g.rect(x,y,w,h);g.fill();g.stroke();g.strokeStyle=c2;g.lineWidth=5;for(let i=1;i<5;i++){g.beginPath();g.moveTo(x+i*w/5,y+6);g.lineTo(x+i*w/5,y+h-6);g.stroke();}}
function lying(x,y,s,col,t,eyes){g.lineWidth=11*s;g.strokeStyle=OUT;g.fillStyle=col;g.beginPath();g.roundRect(x,y-40*s,230*s,66*s,30*s);g.fill();g.stroke();g.fillStyle='#fffaf0';g.beginPath();g.arc(x-26*s,y-12*s,40*s,0,7);g.fill();g.stroke();g.fillStyle=OUT;g.lineWidth=5*s;if(eyes){g.beginPath();g.arc(x-38*s,y-18*s,5*s,0,7);g.arc(x-12*s,y-18*s,5*s,0,7);g.fill();}else{g.beginPath();g.moveTo(x-46*s,y-16*s);g.lineTo(x-30*s,y-16*s);g.moveTo(x-20*s,y-16*s);g.lineTo(x-4*s,y-16*s);g.stroke();}}
function fairy(x,y,s,t,ph=0){g.save();g.translate(x,y+Math.sin(t*2+ph)*14);g.scale(s,s);g.lineWidth=7;g.strokeStyle=OUT;g.fillStyle='rgba(255,255,255,.75)';[-1,1].forEach(k=>{g.beginPath();g.ellipse(k*34,-16,30,16,k*.6,0,7);g.fill();g.stroke();});g.fillStyle='#ff9ac8';g.beginPath();g.moveTo(0,-10);g.lineTo(-26,50);g.lineTo(26,50);g.closePath();g.fill();g.stroke();g.fillStyle='#fffaf0';g.beginPath();g.arc(0,-34,20,0,7);g.fill();g.stroke();g.fillStyle='#ffe27a';g.fillRect(-4,-92,8,30);g.restore();glowAt(x,y,120,'rgba(255,230,150,.35)');}
function cat(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.lineWidth=8;g.strokeStyle=OUT;g.fillStyle='#d98a3a';g.beginPath();g.ellipse(0,-50,70,50,0,0,7);g.fill();g.stroke();g.beginPath();g.arc(60,-96,38,0,7);g.fill();g.stroke();[[40,-124],[78,-126]].forEach(([a,b])=>{g.beginPath();g.moveTo(a,b+10);g.lineTo(a+8,b-26);g.lineTo(a+26,b+8);g.closePath();g.fill();g.stroke();});g.fillStyle=OUT;g.beginPath();g.arc(50,-100,4,0,7);g.arc(72,-100,4,0,7);g.fill();g.strokeStyle='#d98a3a';g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(-64,-40);g.quadraticCurveTo(-120,-60+Math.sin(t*2)*20,-110,-120);g.stroke();g.restore();}
"""
SC = {}
SC["A"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[540,880,1.0],[540,860,1.12]);night2(t);moonBig(780,420,130,t);roof2();charpai(560,1130,420,1.1);quilt(420,1070,260,40,'#e8607a','#a83a5a');
 fig({x:lerp(-120,300,k),y:1180,s:1.0,lean:.06,scarf:'#d9d0e8',mouth:'smile',aL:2.4,aR:.6,lL:Math.sin(t*6)*.3,lR:-Math.sin(t*6)*.3,t,face:.5});fig({x:lerp(-260,120,k),y:1180,s:.55,mouth:'smile',aL:2.8,aR:2.6,lL:Math.sin(t*9)*.4,lR:-Math.sin(t*9)*.4,t,face:.5,cap:'#e8607a'});crow(200+t*30,300,t,.7);}
"""
SC["B"] = r"""
function frame(t){camT(t,[560,950,1.05],[580,930,1.2]);night2(t);moonBig(860,380,120,t);roof2();charpai(560,1130,500,1.2);quilt(330,1090,300,36,'#e8607a','#a83a5a');
 lying(430,1095,1.0,'#7ac8e8',t,sst(1,1.6,t)<.5);fig({x:700,y:1100,s:1.0,sit:true,scarf:'#d9d0e8',mouth:'smile',aL:1.2,aR:2.0+Math.sin(t*1.5)*.15,t,face:-.5});
 for(let i=0;i<3;i++){const q=((t*.25+i/3)%1);g.globalAlpha=Math.sin(q*3.14)*.8;heart(520+i*60,860-q*200,.35,'#ff8aa8');g.globalAlpha=1;}}
"""
SC["C"] = r"""
function frame(t){camT(t,[540,860,1.0],[540,800,1.15]);night2(t);moonBig(540,460,170,t);roof2();charpai(560,1130,500,1.2);fig({x:720,y:1100,s:1.0,sit:true,scarf:'#d9d0e8',mouth:'smile',aL:1.0+Math.sin(t*2)*.4,aR:2.2,t,face:-.3});lying(430,1095,1.0,'#7ac8e8',t,true);
 for(let i=0;i<3;i++){const a=t*.6+i*2.1;fairy(540+Math.cos(a)*270,560+Math.sin(a)*130,.8,t,i);}
 for(let i=0;i<10;i++){const q=((t*.4+i/10)%1);g.globalAlpha=Math.sin(q*3.14);g.fillStyle='#ffe27a';g.beginPath();g.arc(300+i*56,900-q*300,5,0,7);g.fill();g.globalAlpha=1;}}
"""
SC["D"] = r"""
function frame(t){const k=sst(.4,2.4,t);camT(t,[540,900,1.0],[560,820,1.15]);night2(t);moonBig(300,360,100,t);roof2();charpai(560,1130,500,1.2);
 for(let i=0;i<8;i++){const q=sst(.2+i*.35,.7+i*.35,t);if(q>0){g.globalAlpha=q;glowAt(520+i*70,380+((i*83)%260),60,'rgba(255,240,170,.8)');g.globalAlpha=1;}}
 lying(430,1095,1.0,'#7ac8e8',t,t<E_DUR*.55);fig({x:720,y:1100,s:1.0,sit:true,scarf:'#d9d0e8',mouth:'smile',aL:2.5,aR:2.5,t,face:-.3});
 for(let i=0;i<3;i++){const q=((t*.25+i/3)%1);g.globalAlpha=Math.sin(q*3.14)*.8*k;heart(760+i*40,860-q*220,.35,'#ffd36a');g.globalAlpha=1;}}
"""
SC["E"] = r"""
function frame(t){const k=sst(0,E_DUR,t);camT(t,[560,900,1.15],[540,860,.95]);night2(t);moonBig(700,520,200+k*30,t);roof2();charpai(560,1130,500,1.2);quilt(330,1090,380,40,'#e8607a','#a83a5a');
 lying(430,1095,1.0,'#7ac8e8',t,false);fig({x:720,y:1100,s:1.0,sit:true,scarf:'#d9d0e8',mouth:'smile',aL:1.3+Math.sin(t*2)*.1,aR:2.1,closed:true,t,face:-.5});
 for(let i=0;i<7;i++){const q=((t*.22+i/7)%1);g.globalAlpha=Math.sin(q*3.14)*.9;heart(300+((i*137)%520),1000-q*520,.4+q*.3,'#ff8aa8');g.globalAlpha=1;}}
"""
SC["F"] = r"""
function frame(t){camT(t,[540,860,.95],[540,840,.9]);night2(t);moonBig(560,440,230,t);roof2();charpai(560,1130,500,1.2);quilt(330,1090,380,40,'#e8607a','#a83a5a');lying(430,1095,1.0,'#7ac8e8',t,false);fig({x:720,y:1100,s:1.0,sit:true,scarf:'#d9d0e8',mouth:'smile',aL:1.3,aR:2.1,closed:true,t,face:-.5});cat(120,1135,.9,t);
 g.fillStyle='rgba(8,8,30,'+(.6*sst(E_DUR-1.2,E_DUR,t))+')';g.fillRect(-300,-300,2000,2600);}
"""
build(vo, out, BAR, TOT, LIB, LIBX, SC, "dn")
