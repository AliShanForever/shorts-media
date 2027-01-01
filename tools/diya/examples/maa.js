// Maa Ka Diya (2027-01-02), the approved pattern. Never post it again or reuse its story, people or lines.
const P=require('./parts.js');const {C,W,H,INK,cl,lerp,ease,dip,rng,wob,sm,sh,ln,rad,el,grad,bg,paint,cam,light,glow,sp,finish,flame,diya,K,S,mouth,at,blink,br,flick,sit,rain,leaves,fly,porch,NIGHT,lim,word}=P;
// one row per shot: [start, end, (x, t = seconds since the shot began) => draw]
const SC=[
// 0 match lights the diya
[0,2.05,(x,t)=>{x.fillStyle=grad(x,0,H,'#3a2430','#5a3526','#7a4a34');x.fillRect(0,0,W,H);const z=1.02+.05*ease(t,0,2);x.save();cam(x,540,1000,z);x.drawImage(bg('th',W+200,H,(g,w)=>{g.fillStyle='#5b3424';g.fillRect(0,0,w,1180);g.fillStyle='#7d4a29';g.fillRect(90,0,150,1180);g.fillRect(960,0,150,1180);ln(g,[[240,0],[240,600],[240,1180]],9,INK,1,.01,.01);ln(g,[[960,0],[960,600],[960,1180]],9,INK,1,.01,.01);g.fillStyle='#1c1018';g.fillRect(244,0,712,1180);for(let i=0;i<12;i++)for(const X of[165,1035]){el(g,X,60+i*96,26,26,'#a8683a');el(g,X,60+i*96,11,11,'#4a2815')}
   g.fillStyle=grad(g,1170,H,'#b0896a','#7c573f');g.fillRect(0,1176,w,800);paint(g,w,800,3,0,['#000']);g.save();g.translate(0,1180);paint(g,w,760,44,420,['#8f6a4e','#caa280','#a07a5c'],.25,260,20);g.restore();ln(g,[[0,1178],[600,1176],[w,1180]],9,INK,1,.01,.01);
   g.save();g.translate(620,1620);g.scale(1,.3);const cs=['#f3e6cf','#e2683c','#f3b93e','#d23e5a','#f3e6cf','#e2683c'];for(let k=6;k>0;k--){g.fillStyle=cs[k-1];g.beginPath();const n=k%2?14:9,R=k*82;for(let i=0;i<=n*12;i++){const a=i/(n*12)*6.2832,q=R*(1+.13*Math.cos(a*n));g.lineTo(Math.cos(a)*q,Math.sin(a)*q)}g.fill();g.strokeStyle='#f7efe0';g.lineWidth=10;g.stroke()}g.restore()}),-100,0);
  const k=ease(t,.75,1.15);diya(x,500,1290,2.3,t,{k});const u=ease(t,0,.7),v=ease(t,1.15,1.95),hx=lerp(1130,905,u)+v*420,hy=lerp(1010,1085,u)-v*140;
  const mx=hx-182,my=hy+146-4;ln(x,[[hx-40,hy+70],[hx-110,hy+108],[mx,my]],13,'#e8c98e',1,.01,.1);flame(x,mx,my,1.05,t+4,v*-.8,1-ease(t,1.5,1.9));
  K.hand(x,hx+30,hy+30,1.35,-1.05,{curl:.85,arm:520,bangle:1,sleeve:'#e9dcc4',sy:270});
  const a=sp(x,500+88*2.3,1290-60-60*k),b=sp(x,mx,my-40);x.restore();light(x,'#2c3360',[[a[0],a[1],1150,'#ffae5c',1.35*k*flick(t)],[b[0],b[1],620,'#ffae5c',.9*(1-ease(t,1.5,1.9))]]);glow(x,a[0],a[1],520,'#ff9a3c',.5*k);glow(x,b[0],b[1],220,'#ff9a3c',.4*(1-ease(t,1.5,1.9)))}],
// 1 wide porch
[2.05,4.35,(x,t)=>porch(x,t,{moon:[880,190,58],z:lerp(1,1.1,ease(t,0,2.5)),cy:lerp(960,1010,ease(t,0,2.5)),grey:.35,smile:.5})],
// 2 farewell
[4.35,8.05,(x,t)=>{S.sky(x,t,{k:'dawn',c:['#33508c','#7c84b4','#e0a394','#f6c79a'],stars:0});x.save();cam(x,lerp(560,540,ease(t,0,3.7)),900,1.03+.03*t/3.7);x.save();cam(x,620,1080,1.35);S.house(x,{});x.restore();x.fillStyle='rgba(60,40,70,.3)';x.fillRect(-200,-200,1500,2400);
  at(x,770,780,.92,()=>K.son(x,{turn:-.75,lit:-1,beard:0,strap:1,jacket:'#5b7a52',gx:-.7,gy:.35,smile:.45,sad:.35,open:blink(t,.6),breath:br(t),hy:3*br(t),tilt:-.03}));
  at(x,300,960,.84,()=>K.ma(x,{turn:.75,lit:1,grey:.35,age:.35,gx:.7,gy:-.5,smile:.35,sad:.7,tear:0,open:blink(t,2),breath:br(t,1),wind:.3,t,tilt:.03}));
  const u=ease(t,.9,1.9);K.hand(x,lerp(470,628,u),lerp(1700,1000,u)+4*Math.sin(t*3)*u,.74,lerp(.1,.34,u),{arm:1500,sleeve:'#e9dcc4',sy:300,bangle:1,back:1});x.restore();light(x,'#a9a2c4',[[930,500,1500,'#ffcf9a',.55]])}],
// 3 mother speaks
[8.05,12.4,(x,t)=>{S.sky(x,t,{k:'dawn',c:['#33508c','#7c84b4','#e0a394','#f6c79a'],stars:0});x.save();const z=1.02+.06*ease(t,0,4.3);cam(x,560,900,z);x.save();cam(x,470,1020,1.9);S.house(x,{});x.restore();x.fillStyle='rgba(60,40,70,.35)';x.fillRect(-200,-200,1500,2400);
  at(x,600,830,1.25,()=>K.ma(x,{turn:-.3,lit:-1,grey:.35,age:.35,gx:-.45,gy:-.45,smile:.55,sad:.75,m:mouth('M'),tear:ease(t,2.4,4)*.55,open:blink(t),breath:br(t),wind:.35,t,hy:3*br(t,1)+mouth('M')*3,tilt:.03*Math.sin(t*.9)}));
  at(x,-10,1000,1.5,()=>K.back(x,{jacket:'#5b7a52',lit:-1,strap:1}),.04);x.restore();light(x,'#a9a2c4',[[900,500,1400,'#ffcf9a',.55]])}],
// 4 city desk
[12.4,16.72,(x,t)=>{x.save();cam(x,lerp(520,560,t/4.3),960,1.04);S.city(x,t);for(const X of[180,900]){x.fillStyle='#10131f';x.fillRect(X-9,-50,18,1500)}x.fillStyle='#10131f';x.fillRect(-100,420,1300,16);x.fillStyle='#232a42';x.fillRect(-100,1290,1300,800);
  const ring=ease(t,2.5,2.7),lk=ease(t,2.8,3.05);at(x,560,860,.92,()=>K.son(x,{turn:lerp(0,-.35,lk),lit:1,beard:.8,jacket:'#39445e',shirt:'#b9c4d8',gx:lk*-.9,gy:lerp(.7,.95,lk),open:blink(t)*.82,sad:.35+.3*lk,breath:br(t),hy:2*Math.sin(t*2)+lk*6}));
  x.fillStyle=grad(x,1380,1920,'#4a3430','#2a1d22');x.fillRect(-100,1390,1300,700);ln(x,[[-100,1390],[500,1388],[1200,1392]],8,INK,1,.01,.01);

  sh(x,sm([[330,1180,1],[810,1180,1],[840,1470,1],[300,1470,1]]),'#5c6478',{lw:7,sd:[0,30],sa:.3});el(x,570,1320,20,20,'#9aa6c0');sh(x,sm([[270,1468,1],[870,1468,1],[890,1496,1],[250,1496,1]]),'#788196',{lw:6});
  // papers, cup
  for(let i=0;i<5;i++)sh(x,sm([[860+i*4,1500-i*13,1],[1050+i*3,1500-i*13,1],[1060,1513-i*13,1],[866,1513-i*13,1]]),'#d9d3c8',{lw:3});
  const j=ring*3*Math.sin(t*70)*(Math.sin(t*5)>-.2?1:0);at(x,140+j,1500,1,()=>{sh(x,sm([[-86,-34],[70,-56],[104,30],[-56,56]],true,.15),'#12141c',{lw:5});x.fillStyle=ring>.1?'#dff3ff':'#1c2233';x.fill(sm([[-74,-28],[64,-47],[92,24],[-50,46]],true,.15));if(ring>.1){x.fillStyle='#1b2b48';x.font='60px Muk';x.textAlign='center';x.rotate(-.1);x.fillText('माँ',8,18)}});
  x.restore();light(x,'#5c68a0',[[570,1180,900,'#9cc8ff',1.05],[140,1480,420,'#d5ecff',ring*.9]]);glow(x,570,1190,420,'#7db4ff',.2)}],
// 5 mother on phone
[16.72,19.07,(x,t)=>{x.save();cam(x,540,930,1.02+.05*ease(t,0,2.3));x.save();cam(x,520,1010,2);S.house(x,{tally:0});x.restore();x.fillStyle='rgba(20,14,40,.35)';x.fillRect(-200,-200,1500,2400);
  at(x,500,860,1.15,()=>K.ma(x,{turn:.35,lit:1,lb:1,grey:.45,gx:.4,gy:.1,smile:.6,sad:.5,brow:.5,m:mouth('M'),open:blink(t,.9),breath:br(t),t,wind:.15,hy:mouth('M')*3,tilt:-.05}));
  at(x,262,960,1,()=>{sh(x,sm([[-34,-130],[34,-130],[38,110],[-30,110]],true,.2),'#20222c',{lw:6});x.fillStyle='#4b5268';x.fillRect(-18,-112,38,60)},.12);K.hand(x,232,1010,.95,.18,{curl:.75,arm:1100,sleeve:'#e9dcc4',sy:260,bangle:1});
  diya(x,860,1480,1.15,t);const p=sp(x,960,1420);x.restore();light(x,NIGHT,[[p[0],p[1],1300,'#ffae5c',1.3*flick(t)]]);glow(x,p[0],p[1],380,'#ff9a3c',.45)}],
// 6 son on phone
[19.07,21.4,(x,t)=>{x.save();cam(x,540,930,1.03+.04*ease(t,0,2.3));x.save();cam(x,620,1000,1.25);S.city(x,t);x.restore();for(const X of[60,960]){x.fillStyle='#10131f';x.fillRect(X-12,-50,24,2100)}
  at(x,560,850,1.15,()=>K.son(x,{turn:-.4,lit:-1,beard:.8,jacket:'#39445e',shirt:'#b9c4d8',gx:-.6,gy:lerp(0,.9,ease(t,1.4,1.9)),open:blink(t,.5)*lerp(1,.75,ease(t,1.4,1.9)),sad:lerp(.3,.85,ease(t,1.2,1.9)),smile:.35*(1-ease(t,1.4,1.9)),m:mouth('S'),breath:br(t),hy:ease(t,1.4,2)*12,tilt:.05}));
  at(x,790,930,1,()=>{sh(x,sm([[-36,-140],[36,-140],[36,120],[-36,120]],true,.2),'#14161f',{lw:6});x.fillStyle='#bfe0ff';x.fillRect(-42,-120,8,210)},-.12);K.hand(x,826,1000,.98,-.2,{sk:K.SK.son,curl:.8,mir:-1,arm:1100,sleeve:'#39445e',sy:200});
  x.restore();light(x,'#56609a',[[200,1300,1200,'#9cc8ff',.8],[760,860,380,'#cfe6ff',.5]])}],
// 7 the years
[21.4,26.0,(x,t)=>{const n=Math.min(3,Math.floor(t/1.15)),u=t-n*1.15,T=t+n*9;const q=[{tally:1,grey:.45,amb:'#3f5580',fw:.25},{tally:3,grey:.65,amb:'#5a5a86',fw:.1},{tally:5,grey:.85,amb:'#56638f',fw:.3},{tally:7,grey:.95,amb:'#3d4a82',moon:[250,210,46],blind:1,open:1,fw:0}][n];
  porch(x,T,{...q,z:1.42+.05*n+.05*u/1.15,cx:490,cy:1130,sad:.3+.15*n,smile:0,stars:n==3?1:0,turn:[.4,-.35,.4,.1][n],open:n==3?blink(T):.9});
  if(n==0)rain(x,T,.8);if(n==1){leaves(x,T)}if(n==2){S.mist(x,T,1250,420,.34);S.mist(x,T+30,800,500,.22)}if(n==3)fly(x,T)}],
// 8 train leaves
[26.0,28.45,(x,t)=>{S.sky(x,t,{moon:[200,300,50]});x.save();cam(x,540,960,1.03);x.fillStyle='#1a2542';x.fill(sm([[-60,1010,1],[120,930],[400,980],[700,900],[1140,970,1],[1140,1300,1],[-60,1300,1]]));S.palm(x,120,1080,.8,t);S.palm(x,930,1060,.95,t+2);
  const tx=180+30*t+120*t*t;for(let i=-4;i<4;i++){const X=tx+i*560;sh(x,sm([[X,1010,1],[X+540,1010,1],[X+540,1240,1],[X,1240,1]]),'#35518c',{lw:6,sd:[0,-40],sa:.35});x.fillStyle='#c9a640';x.fillRect(X+4,1170,532,14);for(let k=0;k<6;k++){x.fillStyle='#ffdf9a';x.fillRect(X+34+k*84,1052,56,70);x.strokeStyle=INK;x.lineWidth=5;x.strokeRect(X+34+k*84,1052,56,70);if((k*3+i)%4==0)el(x,X+62+k*84,1108,15,19,'#3b2d3a')}for(const k of[90,170,370,450]){el(x,X+k,1252,26,26,'#12141f');el(x,X+k,1252,9,9,'#68708a')}}
  x.fillStyle=grad(x,1280,1700,'#77718a','#3e3a52');x.fillRect(-60,1282,1200,800);ln(x,[[-60,1282],[540,1280],[1140,1284]],9,INK,1,.01,.01);x.fillStyle='#d8b23c';x.fillRect(-60,1300,1200,16);
  // board
  x.fillStyle='#2a2636';x.fillRect(760,1000,16,420);x.fillRect(1000,1000,16,420);sh(x,sm([[730,930,1],[1046,930,1],[1046,1060,1],[730,1060,1]]),'#e0b93a',{lw:7});x.fillStyle='#1a1420';x.font='82px Muk';x.textAlign='center';x.fillText('दीपगाँव',888,1020);
  at(x,390,1010,.42,()=>{for(const e of[-1,1])sh(x,sm([[e*20,900,1],[e*230,900,1],[e*200,1500],[e*190,1900,1],[e*50,1900,1],[e*40,1400]]),'#2b2c3e',{lw:9});for(const e of[-1,1])sh(x,sm([[e*40,1880],[e*200,1880],[e*215,1960],[e*40,1960]]),'#15131c',{lw:9});x.save();x.scale(.82,1);K.back(x,{strap:1,rc:'#ffdf9a',lit:1});x.restore();el(x,0,1970,300,24,'rgba(0,0,0,.35)')});
  x.restore();light(x,'#56669c',[[tx+500,1100,900,'#ffcf8a',.55],[tx-700,1100,900,'#ffcf8a',.4]])}],
// 9 walking in the dark
[28.45,31.45,(x,t)=>{const go=t*175;S.sky(x,t,{moon:[860,330,44]});x.save();cam(x,540,1000,1.05);
  for(let i=-1;i<4;i++)S.tree(x,i*430+((-go*.25)%430)+200,1330,.95,i&1?3:5,'#1d2b3c',t);S.mist(x,t,1250,260,.3);
  x.fillStyle=grad(x,1320,1920,'#3c4460','#171a2c');x.fillRect(-60,1330,1200,700);const r=rng(6);for(let i=0;i<70;i++){const X=((r()*1500-go*1.0)%1500+1500)%1500-200,Y=1335+r()*14;ln(x,[[X,Y],[X+6,Y-30],[X+18+6*Math.sin(t*2+i),Y-62-r()*50]],7,'#26344a',1,.01,.9)}
  // walker, side view to the right
  const ph=t*5.2,bob=Math.abs(Math.sin(ph))*-10,limb=(pts,w,c)=>{x.lineCap='round';x.lineJoin='round';for(const[a,b]of[[w+12,INK],[w,c]]){x.strokeStyle=b;x.lineWidth=a;x.beginPath();pts.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke()}};
  const leg=(p,c)=>{const a=.48*Math.sin(p),kn=.12+.75*Math.max(0,Math.cos(p));const k=[Math.sin(a)*170,Math.cos(a)*170],f=[k[0]+Math.sin(a-kn)*165,k[1]+Math.cos(a-kn)*165];limb([[0,0],k,f],58,c);x.save();x.translate(...f);x.rotate(-(a-kn)*.6);sh(x,sm([[-28,-14],[20,-16],[62,8],[58,26],[-28,26]]),'#17141f',{lw:6});x.restore()};
  el(x,520,1540,190,18,'rgba(0,0,0,.45)');at(x,500,1172+bob,1,()=>{const arm=(p,c)=>{const a=-.42*Math.sin(p);limb([[6,-270],[6+Math.sin(a)*125,-270+Math.cos(a)*125],[6+Math.sin(a)*125+Math.sin(a+.35)*110,-270+Math.cos(a)*125+Math.cos(a+.35)*110]],50,c);el(x,6+Math.sin(a)*125+Math.sin(a+.35)*128,-270+Math.cos(a)*125+Math.cos(a+.35)*128,20,22,K.SK.son)};
   arm(ph+Math.PI,'#2c405a');leg(ph+Math.PI,'#23243a');leg(ph,'#2f3050');sh(x,sm([[-66,-310],[20,-330],[74,-270],[82,-120],[72,34],[-70,34],[-84,-120]]),'#3f5a78',{sd:[24,0],rim:[-7,-6],ra:.5,lw:7});
   sh(x,sm([[-150,-250],[-76,-270],[-64,-40],[-140,-26],[-176,-130]]),'#7a5233',{lw:7,sd:[20,0]});ln(x,[[-70,-262],[10,-290],[40,-190],[-50,-60]],16,'#4a2f1c');
   sh(x,sm([[-22,-350,1],[36,-350,1],[40,-300,1],[-30,-300,1]]),K.SK.son,{lw:5});x.save();x.translate(14,-440);x.rotate(.1+.02*Math.sin(ph*2));sh(x,sm([[-70,-40],[-40,-96],[40,-92],[66,-40],[64,-18],[88,8,1],[68,18],[66,44],[40,76],[-20,72],[-62,30]]),K.SK.son,{lw:6,sd:[26,4],sa:.4});sh(x,sm([[66,-46,1],[44,-62],[-6,-40],[-20,10],[-44,58],[-84,20],[-92,-50],[-52,-116],[30,-122],[76,-84]]),'#211a24',{lw:6,rim:[-4,6],ra:.4});el(x,46,-16,6,9,'#150e12');ln(x,[[30,-40],[48,-44],[64,-36]],8,'#150e12');ln(x,[[44,40],[58,42],[66,38]],5);x.restore();arm(ph,'#3f5a78')});
  x.restore();{const r=rng(16);for(let i=0;i<60;i++){const X=((r()*1700-go*1.9)%1700+1700)%1700-300,k=r();ln(x,[[X,1960],[X+10,1860-k*60],[X+40+14*Math.sin(t*2+i),1760-k*140]],22,'#0d1222',1,.01,.9)}}light(x,'#4a5a92',[[860,330,1500,'#8fb0ff',.5]]);S.mist(x,t,1560,260,.2)}],
// 10 tiny light far away
[31.45,35.2,(x,t)=>{S.sky(x,t,{moon:[830,260,52]});x.save();cam(x,lerp(540,560,ease(t,.5,3.7)),lerp(960,1040,ease(t,.5,3.7)),lerp(1,1.28,ease(t,.5,3.75)));
  x.fillStyle='#22305a';x.fill(sm([[-200,960,1],[60,860],[330,930],[640,820],[960,900],[1300,850,1],[1300,1300,1],[-200,1300,1]]));S.mist(x,t,960,160,.3);x.fillStyle='#18223f';x.fill(sm([[-200,1090,1],[200,1040],[620,1060],[1300,1020,1],[1300,1400,1],[-200,1400,1]]));
  for(const[a,b,s]of[[170,1085,.62],[330,1098,.72],[800,1090,.66],[930,1080,.58]])S.hut(x,a,b,s);S.tree(x,460,1100,.42,2,'#1d2b3c',t);S.palm(x,720,1100,.42,t);S.palm(x,60,1100,.55,t+1);S.palm(x,1020,1090,.5,t+2);S.hut(x,590,1108,.86,'#232944');
  x.fillStyle=grad(x,1100,1920,'#27335a','#12172c');x.fill(sm([[-200,1110,1],[500,1118],[1300,1100,1],[1300,2100,1],[-200,2100,1]]));x.fillStyle='#46527e';x.fill(sm([[566,1116,1],[584,1116,1],[640,1230],[560,1400],[700,1660],[860,2100,1],[240,2100,1],[380,1660],[440,1400],[596,1240]]));
  const r=rng(12);for(let i=0;i<150;i++){const Y=1180+r()*760,s=(Y-1080)/800,X=r()*1400-160,mid=540;if(Math.abs(X-mid)<110+s*260)continue;ln(x,[[X,Y],[X+4,Y-40*s-10],[X+14*s+4*Math.sin(t*2+i),Y-100*s-10]],3+8*s,'#1c2748',1,.01,.9)}
  const st=t*.9;at(x,545,1370-t*8,.2-t*.006,()=>{el(x,0,1960,330,30,'rgba(0,0,0,.4)');for(const e of[-1,1]){const l=Math.max(0,Math.sin(t*5+(e>0?0:Math.PI)))*-90*(1-ease(t,2.2,2.7));sh(x,sm([[e*20,900,1],[e*230,900,1],[e*200,1500+l],[e*190,1900+l,1],[e*50,1900+l,1],[e*40,1400]]),'#2b2c3e',{lw:12})}x.save();x.scale(.82,1);K.back(x,{strap:1});x.restore()});
  flame(x,600,1094,.13,t);const p=sp(x,600,1088);x.restore();const a=ease(t,.15,.9);light(x,'#5a6aa6',[[p[0],p[1],430,'#ffb060',1.5*a]]);glow(x,p[0],p[1],190*flick(t*1.4),'#ff9a3c',.95*a);glow(x,p[0],p[1],46,'#fff0c0',1*a);fly(x,t,10)}],
// 11 mother guards the flame
[35.2,40.2,(x,t)=>{const wi=.25+.75*(dip(t,2.6,.5)+dip(t,4.1,.35));x.save();cam(x,540,lerp(930,1000,ease(t,1.4,4.6)),lerp(1.0,1.16,ease(t,0,5)));x.save();cam(x,540,1060,1.9);S.house(x,{tally:7});x.restore();x.fillStyle='rgba(16,10,34,.4)';x.fillRect(-200,-200,1500,2400);
  at(x,540,700,.98,()=>sit(x,{turn:0,lit:1,lb:1,grey:.95,blind:1,gx:0,gy:-.1,sad:.45,smile:.2,open:blink(t)*.9,breath:br(t),wind:wi,t,hy:br(t)*3,tilt:.02*Math.sin(t)}, t));
  const c=14*wi;diya(x,500,1400,1.25,t,{wind:wi*.8*wob(t*3)+wi*.3,fs:1.15});K.hand(x,352+c,1392,.98,.34,{curl:.75,arm:800,sleeve:'#e9dcc4',sy:250,bangle:1,back:0});K.hand(x,836-c,1392,.98,-.34,{curl:.75,mir:-1,arm:800,sleeve:'#e9dcc4',sy:250,bangle:1,back:0});
  const p=sp(x,612,1310);x.restore();light(x,'#35437a',[[p[0],p[1],1250,'#ffae5c',1.45*flick(t)*(1-.25*wi)],[p[0],p[1],500,'#ffd9a0',.5]]);glow(x,p[0],p[1],440,'#ff9a3c',.5*flick(t));
  const r=rng(3);x.save();x.globalAlpha=.16*wi;for(let i=0;i<7;i++){const Y=500+r()*1100,X=(r()*1400+t*900)%1700-500;ln(x,[[X,Y],[X+220,Y-20],[X+430,Y+14]],7,'#dfeaff')}x.restore()}],
// 12 he stands before her
[40.2,42.75,(x,t)=>{x.save();cam(x,lerp(520,545,t/2.5),960,1.04);x.save();cam(x,500,1060,1.5);S.house(x,{tally:7});x.restore();x.fillStyle='rgba(16,10,34,.35)';x.fillRect(-200,-200,1500,2400);
  at(x,370,900,.66,()=>sit(x,{turn:-.25,lit:1,lb:1,grey:.95,blind:1,gx:-.5,gy:0,sad:.4,smile:.1,open:blink(t),breath:br(t),wind:.3,t},t));diya(x,500,1620,.95,t,{wind:.1});const p=sp(x,590,1560);
  at(x,lerp(1010,900,ease(t,0,1.1)),760+4*Math.sin(t*2),1.28,()=>K.back(x,{strap:1,lit:-1,tilt:-.05}));x.restore();light(x,'#3a4880',[[p[0],p[1],1300,'#ffae5c',1.45*flick(t)]]);glow(x,p[0],p[1],380,'#ff9a3c',.45)}],
// 13 her eyes
[42.75,45.3,(x,t)=>{x.save();cam(x,540,820,lerp(1.05,1.17,ease(t,0,2.5)));x.fillStyle='#2a1a2c';x.fillRect(-200,-200,1500,2400);x.save();cam(x,520,980,3);S.house(x,{tally:7});x.restore();x.fillStyle='rgba(16,10,34,.55)';x.fillRect(-200,-200,1500,2400);
  at(x,540,900,1.95,()=>K.ma(x,{turn:-.12,lit:1,lb:1,grey:.95,blind:1,gx:-.35+.12*Math.sin(t*.8),gy:-.15,sad:.55,smile:0,open:blink(t,.5),breath:br(t),wind:.25,t,hy:br(t)*2}));x.restore();light(x,'#3a4880',[[760,1700,1700,'#ffae5c',1.5*flick(t)]]);glow(x,800,1800,600,'#ff9a3c',.28)}],
// 14 kaka
[45.3,50.3,(x,t)=>{S.sky(x,t,{moon:[150,250,44]});x.save();cam(x,lerp(560,530,t/5),930,1.03+.04*t/5);S.tree(x,820,1500,1.5,4,'#1d2b3c',t);S.hut(x,120,1420,1.6);x.fillStyle='#20263f';x.fillRect(-200,1410,1500,900);S.mist(x,t,1350,260,.22);
  const lk=ease(t,2.2,2.9);at(x,330,950,.92,()=>K.son(x,{turn:lerp(.5,-.1,lk),lit:1,lb:1,strap:1,gx:lerp(.7,-.1,lk),gy:lerp(0,.55,lk),open:blink(t,.4),sad:lerp(.4,1,lk),breath:br(t),wide:0,hy:lk*10}));
  K.hand(x,505,1290,.8,-.95,{sk:K.SK.kaka,curl:.45,mir:-1,arm:330,sleeve:'#dcd5c8',sy:190});
  at(x,790,880,.95,()=>K.kaka(x,{turn:-.5,lit:-1,gx:-.7,gy:.2,sad:.95,open:blink(t,2)*.85,m:mouth('K'),breath:br(t,2),hy:mouth('K')*4+3*br(t),tilt:.05+.025*Math.sin(t*1.3)}));
  x.restore();light(x,'#46558e',[[560,1800,1700,'#ffae5c',1.35*flick(t)]])}],
// 15 son breaks
[50.3,54.75,(x,t)=>{S.sky(x,t,{moon:[880,250,40]});x.save();cam(x,540,870,lerp(1.02,1.16,ease(t,0,4.4)));S.tree(x,160,1560,1.7,6,'#1d2b3c',t);S.mist(x,t,1300,300,.2);const cr=ease(t,1.2,3.6);
  at(x,540,880,1.5,()=>K.son(x,{turn:-.3,lit:-1,lb:1,strap:1,gx:-.5,gy:.55,open:blink(t,1.1)*lerp(1,.78,cr),sad:1,tear:cr,m:mouth('S')*.85,breath:br(t)*1.6,hy:3*Math.sin(t*2.3)+2*wob(t*5)*cr,tilt:-.03}));x.restore();light(x,'#46558e',[[250,1750,1700,'#ffae5c',1.5*flick(t)]]);glow(x,180,1850,620,'#ff9a3c',.3)}],
// 16 for you
[54.75,57.95,(x,t)=>{x.save();cam(x,540,860,lerp(1.02,1.1,ease(t,0,3.2)));x.save();cam(x,520,980,2.4);S.house(x,{tally:7});x.restore();x.fillStyle='rgba(16,10,34,.5)';x.fillRect(-200,-200,1500,2400);const k=ease(t,.15,.9);
  at(x,540,840,1.42,()=>K.ma(x,{turn:lerp(-.1,.18,k),lit:1,lb:1,grey:.95,blind:1,gx:.1,gy:-.35,brow:k*.6,sad:.8,smile:.35+.5*k,m:mouth('M'),tear:ease(t,1,3)*.8,open:blink(t,1),breath:br(t),wind:.25,t,hy:mouth('M')*3}));
  const u=ease(t,.9,1.9);K.hand(x,lerp(300,330,u)+10*Math.sin(t*2.4),lerp(2150,1480,u),1.25,-.12+.05*Math.sin(t*2),{curl:.15,arm:600,sleeve:'#e9dcc4',sy:260,bangle:1,back:0,mir:-1});K.hand(x,lerp(800,780,u)-10*Math.sin(t*2.1),lerp(2200,1520,u),1.25,.12+.05*Math.sin(t*2.2),{curl:.15,arm:600,sleeve:'#e9dcc4',sy:260,bangle:1,back:0});
  x.restore();light(x,'#3a4880',[[700,1750,1700,'#ffae5c',1.55*flick(t)]]);glow(x,720,1880,620,'#ff9a3c',.32)}],
// 17 her hand on his face
[57.95,61.6,(x,t)=>{S.sky(x,t,{moon:[540,210,42]});x.save();cam(x,lerp(520,560,t/3.6),900,lerp(1.03,1.1,ease(t,0,3.6)));S.tree(x,960,1500,1.5,4,'#1d2b3c',t);S.hut(x,110,1420,1.6);x.fillStyle='#20263f';x.fillRect(-200,1410,1500,900);const k=ease(t,1.0,1.8);
  at(x,770,800,.98,()=>K.son(x,{turn:-.7,lit:-1,lb:1,strap:1,gx:-.7,gy:.5,sad:1,open:lerp(blink(t,1),0,k),tear:.75+.25*ease(t,1,3),smile:.5*k,breath:br(t)*1.5,hy:2*wob(t*5),tilt:lerp(0,-.1,k)}));
  at(x,285,980,.88,()=>K.ma(x,{turn:.75,lit:1,lb:1,grey:.95,blind:1,gx:.6,gy:-.4,sad:.7,smile:.9,tear:.8,m:mouth('M'),open:blink(t,.2),breath:br(t,1),wind:.25,t,tilt:.04}));
  const u=ease(t,.1,.9);K.hand(x,lerp(480,622,u),lerp(1600,1020,u)+4*Math.sin(t*2.6),.76,.34+.04*Math.sin(t*2.6)*u,{arm:1500,sleeve:'#e9dcc4',sy:300,bangle:1,curl:.1});
  x.restore();light(x,'#46558e',[[540,1780,1750,'#ffae5c',1.55*flick(t)]]);glow(x,540,1900,620,'#ff9a3c',.3)}],
// 18 embrace
[61.6,65.1,(x,t)=>{S.sky(x,t,{k:'e',moon:[850,230,46]});x.save();cam(x,540,lerp(920,890,t/3.5),lerp(1.14,1.02,ease(t,0,3.5)));x.save();cam(x,700,980,1.7);S.house(x,{tally:7});x.restore();x.fillStyle='rgba(16,10,34,.45)';x.fillRect(-200,-200,1500,2400);const s=Math.sin(t*1.5)*.012,sb=2.5*wob(t*6);
  at(x,400,860,1.12,()=>K.ma(x,{turn:.35,lit:1,lb:1,grey:.95,open:0,happy:0,sad:.7,smile:1,tear:.9,breath:br(t),wind:.25,t,tilt:.13+s}));
  at(x,735,930+sb,1.16,()=>K.back(x,{lit:1,tilt:-.17-s,strap:0}),.02);
  const u=ease(t,0,.7);K.hand(x,lerp(560,640,u),1390+8*Math.sin(t*2.2)+sb,1.05,.95,{curl:.1,arm:620,sleeve:'#e9dcc4',sy:230,bangle:1});
  x.restore();light(x,'#3f4d86',[[760,1700,1750,'#ffae5c',1.6*flick(t)]]);glow(x,820,1850,640,'#ff9a3c',.36)}],
// 19 wide, lights come back
[65.1,69.0,(x,t)=>{const z=lerp(1.35,1.0,ease(t,0,3.6));S.sky(x,t,{moon:[830,200,56]});x.save();cam(x,540,lerp(1090,960,ease(t,0,3.6)),z);x.fillStyle='#22305a';x.fill(sm([[-200,500,1],[60,450],[330,480],[640,430],[960,475],[1300,440,1],[1300,1300,1],[-200,1300,1]]));
  for(let i=0;i<9;i++){const X=40+i*125,Y=508+((i*37)%40);S.hut(x,X,Y,.5,'#1f2744',ease(t,.5+i*.22,.7+i*.22))}S.palm(x,105,600,.5,t);S.palm(x,975,600,.55,t+1);x.fillStyle='#1a2442';x.fillRect(-300,600,1700,1000);
  x.save();x.translate(540,1400);x.scale(.8,.8);x.translate(-540,-1400);S.house(x,{tally:7});S.matka(x,870,1420,.9);
  at(x,480,1085,.345,()=>{sit(x,{turn:.35,lit:1,grey:.95,open:0,sad:.5,smile:1,tilt:.12,breath:br(t),wind:.2,t},t)});at(x,600,1120,.36,()=>{K.back(x,{lit:1,tilt:-.16});sh(x,sm([[-330,820],[-400,1000],[-300,1100],[300,1100],[430,1000],[330,820],[0,860]]),'#2f3050',{lw:8})});at(x,570,1262,.33,()=>K.hand(x,0,0,1,.95,{arm:420,sleeve:'#e9dcc4',sy:200,bangle:1}));
  diya(x,790,1418,.62,t);x.restore();x.fillStyle='#2a2030';x.fillRect(-400,1392,345,800);x.fillRect(1140,1392,400,800);
  const p=sp(x,790,1385);const wl=[...Array(9)].map((_,i)=>[...sp(x,40+i*125+18,508+((i*37)%40)-24),ease(t,.5+i*.22,.7+i*.22)]);x.restore();const on=ease(t,.5,2.6);light(x,'#46568c',[[p[0],p[1],950,'#ffae5c',1.35*flick(t)],[540,560,800,'#ffc27a',.5*on]]);glow(x,p[0]+20,p[1]-30,260,'#ff9a3c',.45);for(const q of wl)glow(x,q[0],q[1],70,'#ffb85a',.6*q[3]);fly(x,t,16)}],
// 20 call her
[69.0,75.5,(x,t)=>{x.save();cam(x,540,960,1.03+.03*t/6.5);x.drawImage(bg('wood',W+100,H+100,(g,w,h)=>{g.fillStyle='#6a4029';g.fillRect(0,0,w,h);paint(g,w,h,15,900,['#4a2a1a','#8a5838','#5a3422','#7c4c30'],.3,700,12);for(let i=1;i<5;i++){ln(g,[[0,i*420],[600,i*420+4],[w,i*420]],9,INK,.7,.01,.01)}}),-50,-50);
  const b=Math.max(0,Math.sin(t*4.2))>.35?1:0,j=b*2.4*Math.sin(t*75);at(x,540+j,800,1,()=>{x.save();x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=50;x.shadowOffsetY=24;x.fillStyle='#14161f';x.beginPath();x.roundRect(-245,-480,490,960,58);x.fill();x.restore();x.strokeStyle='#454b60';x.lineWidth=6;x.beginPath();x.roundRect(-245,-480,490,960,58);x.stroke();
   x.save();x.beginPath();x.roundRect(-222,-456,444,912,40);x.clip();x.fillStyle=grad(x,-456,456,'#f6e3c4','#e9b98a','#a65a52');x.fillRect(-222,-456,444,912);x.textAlign='center';
   x.beginPath();x.arc(0,-150,122,0,7);x.save();x.clip();x.fillStyle='#c98a5a';x.fillRect(-130,-280,260,260);at(x,0,-140,.43,()=>K.ma(x,{smile:1,grey:.95,open:blink(t),turn:.1,lit:1,t,wind:0}));x.restore();x.strokeStyle='#fff6e6';x.lineWidth=8;x.beginPath();x.arc(0,-150,122,0,7);x.stroke();
   x.fillStyle='#3a1420';x.font='112px Muk';x.fillText('माँ',0,98);x.font='34px Muk';x.globalAlpha=.8;x.fillText('कॉल कर रहे हैं'+'.'.repeat(1+Math.floor(t*2)%3),0,160);x.globalAlpha=1;
   const pu=(t*1.1)%1;x.globalAlpha=.4*(1-pu);el(x,0,310,70+60*pu,70+60*pu,'#3fae5a');x.globalAlpha=1;el(x,0,310,70,70,'#3fae5a');x.save();x.translate(0,310);x.rotate(-.7+j*.03);x.strokeStyle='#fff';x.lineWidth=20;x.lineCap='round';x.beginPath();x.arc(0,-26,44,.5,Math.PI-.5);x.stroke();x.lineWidth=27;for(const e of[-1,1]){x.beginPath();x.moveTo(e*36,-4);x.lineTo(e*31,8);x.stroke()}x.restore();x.restore()},-.05);
  diya(x,820,1440,1.0,t);const p=sp(x,908,1385);x.restore();light(x,'#5a5f92',[[p[0],p[1],1300,'#ffae5c',1.2*flick(t)],[540,800,760,'#ffe6c0',.75]]);glow(x,p[0],p[1],380,'#ff9a3c',.5);const k=ease(t,5.4,6.45);if(k){x.fillStyle=`rgba(5,5,14,${k})`;x.fillRect(0,0,W,H)}}]];
// captions: [hindi, roman] chunks for each sentence, shared out by length
const CAP=[['माँ हर रात, दरवाज़े पर|Maa har raat, darwaze par','एक दीया जलाती थी|ek diya jalati thi'],['जिस दिन मैं शहर जा रहा था|Jis din main sheher ja raha tha','उसने बस इतना कहा|usne bas itna kaha'],['बेटा, जब भी लौटेगा|Beta, jab bhi lautega','घर में उजाला मिलेगा|ghar mein ujala milega'],['शहर में काम बढ़ता गया|Sheher mein kaam badhta gaya','और माँ से बातें छोटी होती गईं|aur Maa se baatein chhoti hoti gayin'],['इस दिवाली आएगा ना, बेटा?|Is Diwali aayega na, beta?'],['अगली बार, माँ। पक्का।|Agli baar, Maa. Pakka.'],['अगली बार कहते कहते|Agli baar kehte kehte','सात साल गुज़र गए|saat saal guzar gaye'],['फिर एक रात, मैं|Phir ek raat, main','बिना बताए गाँव लौटा|bina bataye gaon lauta'],['बिजली गुल थी|Bijli gul thi','हर तरफ़ घना अँधेरा|har taraf ghana andhera'],['बस दूर कहीं|Bas door kahin','एक छोटी सी लौ जल रही थी|ek chhoti si lau jal rahi thi'],['माँ चौखट पर बैठी थी|Maa chaukhat par baithi thi','अपने हाथों से लौ को|apne haathon se lau ko','हवा से बचाती हुई|hawa se bachati hui'],['मैं ठीक उसके सामने खड़ा था|Main theek uske saamne khada tha','पर उसने मुझे देखा ही नहीं|par usne mujhe dekha hi nahin'],['बेटा, इसकी आँखों की रोशनी गए|Beta, iski aankhon ki roshni gaye','तीन साल हो गए|teen saal ho gaye'],['माँ, जब तुझे दिखता ही नहीं|Maa, jab tujhe dikhta hi nahin','तो ये दीया किसके लिए?|to ye diya kiske liye?'],['तेरे लिए, बेटा|Tere liye, beta','अँधेरे में, तू घर का|andhere mein, tu ghar ka','रास्ता ना भूल जाए|raasta na bhool jaye'],['घर दीवारों से नहीं बनता|Ghar deewaron se nahin banta','घर वहाँ है, जहाँ कोई|ghar wahan hai, jahan koi','हमारा इंतज़ार करता है|hamara intezaar karta hai'],['आज, माँ को फ़ोन कर लेना|Aaj, Maa ko phone kar lena']];
module.exports={SC,CAP};
