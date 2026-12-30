"""Dil Ki Dhun scenes 'Tera Darwaza' (night road to a friend's door, dawn chai). usage: nazm_scenes_darwaza.py song_vo.json outdir"""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "nazm_scenes_patang.py")).read().split("SC = {}")[0])
LIB += r"""
function lantern(x,y,t,s=1){const f=1+Math.sin(t*10)*.05;const gl=g.createRadialGradient(x,y,4,x,y,230*s*f);gl.addColorStop(0,'rgba(255,205,110,.8)');gl.addColorStop(1,'rgba(255,170,60,0)');g.fillStyle=gl;g.fillRect(x-260*s,y-260*s,520*s,520*s);
 g.lineWidth=5*s;g.strokeStyle=OUT;g.fillStyle='#ffd77a';g.beginPath();g.rect(x-16*s,y-24*s,32*s,48*s);g.fill();g.stroke();g.beginPath();g.moveTo(x-18*s,y-24*s);g.lineTo(x,y-40*s);g.lineTo(x+18*s,y-24*s);g.stroke();}
function hills(c1,c2,base){g.fillStyle=c1;g.beginPath();g.moveTo(-50,base);for(let i=0;i<=12;i++)g.lineTo(i*100-50,base-90-Math.sin(i*1.3)*60-Math.cos(i*.7)*40);g.lineTo(1150,base);g.closePath();g.fill();
 g.fillStyle=c2;g.beginPath();g.moveTo(-50,base);for(let i=0;i<=12;i++)g.lineTo(i*100-50,base-30-Math.sin(i*2.1+1)*40);g.lineTo(1150,base);g.closePath();g.fill();}
function road(t,speed,c1='#5a4468',c2='#2a2038'){const gr=g.createLinearGradient(0,1180,0,1920);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fillRect(0,1180,W,740);g.strokeStyle=OUT;g.lineWidth=LW;g.beginPath();g.moveTo(0,1182);g.lineTo(W,1182);g.stroke();
 g.fillStyle='rgba(255,230,180,.25)';for(let i=0;i<7;i++){const q=((i/7+t*speed)%1);const y=1190+q*q*700,w=20+q*q*260;g.fillRect(540-w/2,y,w,6+q*20);}}
function house(x,y,w,h,wall,k,t,lit){g.fillStyle=wall;g.fillRect(x,y-h,w,h);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(x,y-h,w,h);g.fillStyle='#3a2a2a';g.fillRect(x-24,y-h-30,w+48,34);g.strokeRect(x-24,y-h-30,w+48,34);
 const dw=w*.36,dh=h*.72,dx=x+w/2-dw/2,dy=y-dh;const gl=g.createRadialGradient(dx+dw/2,dy+dh/2,10,dx+dw/2,dy+dh/2,dw*2.2);gl.addColorStop(0,`rgba(255,200,110,${.15+.5*lit})`);gl.addColorStop(1,'rgba(255,190,90,0)');g.fillStyle=gl;g.fillRect(dx-dw*2,dy-dh,dw*5,dh*3);
 g.fillStyle=`rgb(${Math.round(lerp(60,255,lit))},${Math.round(lerp(40,214,lit))},${Math.round(lerp(40,130,lit))})`;g.fillRect(dx,dy,dw,dh);g.strokeRect(dx,dy,dw,dh);
 const sc=Math.cos(k*1.35);g.save();g.translate(dx,0);g.scale(Math.max(.12,sc),1);g.fillStyle='#8a5a30';g.fillRect(0,dy,dw,dh);g.strokeRect(0,dy,dw,dh);g.strokeStyle='rgba(40,20,10,.55)';g.lineWidth=4;for(let i=1;i<4;i++){g.beginPath();g.moveTo(i*dw/4,dy);g.lineTo(i*dw/4,dy+dh);g.stroke();}
 g.strokeStyle=OUT;g.lineWidth=7;g.fillStyle='#c9a24a';g.beginPath();g.arc(dw*.82,dy+dh*.5,16,0,7);g.fill();g.stroke();g.fillRect(dw*.7,dy+dh*.36,dw*.24,8);g.restore();return {dx,dy,dw,dh};}
function cup(x,y,t,s=1){g.lineWidth=6*s;g.strokeStyle=OUT;g.fillStyle='#f4ead8';g.beginPath();g.moveTo(x-32*s,y-40*s);g.lineTo(x+32*s,y-40*s);g.lineTo(x+22*s,y+8*s);g.lineTo(x-22*s,y+8*s);g.closePath();g.fill();g.stroke();g.beginPath();g.arc(x+36*s,y-20*s,13*s,-1.4,1.4);g.stroke();
 g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=6*s;g.lineCap='round';for(let i=0;i<3;i++){const q=((t*.5+i/3)%1);g.globalAlpha=Math.sin(q*3.14);g.beginPath();g.moveTo(x-14*s+i*14*s,y-50*s);g.bezierCurveTo(x-24*s+i*14*s+Math.sin(t*3+i)*10,y-80*s-q*60,x-4*s+i*14*s,y-100*s-q*60,x-14*s+i*14*s+Math.sin(t*3+i)*12,y-130*s-q*70);g.stroke();g.globalAlpha=1;}}
"""
SC = {}
N = "[[0,'#0e0c26'],[.6,'#1c1a46'],[1,'#3a2c5e']]"
SC["A"] = r"""
function frame(t){camT(t,[540,900,1.0],[540,930,1.1]);sky(__N__);stars(t,70,11);sunmoon(250,330,55,'#e9eefc','rgba(200,215,255,.5)');hills('#16143a','#201c4a',1190);road(t,.22);
 const w=Math.sin(t*5);fig({x:540,y:1330,s:.75,lean:.06,lL:.5*w,lR:-.5*w,aL:1.2,aR:-.9,mouth:'flat',t,bob:Math.abs(w)*-5,scarf:'#d98a3a'});lantern(640,1220,t,.8);
 const k=sst(2.5,6,t);for(let i=0;i<3;i++){heart(200+i*320,760-((t*.3+i/3)%1)*160,.35,'#e07a8a',k*.6);}}
"""
SC["B"] = r"""
function frame(t){const k=sst(0,4,t);camT(t,[540,900,1.0],[540,960,1.25]);sky(__N__);stars(t,60,12);hills('#16143a','#201c4a',1190);road(t,.0);
 house(380,1180,320,260,'#6a5a6e',0,t,.5+.5*Math.sin(t*3)*.2);const f=fig({x:300,y:1360,s:.85,lean:.04,aL:1.0,aR:2.2,mouth:'smile',t,face:.6,scarf:'#d98a3a'});lantern(250,1250,t,.7);
 g.fillStyle='#fff6c9';for(let i=0;i<5;i++){const q=((t*.4+i/5)%1);g.globalAlpha=Math.sin(q*3.14)*.6;g.beginPath();g.arc(540+Math.sin(t+i*2)*160,1000-q*200,5,0,7);g.fill();}g.globalAlpha=1;}
"""
SC["C"] = r"""
function frame(t){camT(t,[540,1000,1.1],[540,980,1.3]);sky(__N__);stars(t,40,13);hills('#16143a','#201c4a',1190);road(t,.0);
 house(260,1210,560,520,'#6a5a6e',0,t,.4+.3*Math.sin(t*4));const x=sst(0,5,t);fig({x:lerp(120,380,x),y:1380,s:.8,lean:.05,lL:.3*Math.sin(t*5),lR:-.3*Math.sin(t*5),aL:1.2,aR:-.9,mouth:'smile',t,face:.8,scarf:'#d98a3a'});lantern(lerp(220,480,x),1290,t,.7);
 for(let i=0;i<4;i++){const q=((t*.3+i/4)%1);heart(300+i*140,820-q*200,.4,'#e07a8a',Math.sin(q*3.14)*.8);}}
"""
SC["D"] = r"""
function frame(t){const k=sst(1.2,3.6,t);camT(t,[540,1000,1.25],[540,1010,1.45]);sky(__N__);stars(t,40,14);hills('#16143a','#201c4a',1190);road(t,.0);
 const d=house(260,1210,560,520,'#6a5a6e',k,t,.3+.7*k);fig({x:360,y:1380,s:.85,lean:.07,aL:2.0,aR:.4,mouth:'smile',t,face:.8,scarf:'#d98a3a'});lantern(250,1330,t,.6);
 if(k>.3){const kk=sst(.3,1,k);g.globalAlpha=kk;fig({x:540,y:1380,s:.85,lean:-.04,aL:1.6,aR:-1.6,mouth:'smile',t,face:-.6,scarf:'#e8607a'});g.globalAlpha=1;}
 const kn=Math.max(0,1-(t%1.1)*5);if(t<1.2&&kn>0){g.strokeStyle='rgba(255,230,180,'+kn+')';g.lineWidth=6;g.beginPath();g.arc(470,1060,60+(1-kn)*60,0,7);g.stroke();}}
"""
SC["E"] = r"""
function frame(t){const cl=sst(0,E_DUR,t);camT(t,[540,1000,1.0],[540,1060,1.2]);const c=(a,b,k)=>Math.round(lerp(a,b,k));
 sky([[0,`rgb(${c(0x0e,0x5a,cl)},${c(0x0c,0x80,cl)},${c(0x26,0xc8,cl)})`],[.6,`rgb(${c(0x1c,0xf4,cl)},${c(0x1a,0xb0,cl)},${c(0x46,0x80,cl)})`],[1,'#ffe0a8']]);g.globalAlpha=1-cl;stars(t,40,15);g.globalAlpha=1;sunmoon(lerp(250,760,cl),lerp(330,860,cl),70,'#fff0c0','rgba(255,220,150,.85)');hills('#3a2c5e','#4a3a6e',1190);
 g.fillStyle='#7a5a6a';g.fillRect(0,1180,W,740);g.strokeStyle=OUT;g.lineWidth=LW;g.beginPath();g.moveTo(0,1182);g.lineTo(W,1182);g.stroke();
 g.fillStyle='#8a5a30';g.fillRect(340,1300,400,26);g.strokeRect(340,1300,400,26);g.fillRect(360,1326,24,110);g.fillRect(696,1326,24,110);
 const b=Math.sin(t*1.5)*4;fig({x:400,y:1290,s:.8,sit:true,lean:.05,aL:1.2,aR:.4,mouth:'smile',t,face:.6,scarf:'#d98a3a',bob:b});fig({x:700,y:1290,s:.8,sit:true,lean:-.05,aL:-.4,aR:-1.2,mouth:'smile',t,face:-.6,scarf:'#e8607a',bob:-b});cup(540,1290,t,.9);cup(620,1290,t+1,.9);
 for(let i=0;i<7;i++){const q=((t*.25+i/7)%1);heart(260+((i*137)%560)+Math.sin(t+i)*20,900-q*400,.4+q*.2,'#f29bb0',Math.sin(q*3.14)*.9);}}
"""
for _k in SC: SC[_k]=SC[_k].replace("__N__",N)
TIMES = [("A", 0, 4 * BAR), ("B", 4 * BAR, 6 * BAR), ("C", 6 * BAR, 8 * BAR), ("D", 8 * BAR, 10 * BAR), ("E", 10 * BAR, TOT)]
for n, (k, a, b) in enumerate(TIMES, 1):
    dur = b - a
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>nazm {k}</title></head><body><script>
window.DURATION={dur:.3f}; const E_DUR={dur:.3f};
{LIB}
{SC[k]}
window.seek(0);</script></body></html>"""
    open(f"{out}/lscene{n}.html", "w").write(html); print(n, k, round(a, 2), round(dur, 2))
