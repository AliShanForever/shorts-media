"""Dil Ki Dhun director scenes (Canvas 2D, inked stick-figure look): 'Do Kinare'. usage: nazm_scenes_kinare.py song_vo.json outdir
Reuses the LIB (fig, sky, cloud, heart, bubble, camT...) from nazm_scenes_patang.py."""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "nazm_scenes_patang.py")).read().split("SC = {}")[0])
LIB += r"""
function water(t,y0,c1,c2){const gr=g.createLinearGradient(0,y0,0,1920);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fillRect(-300,y0,W+600,2000-y0);g.strokeStyle=OUT;g.lineWidth=LW;g.beginPath();g.moveTo(-300,y0);g.lineTo(W+300,y0);g.stroke();
 g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=5;g.lineCap='round';for(let r=0;r<9;r++){const yy=y0+60+r*r*9+r*18;for(let i=-1;i<7;i++){const x=((i*230+r*97+t*(30+r*6))%1500)-200;g.beginPath();g.moveTo(x,yy);g.quadraticCurveTo(x+40,yy-12-r,x+90,yy);g.stroke();}}}
function mist(t,y,a,seed){const r=rnd(seed);for(let i=0;i<5;i++){const x=((r()*1400+t*(10+i*4))%1600)-300,w=500+r()*300;const gr=g.createLinearGradient(0,y-60,0,y+60);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.5,`rgba(255,255,255,${a})`);gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(x,y-60+i*40,w,120);}}
function hills(y,c,seed,amp){const r=rnd(seed);g.fillStyle=c;g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(-100,y);for(let x=-100;x<=1200;x+=100){g.lineTo(x,y-amp*(.4+.6*r()));}g.lineTo(1200,y);g.closePath();g.fill();g.stroke();}
function boatBack(x,y){g.fillStyle='#8a5530';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(x-250,y-60);g.lineTo(x+250,y-60);g.lineTo(x+200,y);g.lineTo(x-200,y);g.closePath();g.fill();g.stroke();}
function boatFront(x,y){g.fillStyle='#b9743c';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(x-290,y-70);g.quadraticCurveTo(x,y-40,x+290,y-70);g.lineTo(x+210,y+60);g.quadraticCurveTo(x,y+85,x-210,y+60);g.closePath();g.fill();g.stroke();g.strokeStyle='rgba(60,30,10,.5)';g.lineWidth=4;for(let k=1;k<3;k++){g.beginPath();g.moveTo(x-280+k*20,y-70+k*34);g.quadraticCurveTo(x,y-40+k*30,x+280-k*20,y-70+k*34);g.stroke();}}
function oar(x,y,ang){g.save();g.translate(x,y);g.rotate(ang);g.lineCap='round';g.strokeStyle=OUT;g.lineWidth=16;g.beginPath();g.moveTo(-40,-200);g.lineTo(40,260);g.stroke();g.strokeStyle='#d9b27a';g.lineWidth=7;g.stroke();g.fillStyle='#d9b27a';g.lineWidth=7;g.strokeStyle=OUT;g.beginPath();g.ellipse(44,280,22,55,-.17,0,7);g.fill();g.stroke();g.restore();}
function boat(t,bx,by,o={}){const rk=Math.sin(t*1.6)*.025;g.save();g.translate(bx,by);g.rotate(rk);g.translate(-bx,-by);boatBack(bx,by);
 if(!o.empty){const ra=Math.sin(t*2.2)*(o.row||0);fig({x:bx-110,y:by-6,s:.95,cap:'#2f7fd0',mouth:'smile',aL:-.7+ra*.5,aR:.7-ra*.5,t,face:.5,lean:.05});fig({x:bx+100,y:by-6,s:.95,scarf:'#e8607a',mouth:'smile',aL:o.hold?2.6:.5,aR:o.hold?2.6:.6,t,face:-.5,lean:-.03});}
 if(o.oar!==false)oar(bx+20,by-50,.45+Math.sin(t*2.2)*(o.row||.05)*.5);boatFront(bx,by);g.restore();}
const SK_DAWN=[[0,'#f2a97a'],[.5,'#f7cfa0'],[1,'#cfe3ea']];
"""
SC = {}
SC["A"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,860,1.08]);sky(SK_DAWN);sunmoon(780,930,80,'#fff0c0','rgba(255,200,130,.9)');hills(1010,'#8fa6b8',3,160);water(t,1010,'#a9c9d6','#5f8fa8');mist(t,1000,.5,3);
 boat(t,lerp(1300,540,sst(0,4.5,t)),1230,{empty:true,oar:false});mist(t,1120,.35,9);crow(300+t*20,400,t,1.2);crow(430+t*20,350,t,.9);}
"""
SC["B"] = r"""
function frame(t){camT(t,[540,900,1.0],[540,880,1.12]);sky(SK_DAWN);sunmoon(780,930,80,'#fff0c0','rgba(255,200,130,.9)');hills(1010,'#8fa6b8',3,160);water(t,1010,'#a9c9d6','#5f8fa8');mist(t,1010,.55,3);
 boat(t,540+Math.sin(t*.5)*20,1230,{row:.12});mist(t,1160,.4,5);const hh=sst(2.2,3.2,t);for(let i=0;i<3;i++){const q=((t*.45+i/3)%1);g.globalAlpha=hh*(1-q);heart(430+i*80,760-q*220,.5+q*.3,'#f29bb0');g.globalAlpha=1;}}
"""
SC["C"] = r"""
function frame(t){camT(t,[540,900,1.0],[540,880,1.14]);sky(SK_DAWN);sunmoon(700,930,85,'#fff0c0','rgba(255,200,130,.9)');hills(1010,'#8fa6b8',4,170);water(t,1010,'#a9c9d6','#5f8fa8');mist(t,1000,.35,4);
 for(let i=0;i<4;i++){const q=((t*.5+i/4)%1);g.strokeStyle=`rgba(255,255,255,${.8*(1-q)})`;g.lineWidth=6;g.beginPath();g.ellipse(700,1330,60+q*300,(60+q*300)*.14,0,0,7);g.stroke();}
 boat(t,540,1230,{row:.22});const hh=sst(2.6,3.6,t);heart(200,520-Math.sin(t*2)*12,.9*hh,'#f29bb0');bubble(880,560,110,72,'~');}
"""
SC["D"] = r"""
function frame(t){camT(t,[540,900,1.0],[540,880,1.1]);sky(SK_DAWN);sunmoon(540,960,90,'#fff0c0','rgba(255,200,130,.9)');
 g.fillStyle='#9bbf7a';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(-200,1180);g.lineTo(-200,1000);g.lineTo(150,1000);g.quadraticCurveTo(250,1040,330,1180);g.closePath();g.fill();g.stroke();
 g.beginPath();g.moveTo(1300,1180);g.lineTo(1300,1000);g.lineTo(940,1000);g.quadraticCurveTo(840,1040,760,1180);g.closePath();g.fill();g.stroke();
 tree(60,1010,.7,Math.sin(t)*.04);tree(1010,1010,.7,Math.sin(t+1)*.04);water(t,1180,'#a9c9d6','#5f8fa8');mist(t,1190,.35,6);
 const k=sst(0,6,t);boat(t,lerp(430,640,k),1330,{row:.1});
 const hh=sst(1.5,2.5,t);for(let i=0;i<4;i++){const q=((t*.4+i/4)%1);g.globalAlpha=hh*Math.sin(q*3.14);heart(260+i*170,980-q*200,.45,'#f29bb0');g.globalAlpha=1;}}
"""
SC["E"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,860,1.14]);sky([[0,'#f59a78'],[.5,'#f9c493'],[1,'#d6e6e8']]);sunmoon(540,900,100,'#fff0c0','rgba(255,190,120,.95)');hills(1010,'#8fa6b8',5,150);
 const pu=1+.07*Math.pow(Math.max(0,Math.sin(t*5.2)),3);g.globalAlpha=.5;heart(540,520,5.0*pu,'#ff8aa8');g.globalAlpha=1;water(t,1010,'#a9c9d6','#5f8fa8');mist(t,1010,.3,7);
 boat(t,540,1230,{row:.08,hold:true});heart(540,560,1.0*pu,'#fff0f0');for(let k=0;k<3;k++){const q=((t*.9+k/3)%1);g.strokeStyle=`rgba(255,200,220,${1-q})`;g.lineWidth=6;g.beginPath();g.arc(540,580,60+q*260,0,7);g.stroke();}}
"""
SC["F"] = r"""
function frame(t){const cl=sst(.4,5,t);camT(t,[540,880,1.0],[540,860,1.1]);
 sky([[0,`rgb(${Math.round(lerp(0xf5,0x6a,cl))},${Math.round(lerp(0x9a,0xb4,cl))},${Math.round(lerp(0x78,0xe8,cl))})`],[.6,`rgb(${Math.round(lerp(0xf9,0xcf,cl))},${Math.round(lerp(0xc4,0xe8,cl))},${Math.round(lerp(0x93,0xf0,cl))})`],[1,'#fff0c8']]);
 sunmoon(700,lerp(980,520,cl),90,'#fff0c0','rgba(255,220,150,.9)');hills(1010,'#8fb0a0',6,170);
 g.fillStyle='#9bbf7a';g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();g.moveTo(1300,1250);g.lineTo(1300,1000);g.lineTo(780,1000);g.quadraticCurveTo(700,1100,620,1250);g.closePath();g.fill();g.stroke();hut(880,1010,170,120,'#e2c28f','#b0522f');tree(1030,1010,.6,Math.sin(t)*.04);
 water(t,1130,'#a9c9d6','#5f8fa8');mist(t,1000,.5*(1-cl),8);
 const k=sst(.5,4.8,t);const bx=lerp(300,560,k);if(t<5.2){boat(t,bx,1330,{row:.1*(1-k)+.02,hold:true});}else{boat(t,bx,1330,{empty:true,oar:false});const wk=Math.sin(t*5)*.3;const dx=(t-5.2)*70;fig({x:760+dx*1.1,y:1180,s:.95,cap:'#2f7fd0',mouth:'smile',aL:.5,aR:.6,lL:wk,lR:-wk,t,face:.6});fig({x:880+dx*.9,y:1180,s:.9,scarf:'#e8607a',mouth:'smile',aL:.5,aR:.6,lL:-wk,lR:wk,t,face:.6});}
 for(let i=0;i<6;i++){const q=((t*.3+i/6)%1);g.globalAlpha=Math.sin(q*3.14)*cl;heart(300+((i*151)%560)+Math.sin(t+i)*20,900-q*520,.45+q*.3,'#f29bb0');g.globalAlpha=1;}}
"""
TIMES = [("A", 0, 2 * BAR), ("B", 2 * BAR, 4 * BAR), ("C", 4 * BAR, 6 * BAR), ("D", 6 * BAR, 8 * BAR), ("E", 8 * BAR, 10 * BAR), ("F", 10 * BAR, TOT)]
for n, (k, a, b) in enumerate(TIMES, 1):
    dur = b - a
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>nazm {k}</title></head><body><script>
window.DURATION={dur:.3f}; const E_DUR={dur:.3f};
{LIB}
{SC[k]}
window.seek(0);</script></body></html>"""
    open(f"{out}/kscene{n}.html", "w").write(html); print(n, k, round(a, 2), round(dur, 2))
