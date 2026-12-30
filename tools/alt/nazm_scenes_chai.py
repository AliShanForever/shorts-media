"""Dil Ki Dhun director scenes (Canvas 2D, inked stick-figure look): 'Sardi Ki Chai' (winter rooftop chai duet). usage: nazm_scenes_chai.py song_vo.json outdir"""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "nazm_scenes_patang.py")).read().split("SC = {}")[0])
LIB += r"""
function skyline(t,col,y0){g.fillStyle=col;g.lineWidth=6;g.strokeStyle=OUT;[[-40,200,170],[160,150,260],[300,230,190],[520,160,300],[670,220,210],[880,260,250]].forEach(([x,w,h],i)=>{g.fillRect(x,y0-h,w,h+300);g.strokeRect(x,y0-h,w,h+300);g.fillStyle='#ffe9a0';for(let k=0;k<3;k++){g.fillRect(x+24+k*50,y0-h+30,24,34);}g.fillStyle=col;});}
function floorR(){g.fillStyle='#b98a62';g.fillRect(-300,1180,W+600,800);g.strokeStyle=OUT;g.lineWidth=LW;g.beginPath();g.moveTo(-300,1182);g.lineTo(W+300,1182);g.stroke();g.fillStyle='#d9ad7c';g.fillRect(-300,1100,W+600,82);g.beginPath();g.moveTo(-300,1100);g.lineTo(W+300,1100);g.stroke();
 g.strokeStyle='rgba(60,30,10,.35)';g.lineWidth=4;for(let i=0;i<9;i++){g.beginPath();g.moveTo(-300+i*190,1190);g.lineTo(-380+i*230,1920);g.stroke();}}
function steam(x,y,t,n=4,s=1,col='255,255,255'){for(let i=0;i<n;i++){const q=((t*.55+i/n)%1);g.strokeStyle=`rgba(${col},${.85*(1-q)})`;g.lineWidth=11*s;g.lineCap='round';g.beginPath();g.moveTo(x+(i-n/2)*18*s,y-q*210*s);g.bezierCurveTo(x+(i-n/2)*18*s+40*s*Math.sin(t*2+i),y-q*210*s-40*s,x+(i-n/2)*18*s-40*s*Math.sin(t*2+i),y-q*210*s-80*s,x+(i-n/2)*18*s,y-q*210*s-120*s);g.stroke();}}
function cup(x,y,s=1,t=0,steamOn=true,fillc='#c98a52'){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#fffaf0';g.lineWidth=9;g.strokeStyle=OUT;g.beginPath();g.moveTo(-60,-70);g.lineTo(60,-70);g.quadraticCurveTo(58,20,0,34);g.quadraticCurveTo(-58,20,-60,-70);g.closePath();g.fill();g.stroke();
 g.beginPath();g.ellipse(0,-70,60,14,0,0,7);g.fillStyle=fillc;g.fill();g.stroke();g.beginPath();g.arc(66,-34,24,-1.2,1.6);g.stroke();g.strokeStyle='#e8607a';g.lineWidth=7;g.beginPath();g.moveTo(-50,-30);g.lineTo(50,-30);g.stroke();g.restore();if(steamOn)steam(x,y-90*s,t,3,s*.8);}
function kettle(x,y,s=1,t=0,pour=0){g.save();g.translate(x,y);g.scale(s,s);g.rotate(-pour*.55);g.fillStyle='#c9ccd6';g.lineWidth=10;g.strokeStyle=OUT;g.beginPath();g.moveTo(-90,0);g.quadraticCurveTo(-110,-120,-40,-150);g.lineTo(40,-150);g.quadraticCurveTo(110,-120,90,0);g.closePath();g.fill();g.stroke();
 g.fillStyle='#8a8fa0';g.beginPath();g.ellipse(0,-156,34,14,0,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(88,-30);g.lineTo(165,-100);g.lineTo(150,-120);g.lineTo(80,-70);g.closePath();g.fillStyle='#c9ccd6';g.fill();g.stroke();
 g.beginPath();g.arc(-10,-150,70,Math.PI*1.05,Math.PI*1.95);g.strokeStyle=OUT;g.lineWidth=12;g.stroke();g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=7;g.beginPath();g.moveTo(-60,-110);g.lineTo(-62,-40);g.stroke();g.restore();}
function stove(x,y,t){g.fillStyle='#6a4a3a';g.lineWidth=9;g.strokeStyle=OUT;g.fillRect(x-110,y,220,70);g.strokeRect(x-110,y,220,70);for(let i=0;i<5;i++){const f=Math.sin(t*9+i)*8;g.fillStyle=i%2?'#ffb23a':'#ff7a2a';g.beginPath();g.moveTo(x-60+i*30,y);g.quadraticCurveTo(x-70+i*30,y-22-f,x-60+i*30,y-40-f);g.quadraticCurveTo(x-48+i*30,y-20,x-60+i*30+14,y);g.fill();}}
function shawl(x,y,w,h,col,t){g.save();g.fillStyle=col;g.lineWidth=10;g.strokeStyle=OUT;g.beginPath();g.moveTo(x-w/2,y);g.quadraticCurveTo(x-w/2-20,y-h*.9,x,y-h);g.quadraticCurveTo(x+w/2+20,y-h*.9,x+w/2,y);g.quadraticCurveTo(x,y+30+Math.sin(t*2)*4,x-w/2,y);g.closePath();g.fill();g.stroke();g.strokeStyle='rgba(255,255,255,.5)';g.lineWidth=6;for(let i=0;i<5;i++){g.beginPath();g.moveTo(x-w/2+30+i*(w-60)/4,y-10);g.lineTo(x-w/2+60+i*(w-90)/4,y-h*.55);g.stroke();}g.restore();}
function sparrow(x,y,t,s=1,sing=true){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#b98a62';g.lineWidth=7;g.strokeStyle=OUT;g.beginPath();g.ellipse(0,0,44,32,0,0,7);g.fill();g.stroke();g.beginPath();g.arc(36,-26,22,0,7);g.fill();g.stroke();g.fillStyle='#ffb23a';g.beginPath();g.moveTo(54,-30);g.lineTo(80,-24+(sing?Math.sin(t*14)*5:0));g.lineTo(54,-20);g.closePath();g.fill();g.stroke();g.fillStyle=OUT;g.beginPath();g.arc(42,-30,4,0,7);g.fill();g.beginPath();g.moveTo(-40,-6);g.lineTo(-76,10);g.lineTo(-40,12);g.fill();g.restore();if(sing){const q=(t*.8+x/300)%1;g.globalAlpha=1-q;g.fillStyle='#ffd24a';g.font='bold 54px sans-serif';g.fillText('\u266a',x+50+q*30,y-70-q*70);g.globalAlpha=1;}}
function bunting(t){g.strokeStyle=OUT;g.lineWidth=5;g.beginPath();g.moveTo(-60,520);g.quadraticCurveTo(540,640,1140,520);g.stroke();['#e8607a','#ffd24a','#4fa8d8','#6aa84f'].forEach((c,i)=>{for(let k=0;k<3;k++){const x=40+i*250+k*80,y=560+Math.sin((x/1140)*3.14)*70+ (x>540?0:0);g.fillStyle=c;g.beginPath();g.moveTo(x,y);g.lineTo(x+40,y);g.lineTo(x+20,y+50+Math.sin(t*3+x)*4);g.closePath();g.fill();g.stroke();}});}
const SK_WIN=[[0,'#f6b79a'],[.5,'#f9d6b0'],[1,'#dbe8ec']];
function base(t,warm=0){sky(warm?[[0,'#f8a56a'],[.5,'#fbd08a'],[1,'#fff0c4']]:SK_WIN);skyline(t,warm?'#c9a0a0':'#aab4c8',1100);mist2(t,warm?.15:.45);floorR();}
function mist2(t,a){for(let i=0;i<5;i++){const x=((i*330+t*14)%1500)-250;const gr=g.createLinearGradient(0,880+i*30,0,1000+i*30);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.5,`rgba(255,255,255,${a})`);gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(x,880+i*30,520,140);}}
function puffs(x,y,t,k=1){for(let i=0;i<3;i++){const q=((t*.9+i/3)%1);g.fillStyle=`rgba(255,255,255,${.6*(1-q)*k})`;g.beginPath();g.arc(x+q*60+i*8,y-q*50,10+q*18,0,7);g.fill();}}
"""
SC = {}
SC["A"] = r"""
function frame(t){camT(t,[540,900,1.0],[540,1000,1.25]);base(t);stove(780,1200,t);kettle(780,1200,.8,t);steam(900,1050,t,4,1.1);crow(250+t*30,420,t,1.2);crow(420+t*30,360,t,.9);crow(820-t*10,300,t,1);sparrow(120,1090,t,.7,false);}
"""
SC["B"] = r"""
function frame(t){camT(t,[540,980,1.0],[600,1000,1.15]);base(t);stove(720,1210,t);kettle(720,1210,.85,t);steam(830,1060,t,4,1.2);
 fig({x:250,y:1330,s:1.05,scarf:'#e8607a',mouth:'flat',aL:.9,aR:-.9,t,face:.6,lean:.06,bob:Math.sin(t*14)*2});fig({x:420,y:1340,s:1.0,cap:'#2f7fd0',scarf:'#ffd24a',mouth:'flat',aL:.9,aR:-.9,t,face:.6,lean:.05,bob:Math.sin(t*14+1)*2});puffs(300,1090,t);puffs(468,1100,t,.9);}
"""
SC["C"] = r"""
function frame(t){camT(t,[560,980,1.05],[560,1060,1.3]);base(t);stove(820,1210,t);const pr=sst(.6,1.6,t)*(1-sst(5.2,6,t));kettle(500,1060,.85,t,pr);if(pr>.4){g.strokeStyle='#c98a52';g.lineWidth=12;g.lineCap='round';g.beginPath();g.moveTo(618,980);g.lineTo(640,1130);g.stroke();}
 cup(640,1170,1.0,t,true);fig({x:300,y:1330,s:1.1,scarf:'#e8607a',mouth:'smile',aL:2.4,aR:1.1,t,face:.5,lean:.04});fig({x:880,y:1340,s:1.0,cap:'#2f7fd0',scarf:'#ffd24a',mouth:'smile',aL:-.5,aR:-1.6,t,face:-.5,lean:-.04});
 const hh=sst(1.5,2.6,t);for(let i=0;i<3;i++){const q=((t*.5+i/3)%1);g.globalAlpha=hh*Math.sin(q*3.14);heart(540+i*90,820-q*200,.55+q*.25,'#f29bb0');g.globalAlpha=1;}}
"""
SC["D"] = r"""
function frame(t){camT(t,[540,1000,1.1],[540,1060,1.45]);base(t,0);
 fig({x:400,y:1330,s:1.1,sit:true,scarf:'#e8607a',mouth:'smile',aL:1.3,aR:1.2,t,face:.6,lean:.08});fig({x:690,y:1330,s:1.05,sit:true,cap:'#2f7fd0',scarf:'#ffd24a',mouth:'smile',aL:-1.3,aR:-1.2,t,face:-.6,lean:-.08});
 cup(545,1150,1.25,t,true);const hh=sst(.8,2,t);for(let i=0;i<4;i++){const q=((t*.45+i/4)%1);g.globalAlpha=hh*Math.sin(q*3.14);heart(420+i*80+Math.sin(t+i)*12,800-q*260,.5+q*.3,'#f29bb0');g.globalAlpha=1;}}
"""
SC["E"] = r"""
function frame(t){camT(t,[540,1000,1.0],[540,1020,1.2]);base(t,.4);bunting(t);
 fig({x:430,y:1330,s:1.1,sit:true,scarf:'#e8607a',mouth:'smile',aL:1.3,aR:1.2,t,face:.4,lean:.05});fig({x:660,y:1330,s:1.05,sit:true,cap:'#2f7fd0',mouth:'smile',aL:-1.3,aR:-1.2,t,face:-.4,lean:-.05});
 shawl(545,1330,520,360,'rgba(214,88,100,.92)',t);cup(545,1260,.7,t,true);
 sparrow(150,1095+Math.sin(t*3)*4,t,.9);sparrow(930,1085,t+1,.8);sparrow(80+((t*60)%1000),500+Math.sin(t*6)*30,t,.5,false);}
"""
SC["F"] = r"""
function frame(t){const cl=sst(.2,5,t);camT(t,[540,980,1.0],[540,1000,1.15]);sky([[0,`rgb(${Math.round(lerp(0xf6,0xf8,cl))},${Math.round(lerp(0xb7,0xc8,cl))},${Math.round(lerp(0x9a,0x6a,cl))})`],[.5,'#fbd88a'],[1,'#fff6d0']]);
 sunmoon(700,lerp(1100,640,cl),100,'#fff3c0','rgba(255,220,130,.95)');skyline(t,'#d8a8a0',1100);mist2(t,.12);floorR();
 g.globalAlpha=.35*cl;g.fillStyle='#fff3c0';g.beginPath();g.moveTo(700,640);g.lineTo(200,1900);g.lineTo(1100,1900);g.closePath();g.fill();g.globalAlpha=1;
 const up=sst(1,2.4,t);fig({x:400,y:1330,s:1.1,scarf:'#e8607a',mouth:'smile',aL:lerp(1.3,2.7,up),aR:1.1,t,face:.4,lean:.04});fig({x:690,y:1340,s:1.05,cap:'#2f7fd0',scarf:'#ffd24a',mouth:'smile',aL:-1.1,aR:lerp(-1.3,-2.7,up),t,face:-.4,lean:-.04});
 cup(515,1010-up*40,.5,t,true);cup(575,1010-up*40,.5,t,true);sparrow(170,1090,t,.9);sparrow(920,1085,t+2,.8);
 for(let i=0;i<7;i++){const q=((t*.3+i/7)%1);g.globalAlpha=Math.sin(q*3.14)*cl;heart(250+((i*131)%620)+Math.sin(t+i)*20,900-q*520,.45+q*.3,'#f29bb0');g.globalAlpha=1;}}
"""
TIMES = [("A", 0, 2 * BAR), ("B", 2 * BAR, 4 * BAR), ("C", 4 * BAR, 6 * BAR), ("D", 6 * BAR, 8 * BAR), ("E", 8 * BAR, 10 * BAR), ("F", 10 * BAR, TOT)]
for n, (k, a, b) in enumerate(TIMES, 1):
    dur = b - a
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>nazm {k}</title></head><body><script>
window.DURATION={dur:.3f}; const E_DUR={dur:.3f};
{LIB}
{SC[k]}
window.seek(0);</script></body></html>"""
    open(f"{out}/cscene{n}.html", "w").write(html); print(n, k, round(a, 2), round(dur, 2))
