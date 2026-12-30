// whatif: the approved 5 s landscape demo (01). load() once, then the exported parts draw on any context; frame(t) draws the whole 1920x1080 demo on the world canvas X.
import{PI,clamp,lerp,ss,back,rng,cv as cv_,spl,fs,blob,curve,poly,ell,rr,limb,hull,lin,rad,at,noiseTex}from'./s2.js';
const W=1920,H=1080,cv=(w=W,h=H)=>cv_(w,h),X=cv();
// WHAT IF style: polished 2D cartoon, yellow hoodie man + woman, rain
const O='#1d1526';let bg,rainR=rng(4),drops=[],crowd;
const load=()=>{const x=cv();bg=x.c;x.fillStyle=lin(x,0,0,0,760,[0,'#1c1b4b'],[.55,'#4b3a86'],[1,'#b56a9a']);x.fillRect(0,0,W,H);const R=rng(9);
 for(let k=0;k<2;k++)for(let a=-40;a<W;){const w=130+R()*130,h=(k?300:470)+R()*170,y=790-h;x.fillStyle=k?'#2b2760':'#3a3278';x.fillRect(a,y,w,h);if(k){x.fillStyle='rgba(255,255,255,.05)';x.fillRect(a,y,w*.18,h)}for(let i=0;i<w-40;i+=36)for(let j=24;j<h-50;j+=46)if(R()<(k?.45:.2)){x.fillStyle=k?(R()<.7?'#ffd37a':'#ff9f7a'):'rgba(255,211,122,.45)';x.fillRect(a+16+i,y+j,18,25)}a+=w+(k?14:0)}
 // shop with awning (right) 
 rr(x,1370,300,520,500,8,'#5a2f4f',O,7);x.fillStyle=lin(x,0,430,0,790,[0,'#ffe2a0'],[1,'#ffb45e']);x.fillRect(1410,440,300,250);fs((x.beginPath(),x.rect(1410,440,300,250),x),null,O,7);x.fillRect(1745,430,110,370);x.beginPath();x.rect(1745,430,110,370);fs(x,null,O,7);curve(x,[[1560,440],[1560,690]],O,6);for(let i=0;i<4;i++){ell(x,1450+i*70,668,24,20,['#e25b5b','#fff1d8','#7fc4a0','#e8a34c'][i],O,5)}
 for(let i=0;i<9;i++){x.beginPath();x.moveTo(1350+i*62,350);x.lineTo(1412+i*62,350);x.lineTo(1412+i*62,430);x.arc(1381+i*62,430,31,0,PI);x.closePath();fs(x,i%2?'#fff1e0':'#ef5a6f',O,6)}
 // pavement
 x.fillStyle=lin(x,0,785,0,H,[0,'#4d4488'],[1,'#231f4f']);x.fillRect(0,790,W,300);curve(x,[[0,790],[W,790]],O,7);x.fillStyle='#6d62ad';x.fillRect(0,794,W,16);
 x.save();x.globalAlpha=.34;x.filter='blur(9px)';x.fillStyle='#ffc46b';x.fillRect(1420,815,280,190);x.fillRect(1750,815,100,230);for(let i=0;i<14;i++){x.fillStyle=i%3?'#ffd37a':'#ff8fa0';x.fillRect(40+i*92,820+R()*40,24,60+R()*130)}x.fillRect(270,820,60,240);x.restore();
 for(let i=0;i<7;i++)ell(x,120+i*290+R()*80,870+(i%3)*75,120,13,'rgba(190,180,255,.16)');
 // lamp
 limb(x,[[300,800],[300,190],[345,130],[410,130]],14,'#4a4470',O,5);poly(x,[[385,128],[450,128],[475,170],[360,170]],'#4a4470',O,6);x.fillStyle='#fff3b8';x.fillRect(372,172,92,12);x.save();x.globalCompositeOperation='lighter';x.fillStyle=lin(x,0,180,0,860,[0,'rgba(255,225,140,.42)'],[1,'rgba(255,200,120,0)']);x.beginPath();x.moveTo(372,184);x.lineTo(464,184);x.lineTo(760,860);x.lineTo(80,860);x.fill();x.fillStyle=rad(x,418,185,260,[0,'rgba(255,230,160,.5)'],[1,'rgba(255,200,120,0)']);x.fillRect(100,-80,640,560);x.restore();
 for(let i=0;i<260;i++)drops.push([rainR()*2300-100,rainR(),.6+rainR()*.8,rainR()])};
function shade(x,path,f){x.save();x.beginPath();path();x.clip();f();x.restore()}
function eyes(x,cx,cy,g,r,o,lx,ly,lash){for(const s of[-1,1]){const a=cx+s*g;if(o<.15){curve(x,[[a-r,cy],[a,cy+r*.55],[a+r,cy]],O,7)}else{ell(x,a,cy,r*.82,r*1.12*o,'#fff',O,5);x.save();x.beginPath();x.ellipse(a,cy,r*.82,r*1.12*o,0,0,7);x.clip();ell(x,a+lx*r*.4,cy+ly*r*.4,r*.52,r*.66,'#3a2140');ell(x,a+lx*r*.4-r*.17,cy+ly*r*.4-r*.25,r*.18,null,'#fff');x.restore();if(lash)for(let i=0;i<3;i++)curve(x,[[a+s*r*(.45+i*.18),cy-r*(1.02-i*.25)*o],[a+s*r*(.8+i*.25),cy-r*(1.35-i*.33)*o]],O,5)}}}
function man(x,t,px){const wk=1-ss(1.35,1.6,t),ph=t*9,bob=Math.abs(Math.sin(ph))*12*wk,wet=ss(2,3,t),give=ss(1.55,2.05,t),shiv=ss(2.7,3,t)*Math.sin(t*70)*2.5;at(x,px+shiv,930-bob,1,0,x=>{
 ell(x,0,bob+6,120,15,'rgba(15,8,40,.4)');
 for(const s of[-1,1]){const q=Math.sin(ph+(s>0?PI:0))*wk*34,l=Math.max(0,Math.cos(ph+(s>0?PI:0)))*18*wk;limb(x,[[s*36,-120],[s*38+q*.4,-60],[s*40+q,-16-l+bob]],46,'#38509a',O,6);rr(x,s*40+q-32,-28-l+bob,78,32,[16,22,8,8],'#f4f0f8',O,6)}
 // body
 const body=()=>spl(x,[[-92,-300],[-60,-345],[0,-355],[60,-345],[92,-300],[116,-190],[104,-104],[0,-88],[-104,-104],[-116,-190]],true);
 limb(x,[[-84,-300],[-128,-225],[-108,-150]],46,'#f5b91c',O,6);ell(x,-106,-138,24,22,'#fff',O,6);
 x.beginPath();body();fs(x,'#ffd02e',O,7);shade(x,body,()=>{x.fillStyle='#e79f16';x.beginPath();x.ellipse(-150,-190,95,220,0,0,7);x.fill();x.fillStyle='#ffe77e';x.beginPath();x.ellipse(118,-280,42,70,0,0,7);x.fill();x.globalAlpha=wet*.35;x.fillStyle='#b8720c';x.fillRect(-140,-360,280,120)});x.beginPath();body();fs(x,null,O,7);
 x.beginPath();x.moveTo(-58,-175);x.lineTo(58,-175);x.lineTo(74,-118);x.lineTo(-74,-118);x.closePath();fs(x,'#f5b91c',O,5);blob(x,[[-80,-330],[0,-372],[80,-330],[56,-296],[0,-284],[-56,-296]],'#f0ae18',O,6);curve(x,[[-22,-292],[-26,-236]],'#fff',7);curve(x,[[22,-292],[25,-242]],'#fff',7);
 // head
 at(x,0,-440,1,.05*Math.sin(t*3)+.05*give,x=>{const hd=()=>x.arc(0,0,122,0,7);x.beginPath();hd();fs(x,'#fff',O,8);shade(x,hd,()=>{x.fillStyle='#d9d3ee';x.beginPath();x.arc(28,-24,140,0,7);x.rect(300,-200,-600,500);x.fill('evenodd')});x.beginPath();hd();fs(x,null,O,8);
  const d=wet*16;curve(x,[[-4,-120],[8,-160+d*1.4],[42,-164+d*2.4],[46,-136+d*2],[28,-134+d]],O,13);
  const bl=Math.abs(t-1.1)<.08||Math.abs(t-3)<.08?0:1,hp=ss(3.1,3.35,t);eyes(x,34,-2,42,25,hp>.6?.05:bl,.8,-.15);for(const s of[-1,1])curve(x,[[34+s*42-20,-48-hp*8+(s>0?-3:3)],[34+s*42,-58-hp*10],[34+s*42+20,-48-hp*8]],O,9);
  ell(x,-38,34,21,12,`rgba(255,120,140,${.35+.5*hp})`);ell(x,104,34,13,12,`rgba(255,120,140,${.35+.5*hp})`);
  if(hp<.5)curve(x,[[8,44],[36,58],[66,42]],O,8);else{x.beginPath();x.moveTo(0,40);x.quadraticCurveTo(36,52,72,38);x.quadraticCurveTo(64,88,36,88);x.quadraticCurveTo(6,86,0,40);fs(x,'#7a1f3d',O,7);ell(x,37,76,17,8,'#ff7f8f')}
  if(wet>.3)for(let i=0;i<4;i++){const u=(t*1.3+i*.27)%1;ell(x,[-86,-46,10,92][i],-60+u*140,6,11,`rgba(120,200,255,${.95*wet*(1-u)})`,`rgba(29,21,38,${wet*(1-u)})`,3)}});
 // umbrella + arm
 const ux=lerp(158,330,give),uy=lerp(-560,-640,give),hx=lerp(176,205,give),hy=lerp(-262,-330,give),an=lerp(.02,.1,give)+Math.sin(ph)*.03*wk;
 at(x,ux,uy,1,an,x=>{curve(x,[[0,-10],[hx-ux,hy-uy+70]],O,17);curve(x,[[0,-10],[hx-ux,hy-uy+70]],'#c98b52',8);const n=6,rw=265;x.beginPath();x.moveTo(-rw,0);x.bezierCurveTo(-230,-190,230,-190,rw,0);for(let i=n-1;i>=0;i--){const a=-rw+i*2*rw/n;x.quadraticCurveTo(a+rw/n,-34,a,0)}fs(x,'#ef4d63',O,8);x.save();x.clip();x.fillStyle='#c9304f';x.beginPath();x.ellipse(-180,-20,140,170,0,0,7);x.fill();x.fillStyle='#ff8c98';x.beginPath();x.ellipse(110,-125,85,26,.25,0,7);x.fill();x.restore();for(let i=1;i<n;i++){const a=-rw+i*2*rw/n;x.beginPath();x.moveTo(0,-142);x.quadraticCurveTo(a*.85,-105,a,0);fs(x,null,O,5)}curve(x,[[0,-142],[0,-166]],O,12);
  const R=rng(Math.floor(t*15));for(let i=0;i<9;i++){const a=R()*2-1;ell(x,a*225,-140*(1-a*a)-12-R()*14,3.5,null,'rgba(215,235,255,.9)')}});
 limb(x,[[80,-296],[lerp(130,150,give),lerp(-215,-265,give)],[hx,hy]],46,'#ffd02e',O,6);ell(x,hx+4,hy,25,23,'#fff',O,6)})}
function woman(x,t){const cold=1-ss(1.7,2,t),up=ss(1.75,2.1,t),hap=ss(2.5,2.85,t),sv=Math.sin(t*60)*2.4*cold;at(x,1225+sv,930,1,0,x=>{const sk='#f3b48f',sk2='#d98d6c',hr='#5b2b2a',hr2='#7d4035',dr='#d92f4a',dr2='#a81c3c';ell(x,0,6,95,13,'rgba(15,8,40,.4)');
 const w=Math.sin(t*2.2)*7;at(x,-4,-516,1,-.05*up,x=>{blob(x,[[-20,-82],[56,-66],[84,0],[88+w,110],[112+w,205],[60+w,262],[8,232],[-52+w,250],[-86+w,196],[-68,110],[-84,10],[-66,-56]],hr,O,7);curve(x,[[70,40],[70+w,130],[88+w,200]],hr2,11);curve(x,[[-60,60],[-52+w,140],[-66+w,200]],hr2,11)});
 for(const s of[-1,1]){limb(x,[[s*24,-200],[s*25,-100],[s*24,-22]],27,sk,O,6);poly(x,[[s*24-22,-24],[s*24+20,-24],[s*24+16,2],[s*24-46,2]],'#2b2140',O,6)}
 // coat dress
 const d=()=>spl(x,[[-58,-420],[0,-436],[58,-420],[52,-335],[84,-240],[98,-165],[0,-150],[-98,-165],[-84,-240],[-52,-335]],true);x.beginPath();d();fs(x,dr,O,7);shade(x,d,()=>{x.fillStyle=dr2;x.beginPath();x.ellipse(96,-260,62,180,0,0,7);x.fill();x.fillStyle='#f0647a';x.beginPath();x.ellipse(-62,-370,18,50,0,0,7);x.fill()});x.beginPath();d();fs(x,null,O,7);curve(x,[[0,-420],[2,-335],[4,-156]],O,5);rr(x,-55,-338,110,22,6,'#7a1430',O,5);rr(x,-14,-342,28,30,5,'#ffcf5a',O,5);for(let i=0;i<3;i++)ell(x,16,-398+i*26+(i==2?90:0),5,null,'#ffcf5a',O,3);
 limb(x,[[0,-440],[-2,-466]],30,sk2,O,6);blob(x,[[-52,-428],[-10,-410],[0,-396],[14,-410],[54,-428],[28,-446],[-26,-446]],dr2,O,6);
 // arms: hugging self -> hands at heart
 const e=up;limb(x,[[52,-404],[86,-340],[lerp(8,22,e),lerp(-340,-372,e)]],32,dr2,O,6);ell(x,lerp(-4,10,e),lerp(-340,-378,e),17,15,sk,O,5);limb(x,[[-52,-404],[-86,-338],[lerp(-6,-20,e),lerp(-322,-366,e)]],32,dr,O,6);ell(x,lerp(8,-8,e),lerp(-322,-374,e),17,15,sk,O,5);
 at(x,-4,-528,1,-.05*up-.03*Math.sin(t*2),x=>{const f=()=>spl(x,[[-60,-34],[0,-72],[60,-34],[56,20],[26,58],[-6,68],[-36,54],[-58,18]],true);x.beginPath();f();fs(x,sk,O,7);shade(x,f,()=>{x.fillStyle='#e79c78';x.beginPath();x.ellipse(66,14,28,84,0,0,7);x.fill();x.fillStyle='rgba(120,50,60,.25)';x.fillRect(-80,-80,160,46)});
  const bl=Math.abs(t-.8)<.07||Math.abs(t-2.3)<.07?0:1;eyes(x,-10,2,27,17,hap>.75&&t>4.1?.05:bl*lerp(.72,1.05,up),lerp(-.5,-.8,up),lerp(.6,-.35,up),1);for(const s of[-1,1])curve(x,[[-10+s*27-13,-28-up*6+(s<0?-cold*-4:-cold*8)],[-10+s*27+2,-33-up*7],[-10+s*27+15,-28-up*6+(s<0?-cold*8:cold*4)]],hr,7);curve(x,[[-14,14],[-20,24],[-12,27]],sk2,5);
  for(const s of[-1,1])ell(x,-10+s*38,27,12,8,`rgba(240,80,100,${.25+.6*hap})`);if(hap<.4)curve(x,cold>.5?[[-26,45],[-18,41],[-10,46],[-1,41]]:[[-22,42],[-11,45],[0,42]],'#a8324a',6);else{x.beginPath();x.moveTo(-30,38);x.quadraticCurveTo(-10,46,12,36);x.quadraticCurveTo(4,58,-10,58);x.quadraticCurveTo(-26,56,-30,38);fs(x,'#fff','#8f2440',6)}
  blob(x,[[-62,-20],[-66,-60],[-20,-92],[44,-82],[76,-30],[70,30],[54,-8],[30,-42],[4,-54],[-30,-44]],hr,O,7);curve(x,[[-40,-62],[6,-76],[50,-48]],hr2,9)})})}
function rain(x,t,a,front){x.save();x.strokeStyle=`rgba(200,220,255,${a})`;drops.forEach(([a,b,s,r],i)=>{if((i%3==0)!=front)return;const y=((b+t*1.5*s)%1)*1250-90,X0=a-y*.13;const ux=lerp(640,1130,ss(1.55,2.05,t));if(!front&&t>.0&&X0>manX(t)+umx(t)-240&&X0<manX(t)+umx(t)+240&&y>300)return;x.lineWidth=front?4:2.5;x.beginPath();x.moveTo(X0,y);x.lineTo(X0-8*s,y+58*s);x.stroke()});x.restore()}
const manX=t=>lerp(-230,850,1-Math.pow(1-clamp(t/1.6),1.6)),umx=t=>lerp(158,330,ss(1.55,2.05,t));
const frame=t=>{const x=X;x.setTransform(1,0,0,1,0,0);const z=1+.13*ss(1.5,3.6,t),cx=1030,cy=520;x.save();x.translate(cx,cy);x.scale(z,z);x.translate(-cx,-cy);x.drawImage(bg,0,0);rain(x,t,.35,false);
 const R=rng(Math.floor(t*12)+7);x.strokeStyle='rgba(215,225,255,.6)';x.lineWidth=3;for(let i=0;i<30;i++){const a=R()*W,b=830+R()*240,r=5+R()*13;x.beginPath();x.ellipse(a,b,r,r*.3,0,0,7);x.stroke()}
 woman(x,t);man(x,t,manX(t));
 const h=back((t-3.15)/.4);if(h>0)for(let i=0;i<3;i++){const u=clamp((t-3.15-i*.22)/1.7),q=back((t-3.15-i*.22)/.35);if(q<=0)continue;at(x,1015+[0,96,-92][i]+Math.sin(t*3+i)*9,400-u*110-[20,-30,-10][i],q*[1.15,.62,.5][i],Math.sin(t*4+i)*.12,x=>{x.beginPath();x.moveTo(0,34);x.bezierCurveTo(-70,-14,-34,-58,0,-22);x.bezierCurveTo(34,-58,70,-14,0,34);fs(x,'#ff4f73',O,8);ell(x,-19,-20,8,6,'#ffc2cf',null,0,-.6)})}
 rain(x,t,.55,true);x.restore();x.fillStyle=rad(x,W/2,H/2,1150,[.55,'rgba(10,5,40,0)'],[1,'rgba(10,5,40,.55)']);x.fillRect(0,0,W,H)};

export{load,frame,X,man,woman,rain,eyes,manX};
