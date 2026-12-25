// knights: the approved 5 s landscape demo (06). load() once, then the exported parts draw on any context; frame(t) draws the whole 1920x1080 demo on the world canvas X.
import{PI,clamp,lerp,ss,back,rng,cv as cv_,spl,fs,blob,curve,poly,ell,rr,limb,hull,lin,rad,at,noiseTex}from'./s2.js';
const W=1920,H=1080,cv=(w=W,h=H)=>cv_(w,h),X=cv();
// flat 2D stick figure, medieval meme-face knights
const O='#15130f';let far,R0=rng(5);
const load=()=>{};
function castle(x){x.fillStyle='#b9b3a4';rr(x,-190,-190,380,190,0,'#c4bdac',O,7);for(const [a,w,h] of[[-240,110,300],[130,110,300],[-60,120,360]]){rr(x,a,-h,w,h,0,'#d2cbb9',O,7);for(let i=0;i<3;i++)rr(x,a-6+i*(w-12)/2.4,-h-26,w/4,30,0,'#d2cbb9',O,6);rr(x,a+w/2-11,-h+60,22,46,11,'#4a443a',O,5)}rr(x,-36,-100,72,100,[36,36,0,0],'#6b4a2c',O,7);curve(x,[[0,-385],[0,-470]],O,7);poly(x,[[2,-470],[78,-446],[2,-420]],'#d8342c',O,6)}
function hut(x,c){rr(x,-90,-110,180,110,0,'#f0dfb8',O,7);poly(x,[[-125,-100],[0,-205],[125,-100]],c,O,7);rr(x,-26,-70,52,70,[20,20,0,0],'#7a5230',O,6);rr(x,42,-82,32,32,3,'#7ec8e6',O,5)}
function tree(x){limb(x,[[0,0],[0,-80]],20,'#8a5a32',O,6);blob(x,[[-70,-90],[-80,-150],[-30,-205],[30,-208],[82,-150],[66,-88],[0,-74]],'#4c9a3f',O,7);curve(x,[[-40,-150],[-16,-172]],'#79c163',10)}
function helm(x){ // norman/viking helmet with gold
 x.beginPath();x.moveTo(-62,-14);x.bezierCurveTo(-62,-80,-20,-108,0,-122);x.bezierCurveTo(20,-108,62,-80,62,-14);x.closePath();fs(x,'#aab4bf',O,7);x.save();x.clip();x.fillStyle='#8a95a3';x.fillRect(-70,-130,40,130);x.restore();rr(x,-68,-28,136,24,7,'#f2b82e',O,6);for(let i=-2;i<3;i++)ell(x,i*25,-16,4,null,O);rr(x,-9,-118,18,92,6,'#f2b82e',O,6);rr(x,4,-10,17,46,7,'#f2b82e',O,6)}
function face(x,m){ // m: smug|shock|dizzy
 ell(x,0,0,58,null,'#fff',O,7);
 if(m=='smug'){for(const s of[0,1]){x.beginPath();x.ellipse(-6+s*40,-2,15,12,0,0,PI);x.closePath();fs(x,'#fff',O,5);ell(x,0+s*38,4,5,null,O);curve(x,[[-26+s*42,-8],[14+s*36,-6]],O,8)}curve(x,[[-8,30],[20,36],[44,20]],O,7);curve(x,[[40,14],[50,22]],O,6)}
 else if(m=='shock'){for(const s of[0,1]){ell(x,-8+s*40,0,17,20,'#fff',O,5);ell(x,-6+s*40,2,5,null,O)}ell(x,14,36,14,17,'#5a1420',O,6)}
 else{for(const s of[0,1])for(const q of[1,-1])curve(x,[[-18+s*38,-10*q],[4+s*38,10*q]],O,7);curve(x,[[-16,34],[-4,28],[8,36],[20,28],[34,35]],O,7)}}
function rider(x,ph,m,col,arms){ // seated origin at hip
 curve(x,[[0,0],[34,42],[20,92]],O,13);curve(x,[[20,92],[46,94]],O,13);curve(x,[[0,0],[4,-60],[2,-118]],O,14);
 blob(x,[[-4,-112],[-70-Math.sin(ph)*16,-70],[-120-Math.cos(ph)*18,-20+Math.sin(ph)*12],[-66,-6],[-8,-30]],col,O,7);
 if(arms){curve(x,[[2,-104],[-50,-150],[-70,-205+Math.sin(ph*3)*10]],O,12);curve(x,[[2,-104],[60,-140],[86,-190-Math.sin(ph*3)*10]],O,12)}else{curve(x,[[86,-60],[150,-62],[238,-54]],'#c22d25',7);curve(x,[[2,-104],[48,-72],[92,-66]],O,12);curve(x,[[2,-104],[30,-58],[86,-58]],O,12)}
 at(x,6,-172,1,Math.sin(ph)*.05,x=>{face(x,m);helm(x)})}
function horse(x,ph,am,c,c2,mood){const b=0;const leg=(px,o,f)=>{const s=Math.sin(ph+o)*am,l=Math.max(0,Math.cos(ph+o))*am;const kx=px+s*52,ky=-72-l*18,fx=kx+s*26-l*52,fy=-6-l*34;limb(x,[[px,-140],[kx,ky],[fx,fy]],20,f,O,6);rr(x,fx-15,fy-8,32,19,5,'#3a2a1c',O,5)};
 leg(-92,.6,c2);leg(86,2.4,c2);
 blob(x,[[-140,-190],[-190-Math.sin(ph)*14,-176],[-232,-120+Math.cos(ph)*14],[-196,-96],[-176,-140],[-140,-158]],'#5a3a20',O,7);
 blob(x,[[-146,-200],[-80,-226],[20,-214],[92,-232],[140,-210],[140,-150],[90,-112],[-20,-116],[-110,-108],[-150,-140]],c,O,8);
 at(x,120,-206,1,mood=='stop'?.16:Math.sin(ph)*.07,x=>{blob(x,[[-30,26],[10,-60],[48,-122],[96,-136],[178,-74],[182,-42],[150,-30],[92,-52],[64,-8],[34,44]],c,O,8);poly(x,[[60,-126],[64,-172],[92,-134]],c,O,7);blob(x,[[-40,8],[-8,-70],[36,-140],[66,-142],[42,-96],[14,-36],[-10,24]],'#5a3a20',O,7);
  if(mood=='smug'){x.beginPath();x.ellipse(104,-94,16,13,0,0,PI);x.closePath();fs(x,'#fff',O,5);ell(x,110,-89,5,null,O);curve(x,[[84,-98],[126,-94]],O,8);x.beginPath();x.moveTo(120,-50);x.quadraticCurveTo(152,-34,180,-52);x.lineTo(176,-36);x.quadraticCurveTo(150,-20,120,-50);fs(x,'#fff',O,5);for(let i=0;i<4;i++)curve(x,[[134+i*11,-46],[134+i*11,-33]],O,3)}else{ell(x,104,-94,mood=='stop'?16:12,mood=='stop'?18:14,'#fff',O,5);ell(x,108,-92,5,null,O);curve(x,[[140,-46],[176,-48]],O,6)}ell(x,168,-66,5,null,O);curve(x,[[124,-28],[138,-106]],'#c22d25',9)});
 leg(-120,PI*.9,c);leg(110,PI+2.1,c);rr(x,-52,-232,96,50,14,'#c22d25',O,7);rr(x,-52,-200,96,14,3,'#f2b82e',O,5)}
const frame=t=>{const x=X;x.setTransform(1,0,0,1,0,0);
 const stop=2.1,cam=t<stop?t*760:stop*760+230*(1-Math.exp(-(t-stop)*5)),run=t<stop?1:Math.exp(-(t-stop)*9),ph=t<stop?t*13:stop*13+(1-Math.exp(-(t-stop)*6))*1.6;
 const cz=ss(3.75,4.05,t),shake=(t>3.3&&t<3.55)?Math.sin(t*120)*9*(3.55-t)/.25:0;x.save();const zx=1180,zy=520;x.translate(W/2,H/2+shake);x.scale(1+cz*.55,1+cz*.55);x.translate(-lerp(W/2,zx,cz),-lerp(H/2,zy+40,cz));
 x.fillStyle='#8fd6f2';x.fillRect(-400,-400,W+800,H+800);ell(x,1600,170,80,null,'#ffe15a',O,7);for(let i=0;i<5;i++){const a=((i*520-cam*.06)%2600+2600)%2600-300;at(x,a,150+(i%2)*110,1,0,x=>blob(x,[[-120,30],[-110,-14],[-60,-26],[-20,-62],[44,-50],[70,-18],[122,-6],[118,32]],'#fff',O,6))}
 const strip=(sp,per,y,f)=>{for(let i=-1;i<5;i++){const a=i*per-((cam*sp)%per);const id=i+Math.floor(cam*sp/per);at(x,a,y,1,0,x=>f(x,((id%4)+4)%4))}};
 strip(.18,980,640,(x,i)=>blob(x,[[-560,120],[-420,-40],[-120,-130],[180,-60],[420,-110],[600,120]],'#9ccf6a',O,7));strip(.26,1500,650,(x)=>castle(x));
 x.fillStyle='#7cbf4d';x.fillRect(-400,640,W+800,900);curve(x,[[-400,640],[W+400,640]],O,7);strip(.55,560,700,(x,i)=>i%2?hut(x,['#c9713a','#a8842f'][i>>1]):tree(x));
 x.fillStyle='#e0bd7c';x.fillRect(-400,800,W+800,180);curve(x,[[-400,800],[W+400,800]],O,7);curve(x,[[-400,980],[W+400,980]],O,7);strip(1,330,0,(x,i)=>{ell(x,80,850+i*22,15,8,'#c79f5c',O,4);curve(x,[[210,1020],[202,994]],O,6);curve(x,[[214,1020],[216,988]],O,6);curve(x,[[218,1020],[230,996]],O,6)});
 // mud puddle, world pos
 const pud=stop*760+230+1480-cam;x.save();ell(x,pud,905,240,46,'#7a4f2a',O,7);ell(x,pud-50,893,80,10,'#a87848');x.restore();
 // back knight keeps trotting (stops too)
 const hop=t=>Math.abs(Math.sin(t))*16;
 at(x,360-ss(stop,stop+.6,t)*70,862-hop(ph+1)*run,.8,0,x=>{horse(x,ph+1,run,'#8d6a48','#6f5238',run<.3?'stop':'');at(x,-6,-226,1,0,x=>rider(x,ph,t>stop+.15?'shock':'smug','#2f66b5'))});
 // hero horse
 const tilt=t>stop?-.0+.16*Math.exp(-(t-stop)*4)*Math.sin((t-stop)*9+.6):0;at(x,860,930-hop(ph)*run,1.12,tilt,x=>{horse(x,ph,run,'#f3efe6','#d6cfc0',t<stop?'':t<3.7?'stop':'smug');if(t<stop+.12)at(x,-6,-226,1,0,x=>rider(x,ph,t>stop-.02?'shock':'smug','#c22d25'))});
 // knight in air
 if(t>=stop+.12){const u=(t-stop-.12)/1.1;if(u<1){const a=lerp(853,pud,u),b=lerp(677,880,u)-4*470*u*(1-u);at(x,a,b,1.12,u*PI*1.05,x=>{x.translate(0,60);rider(x,t*8,'shock','#c22d25',1)})}else{const k=Math.exp(-(u-1)*5),w=Math.sin(t*22)*6*(k+.25);at(x,pud,890,1.12,0,x=>{for(const s of[-1,1]){curve(x,[[s*16,0],[s*30+w,-74],[s*44+w*2*s,-138]],O,13);curve(x,[[s*44+w*2*s,-138],[s*44+w*2*s+30,-146]],O,13)}blob(x,[[-70,8],[-56,-26],[0,-40],[56,-24],[74,8],[0,20]],'#7a4f2a',O,7)});
   at(x,pud-lerp(0,190,ss(1,1.35,u)),880-Math.sin(clamp((u-1)/.35)*PI)*170,.95,-ss(1,1.35,u)*PI*2.1,x=>helm(x));
   if(u<1.45)for(let i=0;i<14;i++){const g=-PI*(i+.5)/14,v=(u-1)/.45,r=v*330;ell(x,pud+Math.cos(g)*r*1.2,880+Math.sin(g)*r+v*v*260,15*(1-v)+3,null,'#7a4f2a',O,5)}}}
 if(run>.05)for(let i=0;i<6;i++){const u=(t*2.4+i/6)%1;ell(x,660-u*150+i*8,935-u*36,(10+u*26),null,`rgba(240,220,170,${(1-u)*run})`,`rgba(21,19,15,${(1-u)*run})`,5)}
 if(t>stop&&t<stop+.5)for(let i=0;i<4;i++)curve(x,[[1090+i*30,600+i*70],[1160+i*34,585+i*74]],O,8);
 x.restore()};

export{load,frame,X,castle,hut,tree,helm,face,rider,horse};
