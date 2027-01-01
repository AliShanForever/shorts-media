const L=require('./lib.js');const {W,H,INK,sm,sh,ln,el,rad,bg,paint,rng,grad,cl,ease,wob,Path2D}=L;
function sky(x,t,o={}){x.drawImage(bg('sky'+(o.k||''),W,H,(g)=>{g.fillStyle=grad(g,0,H*.75,...(o.c||['#0a1030','#16234f','#2f4377','#56648f']));g.fillRect(0,0,W,H);paint(g,W,H,5,260,['#0c1436','#3c5288','#6a7bb0'],.13,420,40)}),0,0);
 if(o.stars!==0){const r=rng(8);for(let i=0;i<150;i++){const a=r(),b=r()*H*.52,c=r();x.globalAlpha=(.35+.5*c)*(.65+.35*Math.sin(t*(1+c*2)+i));el(x,a*W,b,.9+c*2,.9+c*2,'#e8f0ff')}x.globalAlpha=1}
 if(o.moon){const[mx,my,mr]=o.moon;rad(x,mx,my,mr*5,[[0,'rgba(190,210,255,.45)'],[1,'rgba(190,210,255,0)']]);el(x,mx,my,mr,mr,'#eef2f6');el(x,mx-mr*.3,my-mr*.1,mr*.2,mr*.16,'#d2d9e6');el(x,mx+mr*.28,my+mr*.3,mr*.26,mr*.2,'#d6dce8');el(x,mx+mr*.2,my-mr*.42,mr*.12,mr*.1,'#d6dce8')}}
function mist(x,t,y,h,a,col='170,195,235'){for(let i=0;i<5;i++){const X=((i*420+t*(14+i*5))%(W+900))-450;x.save();x.translate(X,y+i%2*h*.3);x.scale(1,h/520);rad(x,0,0,520,[[0,`rgba(${col},${a})`],[1,`rgba(${col},0)`]]);x.restore()}}
function warli(g,X,Y,s,k){g.save();g.translate(X,Y);g.scale(s,s);g.strokeStyle=g.fillStyle='#f3e6cf';g.lineWidth=5;g.lineCap='round';const T=(a,b,c)=>{g.beginPath();g.moveTo(...a);g.lineTo(...b);g.lineTo(...c);g.fill()},l=(...p)=>{g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.stroke()};
 T([-18,-40],[18,-40],[0,-8]);T([0,-10],[15,18],[-15,18]);g.beginPath();g.arc(0,-56,9,0,7);g.fill();l([-16,-38],[-34,-20+k*-30],[-50,-30+k*-26]);l([16,-38],[34,-20+k*-10],[52,-34]);l([-8,18],[-16,38],[-10+k*-14,58]);l([8,18],[18,36],[14+k*10,58]);g.restore()}
// mud house front. door 380..700 x 720..1390
function house(x,o={}){x.drawImage(bg('house',W+300,H,(g,w)=>{g.translate(150,0);
  sh(g,sm([[-150,560,1],[1230,560,1],[1230,1400,1],[-150,1400,1]]),'#c48a58',{lw:6});g.save();g.beginPath();g.rect(-150,560,1380,840);g.clip();g.translate(-150,0);paint(g,w,1400,11,900,['#a86f42','#dba873','#b87d4c','#e6bd8c'],.2,170,26);g.translate(150,0);
  g.fillStyle='#7a3a26';g.fillRect(-150,1220,1380,190);paint(g,1230,1400,3,0,['#000']);g.strokeStyle='#f3e6cf';g.lineWidth=5;g.beginPath();g.moveTo(-150,1214);g.lineTo(1230,1214);g.stroke();for(let i=-150;i<1230;i+=44){g.beginPath();g.moveTo(i,1264);g.lineTo(i+22,1232);g.lineTo(i+44,1264);g.stroke();el(g,i+22,1284,5,5,'#f3e6cf')}
  const r=rng(4);for(let i=0;i<16;i++){const X=r()*1300-120,Y=620+r()*560;ln(g,[[X,Y],[X+20+r()*20,Y+26],[X+14,Y+60+r()*40]],3.5,'#5d3820',.5)}g.restore();
  for(const[a,b,s,k]of[[40,1120,1,0],[125,1120,1,1],[210,1120,1,.4],[850,1130,.9,1],[930,1130,.9,.2],[1010,1130,.9,.8]])warli(g,a,b,s,k);
  // window
  sh(g,sm([[800,800,1],[990,800,1],[990,1000,1],[800,1000,1]]),'#5a3520',{lw:7});g.fillStyle='#150d16';g.fillRect(820,820,150,160);for(let i=0;i<4;i++){g.fillStyle='#7a4a2c';g.fillRect(842+i*34,818,9,164)}
  // door frame + inside
  sh(g,sm([[350,690,1],[730,690,1],[730,1400,1],[350,1400,1]]),'#6e3f22',{sd:[10,10],sa:.4,lw:8});sh(g,sm([[326,650,1],[754,650,1],[754,706,1],[326,706,1]]),'#7d4a29',{sd:[0,-14],sa:.4,lw:7});for(let i=0;i<9;i++){el(g,360+i*45,678,10,10,'#a8683a');el(g,360+i*45,678,4.5,4.5,'#4a2815')}
  g.fillStyle='#21131b';g.fillRect(392,712,296,690);g.fillStyle=grad(g,712,1400,'rgba(70,35,25,0)','rgba(120,60,30,.55)');g.fillRect(392,712,296,690);
  // open door leaf
  sh(g,sm([[392,712,1],[462,742,1],[462,1378,1],[392,1400,1]]),'#84502c',{lw:6,sd:[12,0],sa:.3});ln(g,[[408,760],[448,776]],5);ln(g,[[408,1040],[448,1040]],5);ln(g,[[427,730],[427,1390]],4,INK,.5);
  // mango leaf toran
  for(let i=0;i<11;i++){const X=362+i*36,Y=712+Math.sin(i/10*Math.PI)*14;sh(g,sm([[X,Y,1],[X+13,Y+24],[X,Y+60,1],[X-13,Y+24]]),i%2?'#5b8a3c':'#47742f',{lw:3.5});if(i%2)el(g,X+18,Y+8,10,10,'#e89a2c')}
  // roof tiles
  sh(g,sm([[-150,330,1],[1230,330,1],[1230,600,1],[-150,600,1]]),'#8b452c',{lw:0});for(let j=0;j<5;j++)for(let i=-4;i<28;i++){const X=i*50+(j%2)*25,Y=330+j*54;sh(g,sm([[X,Y,1],[X+50,Y,1],[X+47,Y+52],[X+25,Y+66],[X+3,Y+52]]),['#a8553a','#964a30','#b5623f','#8a4029'][(i*7+j*3+40)%4],{lw:4,sd:[-8,-8],sa:.3})}
  g.fillStyle='rgba(20,8,20,.35)';g.fillRect(-150,606,1380,40)}),-150,0);
 ground(x);
 const n=o.tally||0;for(let i=0;i<n;i++){const k=i%5,g=Math.floor(i/5)*96,X=170+g+k*16;if(k<4)ln(x,[[X,860],[X+3,892],[X-1,926]],8,'#fbf3e2',1,.05,.1);else ln(x,[[X-76,918],[X-34,892],[X+2,866]],8,'#fbf3e2',1,.05,.1)}}
function ground(x,y=1390){x.drawImage(bg('gr',W+300,760,(g,w,h)=>{g.fillStyle=grad(g,0,h,'#9a6a48','#6a4836','#3d2a2c');g.fillRect(0,0,w,h);paint(g,w,h,21,700,['#7c5238','#b88458','#5a3a2c','#a87650'],.22,260,18);
  sh(g,sm([[360,-4,1],[1020,-4,1],[1060,60,1],[320,60,1]]),'#b0896a',{lw:6});sh(g,sm([[320,60,1],[1060,60,1],[1060,104,1],[320,104,1]]),'#8a6248',{lw:6});
  g.save();g.translate(690,230);g.scale(1,.34);const cs=['#f3e6cf','#e2683c','#f3b93e','#d23e5a','#f3e6cf'];for(let k=5;k>0;k--){g.fillStyle=cs[k-1];g.beginPath();const n=k%2?12:8,R=k*44;for(let i=0;i<=n*12;i++){const a=i/(n*12)*Math.PI*2,q=R*(1+.14*Math.cos(a*n));i?g.lineTo(Math.cos(a)*q,Math.sin(a)*q):g.moveTo(Math.cos(a)*q,Math.sin(a)*q)}g.fill();g.strokeStyle='#f7efe0';g.lineWidth=6;g.stroke()}g.restore()}),-150,y)}
function matka(x,X,Y,s){x.save();x.translate(X,Y);x.scale(s,s);el(x,0,2,92,14,'rgba(0,0,0,.35)');sh(x,sm([[-40,-150],[-92,-90],[-70,-8],[0,4],[70,-8],[92,-90],[40,-150]]),'#b4603a',{sd:[-24,0],lw:6});sh(x,sm([[-50,-168],[0,-176],[50,-168],[44,-146],[0,-140],[-44,-146]]),'#c8724a',{lw:5});ln(x,[[-84,-84],[0,-72],[84,-84]],6,'#f3e6cf',.9);x.restore()}
function tree(x,X,Y,s,seed=1,col='#1d2b3c',t=0){x.save();x.translate(X,Y);x.scale(s,s);ln(x,[[0,20],[-10,-200],[14,-400]],70,'#1a1620',1,.01,.6);ln(x,[[0,-220],[80,-330],[130,-430]],28,'#1a1620');ln(x,[[-4,-260],[-80,-350],[-130,-420]],26,'#1a1620');const r=rng(seed);for(let i=0;i<46;i++){const a=r()*6.28,d=Math.sqrt(r()),q=3*Math.sin(t*1.5+i);el(x,Math.cos(a)*d*240+q,-500+Math.sin(a)*d*170,50+r()*50,38+r()*30,i%3?col:L_mix(col))}x.restore()}
const L_mix=c=>({'#1d2b3c':'#293c50'}[c]||'#31475c');
function palm(x,X,Y,s,t=0,c='#141c30'){x.save();x.translate(X,Y);x.scale(s,s);ln(x,[[0,10],[16,-240],[-6,-520]],32,c,1,.01,.8);for(let i=0;i<9;i++){const a=-Math.PI+i*Math.PI/8+.03*Math.sin(t*1.6+i),l=200+20*Math.sin(i*3);const ex=Math.cos(a)*l,ey=Math.sin(a)*l*.6+60;const p=[[ -6,-520],[-6+ex*.5,-520+ey*.5-50],[-6+ex,-520+ey]];ln(x,p,30,c,1,.2,.9)}x.restore()}
function hut(x,X,Y,s,c='#1b2036',win=0){x.save();x.translate(X,Y);x.scale(s,s);sh(x,sm([[-90,-90,1],[90,-90,1],[90,0,1],[-90,0,1]]),c,{lw:3});sh(x,sm([[-120,-82,1],[-60,-170,1],[60,-170,1],[120,-82,1]]),'#262b45',{lw:3});if(win>0){x.globalAlpha=win;x.fillStyle='#ffc870';x.fillRect(20,-64,34,32);x.globalAlpha=1}x.fillStyle='#0c0f1e';x.fillRect(-50,-66,38,66);x.restore()}
function city(x,t,k=1){x.drawImage(bg('city',W,H,g=>{g.fillStyle=grad(g,0,1400,'#0c1230','#27305f','#6b4f78');g.fillRect(0,0,W,H);const r=rng(31);for(let d=0;d<3;d++){let X=-40;while(X<W){const w=90+r()*120,h=[900,680,430][d]*(.6+r()*.5);g.fillStyle=['#2b3260','#1e2549','#141934'][d];g.fillRect(X,1350-h,w,h+600);for(let a=X+12;a<X+w-16;a+=24)for(let b=1350-h+18;b<1700;b+=34)if(r()<.42){g.globalAlpha=.35+r()*.55;g.fillStyle=['#ffd38a','#ffe9c0','#9cc4ff'][Math.floor(r()*3)];g.fillRect(a,b,12,18)}g.globalAlpha=1;X+=w+r()*16}}}),0,0)}
module.exports={sky,mist,house,ground,matka,tree,palm,hut,city,warli};
