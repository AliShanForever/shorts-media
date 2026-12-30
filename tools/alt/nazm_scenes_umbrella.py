"""Dil Ki Dhun director scenes (Canvas 2D, inked stick-figure look): 'Ek Chhatri, Do Dil'. usage: nazm_scenes_umbrella.py song_vo.json outdir
Reuses the LIB (fig, sky, cloud, heart, bubble, camT...) from nazm_scenes_patang.py."""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "nazm_scenes_patang.py")).read().split("SC = {}")[0])
LIB += r"""
function rain(t,n,seed,dry,sl=.25,alpha=.7,len=70){const r=rnd(seed);g.save();g.strokeStyle=`rgba(225,235,255,${alpha})`;g.lineWidth=4;g.lineCap='round';
 for(let i=0;i<n;i++){const x0=r()*1500-200,sp=900+r()*600,ph=r(),y=((t*sp+ph*2200)%2200)-200,x=x0+y*sl;
  let skip=false;if(dry)for(const d of dry){if(Math.abs(x-d[0])<d[2]&&y>d[1]-20&&y<d[1]+d[3])skip=true;}
  if(skip)continue;g.beginPath();g.moveTo(x,y);g.lineTo(x+len*sl,y+len);g.stroke();}g.restore();}
function umb(cx,cy,r,c1,c2,tilt=0,closed=false){g.save();g.translate(cx,cy);g.rotate(tilt);g.lineJoin='round';g.lineCap='round';
 g.strokeStyle=OUT;g.lineWidth=11;g.beginPath();g.moveTo(0,-r*.5);g.lineTo(0,r*1.2);g.stroke();
 g.strokeStyle='#8a6a3a';g.lineWidth=5;g.beginPath();g.moveTo(0,-r*.5);g.lineTo(0,r*1.2);g.stroke();
 g.strokeStyle=OUT;g.lineWidth=10;g.beginPath();g.arc(r*.18,r*1.2,r*.18,Math.PI,0,true);g.stroke();
 if(closed){g.fillStyle=c1;g.beginPath();g.moveTo(0,-r*.7);g.quadraticCurveTo(r*.28,-r*.1,r*.1,r*.55);g.lineTo(-r*.1,r*.55);g.quadraticCurveTo(-r*.28,-r*.1,0,-r*.7);g.fill();g.lineWidth=9;g.strokeStyle=OUT;g.stroke();g.restore();return;}
 const n=6;for(let i=0;i<n;i++){const a0=Math.PI+i*Math.PI/n,a1=Math.PI+(i+1)*Math.PI/n;g.beginPath();g.moveTo(0,0);g.arc(0,0,r,a0,a1);g.closePath();g.fillStyle=i%2?c2:c1;g.fill();}
 g.beginPath();g.arc(0,0,r,Math.PI,2*Math.PI);g.lineWidth=11;g.strokeStyle=OUT;g.stroke();
 g.beginPath();for(let i=0;i<=n;i++){const a=Math.PI+i*Math.PI/n;const x=Math.cos(a)*r,y=Math.sin(a)*r;if(i===0)g.moveTo(x,y+0);else g.quadraticCurveTo(Math.cos(a-Math.PI/n/2)*r*.98,Math.sin(a-Math.PI/n/2)*r*.98+r*.16,x,y);}
 g.lineWidth=8;g.stroke();g.beginPath();g.moveTo(0,-r);g.lineTo(0,-r-24);g.stroke();
 for(let i=1;i<n;i++){g.lineWidth=4;g.beginPath();g.moveTo(0,-r*.02);g.lineTo(Math.cos(Math.PI+i*Math.PI/n)*r*.97,Math.sin(Math.PI+i*Math.PI/n)*r*.97);g.stroke();}
 g.restore();}
function bazaar(t,sc,dusk=1){const gy=1180;
 // back buildings
 [[-80,300,640,'#3a3560'],[240,260,720,'#47406e'],[520,300,600,'#352f58'],[820,280,700,'#463f6a']].forEach(([x,w,h,c],i)=>{const xx=((x-sc*.3)%1500+1500)%1500-250;g.fillStyle=c;g.fillRect(xx,gy-h,w,h);g.lineWidth=7;g.strokeStyle=OUT;g.strokeRect(xx,gy-h,w,h);
  for(let k=0;k<3;k++)for(let j=0;j<4;j++){const lit=(i+k+j)%3!==0;g.fillStyle=lit?`rgba(255,214,120,${.55+.3*dusk})`:'#2a2548';g.fillRect(xx+30+k*85,gy-h+50+j*130,52,78);g.lineWidth=4;g.strokeRect(xx+30+k*85,gy-h+50+j*130,52,78);}});
 // wet street
 const gr=g.createLinearGradient(0,gy,0,1920);gr.addColorStop(0,'#5a5a82');gr.addColorStop(1,'#2e2c4c');g.fillStyle=gr;g.fillRect(0,gy,W,H-gy);g.lineWidth=9;g.strokeStyle=OUT;g.beginPath();g.moveTo(0,gy);g.lineTo(W,gy);g.stroke();
 // reflections
 g.save();g.globalAlpha=.25;for(let i=0;i<7;i++){const x=((i*190-sc*.9)%1400+1400)%1400-150;g.fillStyle='#ffd678';g.fillRect(x,gy+30,36,420+Math.sin(t*3+i)*30);}g.restore();
 // hanging bulbs
 g.strokeStyle=OUT;g.lineWidth=5;g.beginPath();g.moveTo(-20,300);g.quadraticCurveTo(540,420,1100,290);g.stroke();
 for(let i=0;i<9;i++){const x=i*125+((-sc*.6)%125),k=x/1080,y=300+Math.sin(k*Math.PI)*105+ (k*-10);const gl=g.createRadialGradient(x,y,2,x,y,70);gl.addColorStop(0,'rgba(255,230,150,.9)');gl.addColorStop(1,'rgba(255,200,100,0)');g.fillStyle=gl;g.fillRect(x-70,y-70,140,140);g.beginPath();g.arc(x,y,13,0,7);g.fillStyle='#fff0b0';g.fill();g.lineWidth=4;g.stroke();}}
function puddle(x,y,w,t,i){g.save();g.fillStyle='rgba(120,140,200,.55)';g.beginPath();g.ellipse(x,y,w,w*.16,0,0,7);g.fill();g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=3;for(let k=0;k<2;k++){const q=((t*.8+i*.37+k*.5)%1);g.globalAlpha=1-q;g.beginPath();g.ellipse(x+Math.sin(i*5)*w*.3,y,w*(.15+q*.5),w*(.15+q*.5)*.16,0,0,7);g.stroke();}g.restore();}
const GC={scarf:'#e8607a'};
"""
SC = {}
SC["A"] = r"""
function frame(t){camT(t,[540,880,1.0],[540,860,1.08]);sky([[0,'#2e2a55'],[.6,'#5a4a86'],[1,'#8a6a9a']]);cloud(150+t*8,300,1.1,'#6a6296');cloud(720-t*6,430,.9,'#6a6296');bazaar(t,t*30);
 const k=sst(0,6,t);const gx=lerp(-120,360,k);const gw=k<1?1:0;
 const r=fig({x:gx,y:1180,s:1,lean:.05,scarf:'#e8607a',mouth:'smile',aL:.5,aR:2.9,lL:Math.sin(t*6)*.3*gw,lR:-Math.sin(t*6)*.3*gw,t,face:.5,bob:0});
 const b=sst(1,6,t);const bx=lerp(1250,820,b);const bw=b<1?1:0;
 fig({x:bx,y:1180,s:.95,cap:'#2f7fd0',mouth:'sad',aL:2.9,aR:2.7,lL:Math.sin(t*12)*.5*bw,lR:-Math.sin(t*12)*.5*bw,bob:-Math.abs(Math.sin(t*12))*8*bw,t,face:-.6});
 umb(r.eR[0],r.eR[1]-95,150,'#d9473a','#f6c23a',.05);rain(t,70,3,[[r.eR[0],r.eR[1]-110,170,520]]);puddle(520,1260,160,t,1);puddle(880,1330,120,t,2);}
"""
SC["B"] = r"""
function frame(t){camT(t,[560,880,1.0],[540,840,1.14]);sky([[0,'#2e2a55'],[.6,'#5a4a86'],[1,'#8a6a9a']]);cloud(150+t*8,300,1.1,'#6a6296');bazaar(t,40+t*6);
 const k=sst(0,5,t);const bx=lerp(840,640,k);
 const r=fig({x:330,y:1180,s:1,lean:.08,scarf:'#e8607a',mouth:'smile',aL:.5,aR:2.9,t,face:.5});
 fig({x:bx,y:1180,s:.95,cap:'#2f7fd0',mouth:'smile',aL:.6,aR:2.7,t,face:-.6});
 umb(r.eR[0],r.eR[1]-95,150,'#d9473a','#f6c23a',.05);rain(t,90,4,[[r.eR[0],r.eR[1]-110,170,520]],.25,.75);puddle(560,1270,170,t,3);
 if(t<2.8){bubble(480,640,100,76,'?');}
 const hh=sst(2.4,3.2,t);for(let i=0;i<3;i++){const q=((t*.5+i/3)%1);g.globalAlpha=hh*(1-q);heart(430+i*50,760-q*220,.5+q*.3,'#f29bb0');g.globalAlpha=1;}}
"""
SC["C"] = r"""
function frame(t){camT(t,[520,860,1.05],[500,820,1.2]);sky([[0,'#2e2a55'],[.6,'#5a4a86'],[1,'#8a6a9a']]);bazaar(t,60+t*6);
 const k=sst(.4,3.4,t);const bx=lerp(760,470,k);
 const r=fig({x:330,y:1180,s:1,lean:.1,scarf:'#e8607a',mouth:'smile',aL:.5,aR:2.9,t,face:.5});
 const b=fig({x:bx,y:1180,s:.95,cap:'#2f7fd0',mouth:'smile',aL:.5,aR:.6,lL:Math.sin(t*6)*.25*(k<1?1:0),lR:-Math.sin(t*6)*.25*(k<1?1:0),t,face:-.5});
 rain(t,90,5,[[r.eR[0]-10,r.eR[1]-110,170,520]],.25,.75);
 const u=umb(r.eR[0],r.eR[1]-95,150,'#d9473a','#f6c23a',.05);
 g.save();g.strokeStyle='rgba(225,235,255,.85)';g.lineWidth=5;g.lineCap='round';for(let i=0;i<5;i++){const x=bx+80+(i%2)*30,y=((t*600+i*180)%700)+700;g.beginPath();g.moveTo(x,y);g.lineTo(x+14,y+60);g.stroke();}g.restore();
 g.fillStyle='rgba(140,170,230,.6)';g.beginPath();g.ellipse(bx+70,1040,16,10,0,0,7);g.fill();puddle(520,1270,170,t,4);
 const hh=sst(2.8,3.6,t);heart(r.eR[0]-30,r.eR[1]-250-Math.sin(t*3)*8,.7*hh,'#f29bb0');}
"""
SC["D"] = r"""
function frame(t){camT(t,[520,860,1.05],[520,830,1.16]);sky([[0,'#33295e'],[.6,'#6a4f92'],[1,'#a8709a']]);bazaar(t,t*55,1);
 const wk=Math.sin(t*5.5)*.3;
 const r=fig({x:400,y:1180,s:1,lean:.1,scarf:'#e8607a',mouth:'smile',aL:.5,aR:2.9,lL:wk,lR:-wk,bob:-Math.abs(wk)*8,t,face:.6});
 const b=fig({x:560,y:1180,s:.95,cap:'#2f7fd0',mouth:'smile',aL:.5,aR:.6,lL:-wk,lR:wk,bob:-Math.abs(wk)*8,t,face:.6});
 rain(t,90,6,[[r.eR[0]-10,r.eR[1]-110,170,520]],.25,.7);
 umb(r.eR[0],r.eR[1]-95,160,'#d9473a','#f6c23a',.05+Math.sin(t*2)*.02);
 for(let i=0;i<7;i++){const q=((t*.35+i/7)%1);g.globalAlpha=Math.sin(q*3.14);heart(300+((i*173)%520)+Math.sin(t+i)*18,980-q*560,.4+q*.3,'#f29bb0');g.globalAlpha=1;}
 puddle(480,1275,180,t,5);puddle(900,1330,120,t,6);}
"""
SC["E"] = r"""
function frame(t){camT(t,[500,800,1.1],[500,760,1.3]);sky([[0,'#33295e'],[.6,'#6a4f92'],[1,'#a8709a']]);bazaar(t,200+t*8,1);
 const pu=1+.07*Math.pow(Math.max(0,Math.sin(t*5.2)),3);const hx=480,hy=520;g.globalAlpha=.55;heart(hx,hy,5.5*pu,'#ff8aa8');g.globalAlpha=1;
 const r=fig({x:400,y:1180,s:1,lean:.1,scarf:'#e8607a',mouth:'smile',aL:.5,aR:2.9,t,face:.6});
 const jp=Math.max(0,Math.sin(t*2.2));const b=fig({x:580,y:1180,s:.95,cap:'#2f7fd0',mouth:'smile',aL:.5,aR:.6,t,face:.5,bob:-jp*50});r.hip;
 rain(t,80,7,[[r.eR[0]-10,r.eR[1]-110,170,520]],.25,.65);
 umb(r.eR[0],r.eR[1]-95,160,'#d9473a','#f6c23a',.05);heart(hx,hy+20,1.0*pu,'#fff0f0');
 for(let k=0;k<3;k++){const q=((t*.9+k/3)%1);g.strokeStyle=`rgba(255,200,220,${1-q})`;g.lineWidth=6;g.beginPath();g.arc(hx,hy+20,60+q*260,0,7);g.stroke();}
 puddle(520,1275,200,t,7);}
"""
SC["F"] = r"""
function frame(t){const cl=sst(.5,5,t);camT(t,[540,860,1.0],[540,860,1.12]);
 sky([[0,`rgb(${Math.round(lerp(0x33,0x6a,cl))},${Math.round(lerp(0x29,0x9a,cl))},${Math.round(lerp(0x5e,0xd8,cl))})`],[.6,`rgb(${Math.round(lerp(0x6a,0xff,cl))},${Math.round(lerp(0x4f,0xb8,cl))},${Math.round(lerp(0x92,0x8a,cl))})`],[1,'#ffd08a']]);
 const sx=lerp(1200,820,cl);sunmoon(sx,1000,90,'#fff0c0','rgba(255,220,150,.9)');
 g.save();g.globalAlpha=sst(2,5,t)*.85;['#e8505a','#f6a23a','#f6e04a','#6ac060','#4a8ad9','#8a5ac0'].forEach((c,i)=>{g.strokeStyle=c;g.lineWidth=26;g.beginPath();g.arc(440,1180,640-i*26,Math.PI*1.04,Math.PI*1.96);g.stroke();});g.restore();
 bazaar(t,300+t*20,1-cl);
 const wk=Math.sin(t*5)*.3*(t>5.2?1:0);const dx=t>5.2?(t-5.2)*50:0;
 const r=fig({x:400+dx,y:1180,s:1,lean:.08,scarf:'#e8607a',mouth:'smile',aL:.5,aR:2.9,lL:wk,lR:-wk,t,face:.6});
 fig({x:560+dx,y:1180,s:.95,cap:'#2f7fd0',mouth:'smile',aL:.5,aR:.6,lL:-wk,lR:wk,t,face:.6});
 if(cl<.98)rain(t,Math.round(80*(1-cl)),8,[[r.eR[0]-10,r.eR[1]-110,170,520]],.25,.7*(1-cl));
 umb(r.eR[0],r.eR[1]-95,160,'#d9473a','#f6c23a',.05);
 for(let i=0;i<6;i++){const q=((t*.3+i/6)%1);g.globalAlpha=Math.sin(q*3.14)*cl;heart(300+((i*151)%560)+Math.sin(t+i)*20,900-q*520,.45+q*.3,'#f29bb0');g.globalAlpha=1;}
 puddle(480,1275,200,t,9);}
"""
TIMES = [("A", 0, 2 * BAR), ("B", 2 * BAR, 4 * BAR), ("C", 4 * BAR, 6 * BAR), ("D", 6 * BAR, 8 * BAR), ("E", 8 * BAR, 10 * BAR), ("F", 10 * BAR, TOT)]
for n, (k, a, b) in enumerate(TIMES, 1):
    dur = b - a
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>nazm {k}</title></head><body><script>
window.DURATION={dur:.3f}; const E_DUR={dur:.3f};
{LIB}
{SC[k]}
window.seek(0);</script></body></html>"""
    open(f"{out}/nscene{n}.html", "w").write(html); print(n, k, round(a, 2), round(dur, 2))
