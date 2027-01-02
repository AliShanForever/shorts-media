const L=require('./lib.js');const {sm,sh,ln,el,Path2D,INK,cl,lerp,wob}=L;
const SK={ma:'#c08a63',son:'#c28a61',kaka:'#a8744f'};
// o: turn -1..1, open 0..1, gx gy, blind, sad, smile, m(mouth 0..1), closed happy, tear 0..1, age 0..1, lit -1 left/1 right (side of light), y light from below:lb
function face(x,who,o={}){const T=o.turn||0,fx=T*44,s=o.lit??1,sk=o.skin||SK[who],sd=[s*-0+ s*-34,o.lb?-14:-22],ag=o.age??(who==='ma'?.6:who==='kaka'?.9:0);
 const shd={sd:[-s*-36,o.lb?-16:10],sa:.36,sc:'#3a1426',rim:[-s*7,0],ra:0.0001};
 const jaw=who==='ma'?.93:1.02;
 // ears
 for(const e of[-1,1]){if(who==='ma'&&!o.ears)break;const k=1-e*T*.5;if(k<.55)continue;const p=sm([[e*140,-40],[e*(140+34*k),-46],[e*(140+30*k),10],[e*140,44]]);sh(x,p,sk,{lw:5,sd:[s*10,0]});ln(x,[[e*150,-22],[e*(150+14*k),-20],[e*150,14]],4,INK,.5)}
 const f=sm([[-148+fx*.1,-60],[-143*jaw+fx*.12,50],[-108*jaw+fx*.3,136],[-44+fx*.5,192],[fx*.62,203],[46+fx*.5,192],[108*jaw+fx*.3,136],[143*jaw+fx*.12,50],[148+fx*.1,-60],[112,-168],[0,-205],[-112,-168]]);
 x.save();sh(x,f,sk,{...shd,lw:6});x.clip(f);
 // cheeks, warm light side
 L.rad(x,s*120+fx,60,150,[[0,'rgba(255,170,110,.34)'],[1,'rgba(255,170,110,0)']]);el(x,0,0,0,0,'#000');
 L.rad(x,-62+fx,70,62,[[0,'rgba(190,60,50,.2)'],[1,'rgba(190,60,50,0)']]);L.rad(x,62+fx,70,62,[[0,'rgba(190,60,50,.2)'],[1,'rgba(190,60,50,0)']]);
 if(who==='son'&&o.beard!==0){const a=o.beard??1;x.save();x.globalAlpha=.3*a;const p=sm([[-150,30],[-112,70],[-62+fx,96],[fx,92],[62+fx,96],[112,70],[150,30],[140,230],[-140,230]]);x.fillStyle='#1c1418';x.fill(p);x.restore()}
 if(who==='kaka'){x.globalAlpha=.32;x.fillStyle='#e8e4e0';x.fill(sm([[-150,40],[-100,84],[-50+fx,112],[fx,108],[50+fx,112],[100,84],[150,40],[140,230],[-140,230]]));x.globalAlpha=1}
 x.restore();
 // age lines
 if(ag>.25){const a=cl(ag*.75);ln(x,[[-46+fx,74],[-64+fx,104],[-62+fx,134]],5,INK,a*.55);ln(x,[[46+fx,74],[64+fx,104],[62+fx,134]],5,INK,a*.55);
  for(const e of[-1,1]){ln(x,[[e*34+fx,26],[e*62+fx,35],[e*92+fx,24]],4,INK,a*.5);ln(x,[[e*104+fx*.8,-6],[e*122+fx*.5,-14]],4,INK,a*.5);ln(x,[[e*104+fx*.8,6],[e*122+fx*.5,10]],4,INK,a*.5)}
  if(ag>.5){ln(x,[[-60+fx,-98],[0+fx,-106],[60+fx,-98]],4,INK,a*.45);ln(x,[[-44+fx,-118],[0+fx,-125],[44+fx,-118]],4,INK,a*.35)}}
 // eyes
 const op=cl(o.open??1);for(const e of[-1,1]){const far=1-Math.max(0,e*T)*.3,ex=e*63+fx,ey=-8,kf=o.kid?1.2:1,w=40*far*kf,h=(who==='ma'?20:19)*op*(o.wide?1.25:1)*(o.kid?1.45:1);
  x.save();x.translate(ex,ey+(o.kid?8:0));if(o.kid)x.scale(1,1);
  if(op<.16){const d=o.happy?-1:1;ln(x,[[-w,d*2],[-w*.4,d*13],[w*.4,d*13],[w,d*2]],8);ln(x,[[-w*e*-1,d*2],[w*e*1.22,d*-4]],4)}
  else{const p=new Path2D();p.moveTo(-w,3);p.bezierCurveTo(-w*.5,-h*1.35,w*.45,-h*1.4,w,0);p.bezierCurveTo(w*.5,h*1.05,-w*.5,h*1.1,-w,3);
   x.save();x.clip(p);x.fillStyle=o.blind?'#dcdcd8':'#f4ece2';x.fillRect(-60,-60,120,120);
   const gx=(o.gx||0)*15,gy=(o.gy||0)*9;if(o.blind){el(x,gx,gy,19,19,'#8e9ca4');el(x,gx,gy,15,15,'#b9c6ca');el(x,gx,gy,7,7,'#98a5ab');el(x,gx+6,gy-7,4.5,4.5,'#ffffff')}
   else{el(x,gx,gy,18.5,18.5,'#2b1610');el(x,gx,gy+4,13,11,'#5b2f1b');el(x,gx,gy,8.5,8.5,'#0c0608');el(x,gx+7,gy-7,5.5,5.5,'#fff');el(x,gx-6,gy+7,2.6,2.6,'#ffd9a8')}
   x.globalAlpha=.3;x.fillStyle='#2a1020';x.fillRect(-60,-60,120,60-h*.62);x.globalAlpha=1;
   if(o.tear>0)el(x,0,h*.75,w*.7,5,'rgba(255,255,255,.75)');x.restore();
   ln(x,[[-w-2,4],[-w*.5,-h*.95],[w*.4,-h*1.0],[w+3,0]],9,INK,1,.2,.2);ln(x,[[-w*.7,h*.7],[0,h*.95],[w*.7,h*.65]],3.5,INK,.6);ln(x,[[-w*.8,-h*.9-9],[0,-h*1.15-12],[w*.85,-h*.8-9]],3.5,INK,.45)}
  x.restore();
  const sd2=(o.sad||0)*14,by=-54-(o.brow||0)*12,bc=o.browC||who==='ma'&&!1?o.browC:who==='ma'?(ag>.5?'#57505a':'#1c1419'):who==='kaka'?'#d9d4cf':'#150e12',bw=who==='ma'?9:who==='kaka'?17:15;
  ln(x,[[e*26*far+fx,by-sd2],[e*62*far+fx,by-9-sd2*.25],[e*106*far+fx,by+8+sd2*.35]],bw,bc,1,.15,.5);
  if(o.tear>0){const len=o.tear*150,tx=ex+e*6;x.save();x.globalAlpha=.75;ln(x,[[tx,14],[tx+e*9,14+len*.5],[tx+e*6,16+len]],8,'#dff0ff',.55,.1,.1);el(x,tx+e*6,16+len,7,9.5,'#f4fbff');x.restore()}}
 // nose
 const nd=T>=0?1:-1;ln(x,[[fx+nd*6,-14],[fx+nd*16,34],[fx+nd*27,62],[fx+nd*14,76]],5.5,INK,.8,.5,.2);ln(x,[[fx-nd*20,64],[fx-nd*23,74],[fx-nd*8,80]],4.5,INK,.65);el(x,fx+nd*9,56,10,6,'rgba(255,215,170,.3)');
 if(who==='ma'&&o.jewel!==0){el(x,fx-nd*25,66,4.5,4.5,'#ffd25e');if(o.bindi!==0)el(x,fx*1.05,-78,8.5,8.5,'#8f1426')}
 if(o.glasses){x.save();x.strokeStyle=o.glasses===1?'#20161c':o.glasses;x.lineWidth=7;for(const e of[-1,1]){const w=46*(1-Math.max(0,e*T)*.3);x.fillStyle='rgba(220,235,255,.13)';x.beginPath();x.ellipse(e*63+fx,-4,w,38,0,0,7);x.fill();x.stroke()}x.beginPath();x.moveTo(-18+fx,-8);x.quadraticCurveTo(fx,-18,18+fx,-8);x.stroke();for(const e of[-1,1]){x.beginPath();x.moveTo(e*108+fx,-10);x.lineTo(e*150,-18);x.stroke()}x.restore()}
 // mouth
 const m=cl(o.m||0),sm1=o.smile||0,mw=44+sm1*13,my=124,dn=Math.max(0,(o.sad||0)-.5)*2*(1-Math.min(1,sm1*1.5))*(who==='kaka'?.3:1);
 if(m>.12){const d=8+m*27,p=new Path2D();const cy=my-sm1*9+dn*17,q=mw*(.82-.16*dn);p.moveTo(fx-q,cy);p.quadraticCurveTo(fx,my+2-sm1*2-dn*17,fx+q,cy);p.quadraticCurveTo(fx+mw*.5,my+d+dn*3,fx,my+d+2-dn*2);p.quadraticCurveTo(fx-mw*.5,my+d+dn*3,fx-q,cy);x.fillStyle='#3c0d16';x.fill(p);x.save();x.clip(p);x.fillStyle='#f3e9df';x.fillRect(fx-40,my-14,80,17+m*3);el(x,fx,my+d+4,24,11,'#b4494c');x.restore();x.strokeStyle=INK;x.lineWidth=5;x.stroke(p);ln(x,[[fx-18,my+d+13],[fx,my+d+16],[fx+18,my+d+13]],4,INK,.35)}
 else{ln(x,[[fx-mw,my-sm1*13+Math.max(0,o.sad||0)*6],[fx-mw*.4,my+1+sm1*3],[fx+mw*.4,my+1+sm1*3],[fx+mw,my-sm1*13+Math.max(0,o.sad||0)*6]],7,'#3a121a',1,.2,.2);ln(x,[[fx-17,my+19],[fx,my+22],[fx+17,my+19]],4.5,INK,.35)}
 if(who==='kaka'){const u=m*5;sh(x,sm([[fx,96],[fx+42,92],[fx+92,112],[fx+118,98,1],[fx+96,132],[fx+44,126-u],[fx,112-u],[fx-44,126-u],[fx-96,132],[fx-118,98,1],[fx-92,112],[fx-42,92]]),o.stache||'#ece8e3',{lw:5,sd:[s*8,8],sa:.25});for(let i=-4;i<5;i++)ln(x,[[fx+i*18,102],[fx+i*23,118]],3,INK,.3)}
}
function hairSon(x,o={}){const T=(o.turn||0)*18,w=(o.wind||0)*8;const s=o.lit??1;sh(x,sm([[-158,16,1],[-170,-70],[-160,-165],[-92,-246],[10+w,-262],[108+w,-240],[165,-160],[170,-70],[158,16,1],[146,-58],[126+T,-112],[84+T,-136],[30+T,-118],[-20+T,-96,1],[-48+T,-128],[-96+T,-112],[-138,-58]]),o.hairC||'#211a24',{sd:[s*-6,26],rc:'#9db7e0',sa:.01,rim:[-s*5,7],ra:.5});
 for(const [a,b,c]of[[-90,-225,-110],[-20,-246,-40],[50,-240,40],[108,-212,104]])ln(x,[[a+w,b],[(a+c)/2-10,b+40],[c+T,b+84]],6,o.hairL||'#4a4258',.9)}
function neck(x,sk,s){sh(x,sm([[-66,120,1],[-62,240],[-110,300,1],[110,300,1],[62,240],[66,120,1]]),sk,{sd:[0,-62],sa:.5,sc:'#3a1426',lw:5})}
function son(x,o={}){const s=o.lit??1,b=o.breath||0,jc=o.jacket||'#3f5a78';
 const body=sm([[-96,262],[-210,300],[-330,372],[-384,560],[-410,1500,1],[410,1500,1],[384,560],[330,372],[210,300],[96,262],[0,290]]);
 x.save();x.translate(0,b*5);sh(x,body,jc,{sd:[s*70,18],sa:.42,rim:[-s*9,-7],ra:.3,lw:7});neck(x,o.skin||SK.son,s);
 sh(x,sm([[-86,258,1],[-40,330],[0,420,1],[40,330],[86,258,1],[130,300],[70,470],[0,1500,1],[-70,470],[-130,300]]),o.shirt||'#d8cfc0',{lw:5,sd:[s*20,0],sa:.3});
 sh(x,sm([[-60,262],[0,322],[60,262],[44,300],[0,372,1],[-44,300]]),o.skin||SK.son,{lw:4,sd:[0,-30],sa:.45});
 for(const e of[-1,1]){sh(x,sm([[e*92,250,1],[e*150,300],[e*168,430],[e*70,620,1],[e*96,430]]),jc,{lw:6,sd:[s*18,0],sa:.3});ln(x,[[e*300,470],[e*250,620],[e*262,800]],6,INK,.5)}
 if(o.strap){ln(x,[[-250,300],[-190,520],[-140,1000]],52,'#2a1c16',1,.01,.01);ln(x,[[-250,300],[-190,520],[-140,1000]],42,'#7a5233',1,.01,.01)}
 x.restore();
 x.save();x.translate(0,(o.hy||0));x.rotate((o.tilt||0));face(x,'son',o);hairSon(x,o);x.restore()}
// sari: cream with a red border, pulled over the head
function ma(x,o={}){const s=o.lit??1,w=o.wind||0,t=o.t||0,b=o.breath||0,sc=o.sari||'#e9dcc4',bd=o.border||'#a3262f',go=o.gold||'#e8b64c',hood=o.hood!==0,gr=o.grey??.8;
 const fl=i=>w*14*Math.sin(t*3.1+i)+w*10;
 x.save();x.translate(0,o.hy||0);x.rotate(o.tilt||0);
 // hood back, or long hair when there is no hood
 if(o.noBack);else if(!hood){const hk=o.hairC||(gr>.6?'#a9a4ac':gr>.3?'#5a525c':'#2a2028');sh(x,sm([[-150,-120],[-110,-226],[0,-258],[110,-226],[150,-120],[172,40],[150,210],[110,250],[-110,250],[-150,210],[-172,40]]),hk,{lw:6})}else
 sh(x,sm([[-172,-120],[-120,-230],[0,-268],[120,-230],[172,-120],[190,60],[190,340],[-190,340],[-190,60]]),'#7c6a68',{lw:0});
 x.restore();
 if(!o.clipHead){x.save();x.translate(0,b*4);
 const body=sm([[-150,230],[-250,310],[-330,430],[-372,640],[-400,1500,1],[400,1500,1],[372,640],[330,430],[250,310],[150,230]]);sh(x,body,sc,{sd:[s*80,10],sa:.36,rim:[-s*8,-6],ra:.35,lw:7});neck(x,o.skin||SK.ma,s);
 sh(x,sm([[-120,290],[0,352],[120,290],[170,420],[60,560],[-150,540]]),o.blouse||'#7d2230',{lw:5,sd:[s*20,-10],sa:.35});
 for(let i=0;i<5;i++)el(x,-44+i*22,300+22*Math.sin(i/4*Math.PI),6,6,i==2?'#ffd25e':'#1c1014');
 // drape across
 sh(x,sm([[-196,300],[-120,420],[30,520],[200,560],[372,600],[400,1500,1],[-400,1500,1],[-330,450]]),sc,{sd:[s*50,14],sa:.24,lw:6});
 ln(x,[[-190,306],[-118,424],[30,524],[200,562],[372,600]],30,bd,1,.02,.02);ln(x,[[-186,322],[-118,442],[30,542],[200,580],[372,618]],6,go,1,.02,.02);
 for(const[a,c]of[[-240,90],[-140,70],[-20,60],[110,40]])ln(x,[[a,560+c*.4],[a-26,720],[a-30,960]],6,INK,.38);
 x.restore();}
 x.save();x.translate(0,o.hy||0);x.rotate(o.tilt||0);face(x,'ma',o);
 const hc=o.hairC||gr>.6&&!1?o.hairC:gr>.6?'#b9b4bb':gr>.3?'#6a626c':'#2a2028',T=(o.turn||0)*16;
 for(const e of[-1,1]){sh(x,sm([[T,-206,1],[e*70+T,-196],[e*140,-140],[e*162,-20],[e*150,40,1],[e*138,-50],[e*104+T,-112],[e*48+T,-142],[T,-152,1]]),hc,{lw:5,sd:[s*8,10],sa:.25});ln(x,[[e*14+T,-186],[e*74+T,-162],[e*130,-96]],4,INK,.4);ln(x,[[e*20+T,-168],[e*84+T,-138],[e*138,-60]],4,gr>.3?'#eeeaf0':'#5a4c58',.6)}
 if(!hood){const hk=hc;sh(x,sm([[-166,40,1],[-176,-90],[-120,-226],[0,-262],[120,-226],[176,-90],[166,40,1],[146,-60],[96+T,-146],[T,-168,1],[-96+T,-146],[-146,-60]]),hk,{lw:6,sd:[s*14,14],sa:.25,rim:[-s*6,8],ra:.4});ln(x,[[T,-170],[T*.6,-256]],6,INK,.7);for(const e of[-1,1]){ln(x,[[e*30+T,-178],[e*100,-170],[e*150,-90]],5,'#ffffff',.18);if(o.braid!==0&&e==(o.braid||1)){const b=[[e*120,210],[e*170,330],[e*168,470],[e*150,620]];ln(x,b,76,INK,1,.02,.3);ln(x,b,64,hk,1,.02,.3);for(let i=0;i<6;i++)ln(x,[[e*134+e*i*5-26,290+i*52],[e*140+e*i*5,312+i*52],[e*140+e*i*5+26,290+i*52]],5,INK,.55);el(x,e*154,606,26,13,bd)}}x.restore();return}
 // hood front (ring)
 const out=[[0,-272],[128,-238],[196,-130],[214,40],[232+fl(1),210],[300+fl(2)*1.5,360],[196,420],[150,300],[168,120],[166,-40],[134,-150],[0,-214],[-134,-150],[-166,-40],[-168,120],[-150,300],[-196,420],[-300+fl(3)*.7,360],[-232+fl(4)*.5,210],[-214,40],[-196,-130],[-128,-238]];
 sh(x,sm(out),sc,{sd:[s*16,16],sa:.28,rim:[-s*7,8],ra:.4,lw:6});
 const inn=[[150,300],[168,120],[166,-40],[134,-150],[0,-214],[-134,-150],[-166,-40],[-168,120],[-150,300]].map(([a,b])=>[a*1.055,b-7]);ln(x,inn,24,bd,1,.03,.03);ln(x,inn.map(([a,b])=>[a*1.09,b-8]),5,go,1,.03,.03);
 for(const e of[-1,1]){ln(x,[[e*190,-60],[e*204,80],[e*222,220]],5,INK,.35);ln(x,[[e*96,-226],[e*150,-170],[e*178,-90]],4,INK,.3)}
 x.restore()}
function kaka(x,o={}){const s=o.lit??1;
 sh(x,sm([[-120,250],[-260,310],[-350,420],[-392,640],[-400,1500,1],[400,1500,1],[392,640],[350,420],[260,310],[120,250]]),o.kurta||'#dcd5c8',{sd:[s*70,10],sa:.38,lw:7,rim:[-s*8,-6],ra:.3});neck(x,o.skin||SK.kaka,s);
 sh(x,sm([[-170,262],[-300,330],[-380,520],[-400,1500,1],[-150,1500,1],[-110,600],[20,470],[160,380],[230,300],[120,262],[40,372],[-90,350]]),o.shawl||'#6b4a3a',{sd:[s*40,14],sa:.35,lw:6});for(let i=0;i<6;i++)ln(x,[[-330+i*36,420+i*-8],[-350+i*40,700],[-370+i*44,980]],5,'#b98a5a',.55);
 x.save();x.translate(0,o.hy||0);x.rotate(o.tilt||0);face(x,'kaka',o);
 if(o.turban===0){hairSon(x,{...o,hairC:o.hairC||'#c9c5cb',hairL:o.hairL||'#8d8792'});if(o.cap)beanie(x,o.cap,o.cap2);x.restore();return}
 const tc=o.turban||'#c9772e';sh(x,sm([[-176,-70],[-196,-150],[-150,-250],[-20,-292],[120,-262],[196,-160],[178,-72],[90,-112],[0,-122],[-90,-112]]),tc,{sd:[s*24,16],sa:.35,lw:6,rim:[-s*7,8],ra:.35});
 for(const p of[[[-182,-100],[-60,-190],[150,-240]],[[-190,-150],[-50,-236],[90,-272]],[[182,-100],[70,-176],[-140,-240]],[[-110,-112],[20,-160],[190,-150]]])ln(x,p,6,INK,.55);
 x.restore()}
// knitted cap, drawn in head units after a person; used through the option cap:'#..' of kid and kaka
function beanie(x,c,c2){sh(x,sm([[-178,-74],[-176,-170],[-120,-262],[0,-300],[120,-262],[176,-170],[178,-74],[90,-104],[0,-112],[-90,-104]]),c,{lw:6,sd:[20,16],sa:.28});for(const a of[-110,-55,0,55,110])ln(x,[[a*.5,-286],[a*1.1,-200],[a*1.2,-122]],5,INK,.25);ln(x,[[-178,-84],[-90,-118],[0,-126],[90,-118],[178,-84]],44,INK,1,.02,.02);ln(x,[[-176,-84],[-90,-118],[0,-126],[90,-118],[176,-84]],34,c2||'#f3e6cf',1,.02,.02)}
// person seen from behind (bust). sari:'#colour' draws a woman with the pallu over her head
function back(x,o={}){const s=o.lit??1;if(o.sari){const bd=o.border||'#a3262f',S={sd:[s*60,8],sa:.4,rim:[-s*10,-7],rc:o.rc||'#ffcf8a',ra:.6,lw:7};sh(x,sm([[-150,230],[-270,320],[-360,460],[-400,1000,1],[400,1000,1],[360,460],[270,320],[150,230]]),o.sari,S);x.save();x.rotate(o.tilt||0);sh(x,sm([[0,-272],[134,-236],[204,-110],[222,80],[280,330],[330,620],[200,820],[0,860],[-200,820],[-330,620],[-280,330],[-222,80],[-204,-110],[-134,-236]]),o.sari,S);ln(x,[[-322,610],[-196,800],[0,838],[196,800],[322,610]],28,bd,1,.02,.02);for(const e of[-1,1]){ln(x,[[e*60,-180],[e*120,120],[e*150,520]],7,INK,.35);ln(x,[[e*14,-200],[e*36,160],[e*40,700]],6,INK,.25)}x.restore();return}const jc=o.jacket||'#3f5a78';
 sh(x,sm([[-100,232],[-220,290],[-336,370],[-388,560],[-410,1000,1],[410,1000,1],[388,560],[336,370],[220,290],[100,232]]),jc,{sd:[s*70,0],sa:.45,rim:[-s*11,-8],rc:o.rc||'#ffcf8a',ra:.7,lw:7});ln(x,[[0,330],[6,600],[0,980]],6,INK,.35);ln(x,[[-250,430],[-230,640],[-260,900]],6,INK,.4);ln(x,[[250,430],[230,640],[260,900]],6,INK,.4);
 if(o.strap)for(const e of[1]){ln(x,[[e*240,290],[e*90,620],[e*-180,1000]],50,'#2a1c16',1,.01,.01);ln(x,[[e*240,290],[e*90,620],[e*-180,1000]],40,'#7a5233',1,.01,.01)}
 x.save();x.rotate(o.tilt||0);sh(x,sm([[-70,120,1],[-74,262],[74,262],[70,120,1]]),o.skin||SK.son,{lw:5,sd:[s*30,-10],sa:.45});
 for(const e of[-1,1])sh(x,sm([[e*136,-40],[e*176,-48],[e*170,16],[e*136,44]]),o.skin||SK.son,{lw:5});
 sh(x,sm([[-150,30],[-166,-90],[-132,-206],[0,-258],[132,-206],[166,-90],[152,30],[128,110],[78,150],[0,158],[-78,150],[-128,110]]),o.hairC||'#211a24',{rim:[-s*10,8],rc:o.rc||'#ffcf8a',ra:.55,lw:6});
 for(const a of[-100,-50,0,50,100])ln(x,[[a*.5,-236],[a*1.1,-90],[a*.7,130]],6,'#453c52',.7);x.restore();
 sh(x,sm([[-120,226],[0,250],[120,226],[140,280],[0,312],[-140,280]]),jc,{lw:6,sd:[s*20,0],sa:.3})}
// hand made of finger strokes. pts in local units, palm at 0,0, fingers go up. mir mirrors
function hand(x,px,py,s,rot,o={}){const sk=o.sk||SK.ma,c=o.curl||0,mir=o.mir||1;x.save();x.translate(px,py);x.rotate(rot);x.scale(s*mir,s);
 const F=o.point?[[-36,-46,-44,-110,-46,-178,25],[-10,-50,-6,-84,14,-44,26],[16,-50,20,-80,34,-40,25],[40,-40,46,-66,50,-26,22]]:[[-38,-46,-58,-104,-64+c*40,-150+c*36,25],[-12,-54,-20,-124,-22+c*46,-180+c*42,26],[14,-52,16,-118,18+c*46,-170+c*40,25],[38,-42,48,-96,54+c*36,-136+c*34,22]],th=[-42,16,-86,-18,-96+(o.th||0)*40,-66+c*10,27];
 const all=[...F,th],P=f=>{x.beginPath();x.moveTo(f[0],f[1]);x.quadraticCurveTo(f[2],f[3],f[4],f[5])};x.lineCap='round';x.lineJoin='round';
 const palm=sm([[-54,-50],[0,-62],[52,-46],[56,10],[40,74],[34,150,1],[-34,150,1],[-44,70],[-60,14]]);
 const arm=o.arm?sm([[-36,120,1],[-44,260],[-60,o.arm,1],[60,o.arm,1],[44,260],[36,120,1]]):null;
 if(arm)sh(x,arm,sk,{lw:7,sd:[14,0],sa:.35});
 x.strokeStyle=INK;for(const f of all){x.lineWidth=f[6]+11;P(f);x.stroke()}x.lineWidth=11;x.stroke(palm);
 for(const f of all){x.strokeStyle=sk;x.lineWidth=f[6];P(f);x.stroke()}x.fillStyle=sk;x.fill(palm);
 x.save();x.globalAlpha=.28;x.fillStyle='#3a1426';x.fill(sm([[20,-52],[54,-46],[56,10],[40,74],[34,150,1],[10,150,1],[24,40]]));x.restore();
 for(const[a,b]of[[-25,-60],[1,-62],[27,-56]])ln(x,[[a,b+14],[a-2,b-26]],4.5,INK,.7);
 if(o.back!==0){for(const f of F)ln(x,[[f[2]-8,f[3]],[f[2]+8,f[3]-2]],3.5,INK,.4)}else{ln(x,[[-40,-18],[0,-26],[40,-14]],4,INK,.4);ln(x,[[-30,40],[-10,0],[30,-4]],4,INK,.35)}
 if(o.bangle){for(let i=0;i<3;i++){ln(x,[[-44,122+i*15],[0,134+i*15],[44,122+i*15]],10,INK,1,.05,.05);ln(x,[[-43,122+i*15],[0,134+i*15],[43,122+i*15]],7,i==1?'#ffd25e':'#b3303a',1,.05,.05)}}
 if(o.sleeve){sh(x,sm([[-62,o.sy||190,1],[62,o.sy||190,1],[110,(o.arm||400)+60,1],[-110,(o.arm||400)+60,1]]),o.sleeve,{lw:7,sd:[20,0],sa:.35})}
 x.restore()}
// child: big head, small body. who = 'son' or 'ma'. Same options as the adult
function kid(x,who,o={}){o={skin:'#cf9a72',...o};x.save();x.translate(0,86);x.scale(.62,.62);const q={...o,hy:-9999,beard:0};x.save();x.beginPath();x.rect(-900,110,1800,2400);x.clip();(who==='ma'?ma:son)(x,{...o,beard:0,age:0,hood:0,braid:0});x.restore();x.restore();x.save();x.beginPath();x.rect(-400,-400,800,620);x.clip();x.scale(1,.93);const g={...o,kid:1,age:0,beard:0,grey:o.grey??0};if(who==='ma')ma(x,{...g,hood:0,braid:0,clipHead:1});else{x.translate(0,o.hy||0);x.rotate(o.tilt||0);face(x,'son',g);hairSon(x,g);if(o.cap)beanie(x,o.cap,o.cap2)}if(who==='ma'&&o.cap){x.translate(0,o.hy||0);x.rotate(o.tilt||0);beanie(x,o.cap,o.cap2)}x.restore()}
// young woman in a coat / track suit: body of son, head of ma. o.jacket o.shirt; hair loose (braid:0) or braided
function miss(x,o={}){const b=o.braid||0;x.save();x.translate(0,o.hy||0);x.rotate(o.tilt||0);const Hk=o.hairC||'#2a2028',lo=b?0:1;sh(x,sm([[-150,-120],[-110,-226],[0,-258],[110,-226],[150,-120],[172,40],[168+lo*14,210],[140+lo*40,300+lo*60],[-140-lo*40,300+lo*60],[-168-lo*14,210],[-172,40]]),Hk,{lw:6});x.restore();son(x,{...o,skin:o.skin||SK.ma,hy:-9999,beard:0});ma(x,{hood:0,grey:0,age:0,bindi:0,...o,braid:0,clipHead:1,noBack:1});if(b){const q=[[b*120,210],[b*170,330],[b*168,470],[b*150,620]],hk=o.hairC||'#2a2028';ln(x,q,76,INK,1,.02,.3);ln(x,q,64,hk,1,.02,.3);for(let i=0;i<6;i++)ln(x,[[b*139+b*i*5-26,290+i*52],[b*140+b*i*5,312+i*52],[b*140+b*i*5+26,290+i*52]],5,INK,.55);el(x,b*154,606,26,13,o.border||'#d2553f')}}
module.exports={miss,beanie,kid,face,son,ma,kaka,back,hand,SK};
