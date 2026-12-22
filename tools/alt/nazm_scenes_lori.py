"""Dil Ki Dhun director scenes (Canvas 2D, inked stick-figure look): 'Neend Aa Ja'. usage: nazm_scenes_lori.py song_vo.json outdir
Reuses the LIB (fig, sky, cloud, heart, bubble, camT...) from nazm_scenes_patang.py."""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "nazm_scenes_patang.py")).read().split("SC = {}")[0])
LIB += r"""
function diya(x,y,t,s=1){const f=Math.sin(t*9)*.08+Math.sin(t*13)*.05;const gl=g.createRadialGradient(x,y-40*s,5,x,y-40*s,260*s);gl.addColorStop(0,'rgba(255,200,110,.75)');gl.addColorStop(1,'rgba(255,170,60,0)');g.fillStyle=gl;g.fillRect(x-300*s,y-300*s,600*s,600*s);
 g.fillStyle='#c8683a';g.lineWidth=7;g.strokeStyle=OUT;g.beginPath();g.moveTo(x-46*s,y-14*s);g.quadraticCurveTo(x,y+34*s,x+46*s,y-14*s);g.closePath();g.fill();g.stroke();
 g.save();g.translate(x,y-14*s);g.scale(1+f,1-f);g.fillStyle='#ffd36a';g.beginPath();g.moveTo(0,-70*s);g.quadraticCurveTo(24*s,-36*s,0,-4*s);g.quadraticCurveTo(-24*s,-36*s,0,-70*s);g.fill();g.fillStyle='#fff3c0';g.beginPath();g.ellipse(0,-30*s,8*s,18*s,0,0,7);g.fill();g.restore();}
function charpai(x,y,w){g.lineWidth=LW;g.strokeStyle=OUT;g.fillStyle='#b9743c';g.fillRect(x-w/2,y-60,w,20);g.strokeRect(x-w/2,y-60,w,20);[x-w/2+14,x+w/2-14].forEach(lx=>{g.fillRect(lx-10,y-40,20,70);g.strokeRect(lx-10,y-40,20,70);});
 g.fillStyle='#e8cf9a';g.fillRect(x-w/2+10,y-90,w-20,30);g.strokeRect(x-w/2+10,y-90,w-20,30);g.strokeStyle='rgba(120,70,30,.5)';g.lineWidth=4;for(let i=1;i<10;i++){g.beginPath();g.moveTo(x-w/2+10+i*(w-20)/10,y-90);g.lineTo(x-w/2+10+i*(w-20)/10,y-60);g.stroke();}}
function baby(x,y,s,sleep,t){g.save();g.translate(x,y);g.rotate(Math.sin(t*1.8)*.05);g.fillStyle='#f6e6c8';g.lineWidth=8*s;g.strokeStyle=OUT;g.beginPath();g.ellipse(0,0,62*s,44*s,0,0,7);g.fill();g.stroke();g.fillStyle='#fffaf0';g.beginPath();g.arc(-32*s,-4*s,28*s,0,7);g.fill();g.stroke();
 g.fillStyle=OUT;g.lineWidth=4*s;if(sleep){g.beginPath();g.moveTo(-44*s,-6*s);g.lineTo(-34*s,-2*s);g.moveTo(-28*s,-2*s);g.lineTo(-20*s,-6*s);g.stroke();}else{g.beginPath();g.arc(-40*s,-6*s,4*s,0,7);g.arc(-24*s,-6*s,4*s,0,7);g.fill();}g.restore();}
function courtyard(t,night){const gy=1180;g.fillStyle='#4a3a5e';g.fillRect(0,gy-420,W,420);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(-10,gy-420,W+20,420);g.fillStyle='#3a2e4e';for(let i=0;i<5;i++){g.fillRect(i*230-20,gy-420,18,420);}
 g.fillStyle='#2a2240';g.fillRect(100,gy-330,200,330);g.strokeRect(100,gy-330,200,330);g.fillStyle='rgba(255,210,120,.35)';g.fillRect(120,gy-310,160,290);
 const gr=g.createLinearGradient(0,gy,0,1920);gr.addColorStop(0,'#6a5a72');gr.addColorStop(1,'#3a3050');g.fillStyle=gr;g.fillRect(0,gy,W,H-gy);g.beginPath();g.moveTo(0,gy);g.lineTo(W,gy);g.stroke();}
"""
SC = {}
SC["A"] = r"""
function frame(t){camT(t,[540,860,1.0],[540,860,1.1]);sky([[0,'#1a1840'],[.6,'#2e2a5e'],[1,'#4a3a7a']]);stars(t,60,4);sunmoon(800,380,70,'#fff6d0','rgba(255,240,190,.8)');courtyard(t,1);charpai(560,1230,520);diya(250,1180,t,1.0);}
"""
SC["B"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,860,1.12]);sky([[0,'#1a1840'],[.6,'#2e2a5e'],[1,'#4a3a7a']]);stars(t,70,5);sunmoon(820,360,70,'#fff6d0','rgba(255,240,190,.8)');courtyard(t,1);charpai(700,1230,480);
 const r=fig({x:420,y:1180,s:1.05,lean:.04,scarf:'#e8607a',mouth:'smile',aL:1.5,aR:-1.3,t,face:.4,bob:Math.sin(t*1.8)*4});baby(r.hip[0]+10,r.hip[1]-45,1.0,false,t);diya(200,1180,t,.9);
 const k=sst(2.5,4,t);for(let i=0;i<4;i++){const q=((t*.4+i/4)%1);g.globalAlpha=k*Math.sin(q*3.14);heart(300+i*120,820-q*240,.4,'#f29bb0');g.globalAlpha=1;}}
"""
SC["C"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,900,1.15]);sky([[0,'#1a1840'],[.6,'#2e2a5e'],[1,'#4a3a7a']]);stars(t,70,6);const mk_=sst(1,6,t);sunmoon(lerp(820,560,mk_),lerp(360,760,mk_),lerp(70,90,mk_),'#fff6d0','rgba(255,240,190,.85)');courtyard(t,1);
 const r=fig({x:480,y:1180,s:1.05,lean:.05,scarf:'#e8607a',mouth:'smile',aL:1.5,aR:-1.3,t,face:.3,bob:Math.sin(t*1.8)*4});baby(r.hip[0]+10,r.hip[1]-45,1.0,false,t);diya(180,1180,t,1.0);
 g.strokeStyle='rgba(255,255,255,.5)';g.lineWidth=5;g.lineCap='round';for(let i=0;i<4;i++){const y=1000+i*50,x=((t*140+i*200)%1400)-200;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+60,y-20,x+130,y);g.stroke();}}
"""
SC["D"] = r"""
function frame(t){camT(t,[540,900,1.0],[540,880,1.12]);sky([[0,'#1a1840'],[.6,'#2e2a5e'],[1,'#4a3a7a']]);stars(t,80,7);sunmoon(560,740,90,'#fff6d0','rgba(255,240,190,.9)');courtyard(t,1);
 const rk=Math.sin(t*1.8)*.05;g.save();g.translate(540,1180);g.rotate(rk);g.translate(-540,-1180);
 const r=fig({x:520,y:1180,s:1.05,lean:.05,scarf:'#e8607a',mouth:'smile',aL:1.5,aR:-1.3,t,face:.3});baby(r.hip[0]+10,r.hip[1]-45,1.0,true,t);g.restore();diya(180,1180,t,1.0);
 for(let i=0;i<6;i++){const q=((t*.3+i/6)%1);g.globalAlpha=Math.sin(q*3.14);g.fillStyle='#fff6c9';g.font='bold 70px sans-serif';g.fillText('z',620+i*30+Math.sin(t+i)*20,1000-q*500);g.globalAlpha=1;}}
"""
SC["E"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,860,1.12]);sky([[0,'#1a1840'],[.6,'#3e2e6e'],[1,'#7a4a7a']]);stars(t,60,8);sunmoon(300,420,70,'#fff6d0','rgba(255,240,190,.8)');courtyard(t,1);
 const r=fig({x:520,y:1180,s:1.05,lean:.05,scarf:'#e8607a',mouth:'smile',aL:1.5,aR:-1.3,t,face:.3,bob:Math.sin(t*1.8)*3});baby(r.hip[0]+10,r.hip[1]-45,1.0,true,t);diya(220,1180,t,1.1);
 const cl=sst(0,6,t);g.globalAlpha=.4*cl;g.fillStyle='#ffb070';g.fillRect(0,1000,W,180);g.globalAlpha=1;for(let i=0;i<3;i++){const q=((t*.35+i/3)%1);g.globalAlpha=Math.sin(q*3.14);heart(700+i*60,900-q*300,.45,'#f29bb0');g.globalAlpha=1;}}
"""
SC["F"] = r"""
function frame(t){const cl=sst(.5,7,t);camT(t,[540,880,1.0],[540,860,1.1]);
 sky([[0,`rgb(${Math.round(lerp(0x1a,0x6a,cl))},${Math.round(lerp(0x18,0xa0,cl))},${Math.round(lerp(0x40,0xe0,cl))})`],[.6,`rgb(${Math.round(lerp(0x3e,0xf9,cl))},${Math.round(lerp(0x2e,0xc4,cl))},${Math.round(lerp(0x6e,0x93,cl))})`],[1,'#ffd9a0']]);
 if(cl<.8){g.globalAlpha=1-cl;stars(t,50,9);g.globalAlpha=1;}sunmoon(lerp(300,740,cl),lerp(420,760,cl),80,cl<.5?'#fff6d0':'#fff0c0','rgba(255,220,150,.9)');courtyard(t,1-cl);
 const r=fig({x:520,y:1180,s:1.05,lean:.04,scarf:'#e8607a',mouth:'smile',aL:1.5,aR:-1.3,t,face:.4});baby(r.hip[0]+10,r.hip[1]-45,1.0,true,t);diya(220,1180,t,1.0);
 for(let i=0;i<6;i++){const q=((t*.3+i/6)%1);g.globalAlpha=Math.sin(q*3.14);heart(300+((i*151)%560)+Math.sin(t+i)*20,900-q*520,.45+q*.3,'#f29bb0');g.globalAlpha=1;}}
"""
TIMES = [("A", 0, 2 * BAR), ("B", 2 * BAR, 4 * BAR), ("C", 4 * BAR, 6 * BAR), ("D", 6 * BAR, 8 * BAR), ("E", 8 * BAR, 10 * BAR), ("F", 10 * BAR, TOT)]
for n, (k, a, b) in enumerate(TIMES, 1):
    dur = b - a
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>nazm {k}</title></head><body><script>
window.DURATION={dur:.3f}; const E_DUR={dur:.3f};
{LIB}
{SC[k]}
window.seek(0);</script></body></html>"""
    open(f"{out}/lscene{n}.html", "w").write(html); print(n, k, round(a, 2), round(dur, 2))
