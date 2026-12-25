// One 2D character rig for all toon styles. toon(x, look, pose): feet at 0,0, about 600 units tall, facing the viewer (turn -1..1).
import{PI,clamp,lerp,ss,rng,cv,spl,fs,blob,curve,poly,ell,rr,limb,lin,rad,at,noiseTex,W,H}from'./s2.js';
const dk=(c,k)=>{const n=parseInt(c.slice(1),16),f=v=>Math.round(clamp(k<0?v*(1+k):v+(255-v)*k,0,255));return'#'+((1<<24)+(f(n>>16)<<16)+(f(n>>8&255)<<8)+f(n&255)).toString(16).slice(1)};
const BASE={line:'#1b1420',lw:7,skin:'#f0b48e',head:'human',headR:78,hair:'short',hairC:'#3a2418',top:'tee',topC:'#3d82e0',pants:'#2b3550',shoes:'#2a2430',limb:'full',eyes:'big',body:1,shade:1};
function brow(x,m,s,r){const d={happy:[-6,0],proud:[-4,0],laughing:[-14,0],sad:[-4,-11],worried:[-10,-10],angry:[4,13],shocked:[-22,0],smug:[-2,s>0?-9:9],sleepy:[2,-3],neutral:[0,0]}[m]||[0,0];return d}
function faceOn(x,o,p){const R=o.headR,m=p.mood||'neutral',tk=clamp(p.talk||0),L=p.look||[0,0],tx=(p.turn||0)*R*.3,O=o.eyeC||o.line,ink=o.ink||o.line;let op=clamp((p.open??1)*({shocked:1.22,sleepy:.4,smug:.62}[m]||1),0,1.25);const g=R*.38,ey=o.eyeY??-R*.04,er=R*({big:.23,round:.27,dot:.075,ivory:.17,line:.2,hollow:.27}[o.eyes]||.22);
 for(const s of[-1,1]){const a=tx+s*g*(1-Math.abs(p.turn||0)*.12);const shut=op<.14||m=='laughing'||(m=='happy'&&p.smile);
  if(o.eyes=='line'){curve(x,[[a-er,ey],[a+er,ey+(m=='angry'?-s*er*.5:0)]],ink,o.lw)}
  else if(o.eyes=='hollow'){ell(x,a,ey,er*.8,er*1.15,'#0c0c0e');}
  else if(shut)curve(x,[[a-er,ey+er*.35],[a,ey-er*.5],[a+er,ey+er*.35]],ink,o.lw);
  else if(o.eyes=='dot')ell(x,a+L[0]*R*.05,ey+L[1]*R*.05,er,er*1.35*Math.min(1,op),ink);
  else if(o.eyes=='ivory')ell(x,a,ey,er*.75,er*1.2*op,'#f6ecd2');
  else{ell(x,a,ey,er*.86,er*1.12*op,'#fff',O,o.lw*.62);x.save();x.beginPath();x.ellipse(a,ey,er*.86,er*1.12*op,0,0,7);x.clip();ell(x,a+L[0]*er*.4,ey+L[1]*er*.4,er*.5,er*.62,o.iris||'#3a2140');ell(x,a+L[0]*er*.4-er*.16,ey+L[1]*er*.4-er*.22,er*.17,null,'#fff');x.restore();if(o.lash)for(let i=0;i<3;i++)curve(x,[[a+s*er*(.5+i*.16),ey-er*(1-i*.25)*op],[a+s*er*(.85+i*.25),ey-er*(1.35-i*.33)*op]],O,o.lw*.6)}
  if(o.eyes!='hollow'&&!o.noBrow){const[b,q]=brow(x,m,s,R),y=ey-er*(o.eyes=='dot'?3.4:1.75)+b*R/80;curve(x,[[a-er*.9,y+(s<0?-q*.7:q*.7)*R/80],[a,y-R*.045],[a+er*.9,y+(s<0?q*.7:-q*.7)*R/80]],o.browC||ink,o.lw*1.1)}}
 const my=o.mouthY??R*.44,mw=R*.3,c=o.mouthC||ink;if(o.eyes=='hollow'){curve(x,[[tx-R*.5,my-6],[tx,my+R*.16],[tx+R*.5,my-6]],'#111',5);for(let i=-4;i<5;i++)curve(x,[[tx+i*R*.11,my-9+R*.13*(1-i*i/16)],[tx+i*R*.11,my+9+R*.13*(1-i*i/16)]],'#111',4);return}
 const oH=Math.max(tk*R*.34,{shocked:R*.3,laughing:R*.32}[m]||0);if(oH>R*.05){const sad=m=='sad'||m=='angry'||m=='worried';x.beginPath();if(m=='shocked'&&tk<.1)x.ellipse(tx,my+R*.06,mw*.55,oH*.62,0,0,7);else{const w=mw*(m=='laughing'||m=='happy'||m=='proud'?1.15:.85);x.moveTo(tx-w,my+(sad?R*.06:0));x.quadraticCurveTo(tx,my+(sad?-R*.08:R*.06),tx+w,my+(sad?R*.06:0));x.quadraticCurveTo(tx+w*.8,my+oH,tx,my+oH);x.quadraticCurveTo(tx-w*.8,my+oH,tx-w,my+(sad?R*.06:0))}x.closePath();fs(x,'#6d1a30',c,o.lw*.8);x.save();x.clip();ell(x,tx,my+oH,mw*.6,oH*.4,'#f0788a');x.restore()}
 else{const k={happy:.16,proud:.13,smug:.09,sad:-.13,worried:-.07,angry:-.1,sleepy:.02}[m]??.05;curve(x,[[tx-mw,my-(k>0?R*k*.5:-R*Math.abs(k)*.4)],[tx+(m=='smug'?mw*.4:0),my+R*k*.7],[tx+mw,my-(k>0?R*k*(m=='smug'?1.4:.5):-R*Math.abs(k)*.4)]],c,o.lw)}
 if(o.blush!==0&&(m=='happy'||m=='laughing'||p.blush))for(const s of[-1,1])ell(x,tx+s*R*.62,R*.3,R*.15,R*.09,'rgba(240,90,110,.42)')}
const HEADS={
 human(x,o,p){const R=o.headR,O=o.line,w=o.lw;const f=()=>{x.beginPath();spl(x,[[-R*.82,-R*.45],[-R*.45,-R*.92],[R*.45,-R*.92],[R*.82,-R*.45],[R*.76,R*.3],[R*.36,R*.86],[0,R*.96],[-R*.36,R*.86],[-R*.76,R*.3]],true)};for(const s of[-1,1])ell(x,s*R*.86,R*.02,R*.15,R*.2,o.skin,O,w);f();fs(x,o.skin,O,w);if(o.shade){x.save();x.clip();x.fillStyle=dk(o.skin,-.16);x.beginPath();x.ellipse(R*.95,R*.15,R*.36,R*1.2,0,0,7);x.fill();x.restore();f();fs(x,null,O,w)}},
 round(x,o){const R=o.headR;ell(x,0,0,R,null,o.skin,o.line,o.lw);if(o.shade){x.save();x.beginPath();x.arc(0,0,R-o.lw/2,0,7);x.clip();x.fillStyle=o.skin=='#121214'?'#26262b':dk(o.skin,-.13);x.beginPath();x.arc(R*.22,-R*.2,R*1.12,0,7);x.rect(R*3,-R*2,-R*6,R*5);x.fill('evenodd');x.restore()}}};
const furHead=(ears,muz,extra)=>(x,o,p)=>{const R=o.headR,O=o.line,w=o.lw,tx=(p.turn||0)*R*.3;extra?.(x,o,p,0);ears(x,R,o);ell(x,0,0,R*.95,R*.9,o.skin,O,w);if(o.shade){x.save();x.beginPath();x.ellipse(0,0,R*.93,R*.88,0,0,7);x.clip();x.fillStyle=dk(o.skin,-.14);x.beginPath();x.ellipse(R*.98,R*.1,R*.36,R*1.2,0,0,7);x.fill();x.restore()}if(muz[2]){limb(x,[[tx,R*.1],[tx+R*.04,R*.6],[tx+R*.2,R*1.05],[tx+R*.5,R*1.15]],R*.3,o.skin,O,w*.8);for(const s of[-1,1])poly(x,[[tx+s*R*.3,R*.42],[tx+s*R*.5,R*.42],[tx+s*R*.46,R*.78]],'#fff',O,w*.6);o.mouthY=R*.62;o.eyeY=-R*.16;return}ell(x,tx,R*.42,R*muz[0],R*muz[1],o.muz||dk(o.skin,.55),O,w*.8);blob(x,[[tx-R*.17,R*.13],[tx+R*.17,R*.13],[tx+R*.07,R*.27],[tx-R*.07,R*.27]],o.nose||'#2a1a18',O,w*.6);o.mouthY=R*.5;o.eyeY=-R*.16};
Object.assign(HEADS,{
 lion:furHead((x,R,o)=>{for(const s of[-1,1])ell(x,s*R*.72,-R*.72,R*.27,null,o.skin,o.line,o.lw)},[.5,.38],(x,o)=>{const R=o.headR,n=22,p=[];for(let i=0;i<n*2;i++){const a=i/n*PI,r=R*(i%2?1.34:1.62);p.push([Math.cos(a)*r,Math.sin(a)*r+R*.06])}blob(x,p,o.mane||'#8a4216',o.line,o.lw);ell(x,0,R*.04,R*1.2,null,dk(o.mane||'#8a4216',.16))}),
 wolf:furHead((x,R,o)=>{for(const s of[-1,1]){poly(x,[[s*R*.9,-R*.3],[s*R*.8,-R*1.4],[s*R*.2,-R*.8]],o.skin,o.line,o.lw);poly(x,[[s*R*.74,-R*.6],[s*R*.72,-R*1.13],[s*R*.4,-R*.8]],dk(o.skin,-.35))}},[.44,.42]),
 bear:furHead((x,R,o)=>{for(const s of[-1,1]){ell(x,s*R*.7,-R*.72,R*.3,null,o.skin,o.line,o.lw);ell(x,s*R*.7,-R*.72,R*.15,null,dk(o.skin,.4))}},[.42,.34]),
 rabbit:furHead((x,R,o)=>{for(const s of[-1,1])at(x,s*R*.38,-R*.75,1,s*.16,x=>{ell(x,0,-R*.7,R*.22,R*.85,o.skin,o.line,o.lw);ell(x,0,-R*.65,R*.1,R*.6,'#f3a7a7')})},[.36,.28]),
 monkey:furHead((x,R,o)=>{for(const s of[-1,1]){ell(x,s*R*.98,-R*.02,R*.32,null,o.skin,o.line,o.lw);ell(x,s*R*.98,-R*.02,R*.18,null,'#e9b48e')}},[.6,.42]),
 fox:furHead((x,R,o)=>{for(const s of[-1,1])poly(x,[[s*R*.95,-R*.25],[s*R*.9,-R*1.3],[s*R*.25,-R*.82]],o.skin,o.line,o.lw)},[.5,.34]),
 elephant:furHead((x,R,o)=>{for(const s of[-1,1])ell(x,s*R*1.25,0,R*.62,R*.8,o.skin,o.line,o.lw)},[.2,.2,1]),
 mask:HEADS.round});
const HAIR={
 none(){},bald(){},
 short(x,R,o,c){blob(x,[[-R*.92,-R*.05],[-R*.98,-R*.6],[-R*.5,-R*1.12],[R*.35,-R*1.16],[R*.95,-R*.62],[R*.9,-R*.05],[R*.68,-R*.42],[R*.1,-R*.55],[-R*.45,-R*.46],[-R*.7,-R*.38]],c,o.line,o.lw)},
 messy(x,R,o,c){const p=[[-R*.95,0]];for(let i=0;i<=9;i++){const a=PI+i/9*PI,r=R*(i%2?1.02:1.3);p.push([Math.cos(a)*r,Math.sin(a)*r*.98-R*.06])}p.push([R*.95,0],[R*.6,-R*.36],[R*.28,-R*.52],[0,-R*.34],[-R*.3,-R*.54],[-R*.62,-R*.32]);poly(x,p,c,o.line,o.lw)},
 tuft(x,R,o,c){curve(x,[[0,-R*.98],[R*.1,-R*1.32],[R*.36,-R*1.34],[R*.38,-R*1.12],[R*.24,-R*1.1]],c,o.lw*1.9)},
 long(x,R,o,c){blob(x,[[-R*.98,R*.35],[-R*1.02,-R*.5],[-R*.5,-R*1.14],[R*.5,-R*1.14],[R*1.02,-R*.5],[R*.98,R*.35],[R*.76,-R*.18],[R*.25,-R*.62],[-R*.3,-R*.55],[-R*.76,-R*.18]],c,o.line,o.lw)},
 bun(x,R,o,c){ell(x,0,-R*1.2,R*.34,null,c,o.line,o.lw);HAIR.short(x,R,o,c)},
 headcloth(x,R,o,c){blob(x,[[-R*1.12,R*.95],[-R*1.08,-R*.4],[-R*.5,-R*1.12],[R*.5,-R*1.12],[R*1.08,-R*.4],[R*1.12,R*.95],[R*.8,R*.8],[R*.74,-R*.36],[0,-R*.56],[-R*.74,-R*.36],[-R*.8,R*.8]],c,o.line,o.lw);curve(x,[[-R*.78,-R*.4],[0,-R*.6],[R*.78,-R*.4]],o.accent||'#f2b82e',o.lw*1.6)}};
const HAT={
 cowboy(x,R,o,c){ell(x,0,-R*.62,R*1.6,R*.28,c,o.line,o.lw);blob(x,[[-R*.8,-R*.68],[-R*.7,-R*1.5],[-R*.2,-R*1.38],[0,-R*1.46],[R*.2,-R*1.38],[R*.7,-R*1.5],[R*.8,-R*.68],[0,-R*.56]],c,o.line,o.lw);curve(x,[[-R*.78,-R*.78],[0,-R*.66],[R*.78,-R*.78]],dk(c,-.5),o.lw*2)},
 fedora(x,R,o,c){HAT.cowboy(x,R*.92,o,c)},
 helmet(x,R,o,c){x.beginPath();x.moveTo(-R*1.08,-R*.2);x.bezierCurveTo(-R*1.1,-R*1.5,R*1.1,-R*1.5,R*1.08,-R*.2);x.quadraticCurveTo(0,-R*.52,-R*1.08,-R*.2);x.closePath();fs(x,c,o.line,o.lw);curve(x,[[-R*1.12,-R*.2],[0,-R*.5],[R*1.12,-R*.2]],dk(c,-.3),o.lw*2)},
 crown(x,R,o,c){poly(x,[[-R*.8,-R*.62],[-R*.86,-R*1.35],[-R*.42,-R*.98],[0,-R*1.5],[R*.42,-R*.98],[R*.86,-R*1.35],[R*.8,-R*.62]],c,o.line,o.lw);for(const a of[-.5,0,.5])ell(x,a*R,-R*.8,R*.08,null,'#d22d3e')},
 cap(x,R,o,c){x.beginPath();x.arc(0,-R*.36,R*.97,PI,0);x.closePath();fs(x,c,o.line,o.lw);blob(x,[[R*.1,-R*.46],[R*1.4,-R*.42],[R*1.44,-R*.24],[R*.1,-R*.28]],dk(c,-.2),o.line,o.lw)},
 turban(x,R,o,c){for(let i=0;i<3;i++)ell(x,0,-R*(.66+i*.24),R*(1.06-i*.17),R*.26,i%2?dk(c,-.1):c,o.line,o.lw);ell(x,0,-R*.72,R*.12,null,'#ffd23f',o.line,o.lw*.6)}};
export const LOOKS={
 whatif_man:{head:'round',headR:118,skin:'#ffffff',hair:'tuft',hairC:'#1d1526',top:'hoodie',topC:'#ffd02e',pants:'#38509a',shoes:'#f4f0f8',hand:'#ffffff',body:1.25,legs:.62,line:'#1d1526'},
 whatif_woman:{hair:'long',hairC:'#5b2b2a',top:'dress',topC:'#d92f4a',lash:1,skin:'#f3b48f',legC:'#f3b48f'},
 west:{line:'#3b2414',lw:9,shade:0,hat:'cowboy',hatC:'#a8743c',top:'vest',topC:'#8c4f2c',shirt:'#ead9b4',pants:'#6d5a45',shoes:'#4a2c18',skin:'#e8b088',eyes:'dot'},
 caveman:{hair:'messy',hairC:'#3a2316',beard:1,skin:'#d9a274',top:'fur',topC:'#b5793f',pants:null,legC:'#17120f',armC:'#17120f',limb:'stick',eyes:'round',shoes:null},
 caveman2:{head:'round',headR:104,lw:10,hair:'messy',hairC:'#2a1a12',beard:1,skin:'#f0b98c',top:'fur',topC:'#e08a34',pants:null,legC:'#f0b98c',armC:'#f0b98c',eyes:'round',shoes:null,line:'#0d0b0a'},
 anime:{hair:'messy',hairC:'#40302c',skin:'#f6cdb0',top:'shirt',topC:'#e8e2d4',pants:'#4b5870',iris:'#5a3a24',lw:5,line:'#33231f',headR:72,legs:1.12},
 army:{hat:'helmet',hatC:'#5d6b3a',hair:'none',top:'uniform',topC:'#6f7f45',camo:'#4c5a2f',pants:'#65743f',shoes:'#2b2418',skin:'#e6ac84',eyes:'dot',lw:5},
 bitmoji:{hair:'messy',hairC:'#15131a',top:'tee',topC:'#1e1e23',pants:'#3c3d44',shoes:'#121214',headR:92,skin:'#eeb48c',restMood:'worried'},
 blackhead:{head:'round',headR:112,skin:'#121214',hair:'none',eyes:'ivory',ink:'#f6ecd2',top:'hoodie',topC:'#c8313a',limb:'stick',legC:'#121214',armC:'#c8313a',hand:'#121214',pants:null,shoes:'#121214',rim:'#ffc48a',noBrow:1},
 crime:{hair:'messy',hairC:'#6a4a30',skin:'#f2dccb',top:'shirt',topC:'#6f7d86',pants:'#39424c',lw:5},
 mask:{head:'round',skin:'#e4e2dd',hair:'none',eyes:'hollow',top:'suit',topC:'#3a3a3d',pants:'#2b2b2e',shoes:'#111'},
 doodle:{head:'round',headR:86,skin:'#ffffff',hair:'none',top:'none',limb:'stick',legC:'#15130f',armC:'#15130f',eyes:'dot',pants:null,shoes:null,shade:0,line:'#15130f'},
 history:{lw:10,line:'#120e0c',hair:'headcloth',hairC:'#2f5f86',top:'robe',topC:'#d9c39a',accent:'#c98a2c',skin:'#b97a50',belt:'#c98a2c'},
 roman:{lw:8,hat:'helmet',hatC:'#b98d3c',hair:'none',top:'robe',topC:'#9c2f2a',belt:'#c98a2c',skin:'#dba27a',eyes:'dot'},
 sultan:{hat:'turban',hatC:'#f1e6cf',hair:'none',beard:1,hairC:'#2b1a12',top:'robe',topC:'#2f6b5b',belt:'#d9a83c',skin:'#c98d62',lw:7},
 horror:{hair:'short',hairC:'#23242e',skin:'#c9c2c6',top:'hoodie',topC:'#3b4a5e',pants:'#252c3a',line:'#0e1118',restMood:'worried'},
 oilman:{hair:'short',hairC:'#6e5a48',top:'suit',topC:'#28324a',pants:'#222a3d',skin:'#e0a37a',lw:9,line:'#140d0a',tie:'#a8322c'},
 pov:{hair:'messy',hairC:'#3a261c',skin:'#fbf8f2',eyes:'dot',top:'hoodie',topC:'#7c7f45',pants:'#4c4436',shoes:'#3a2c20',lw:9},
 wolf:{head:'wolf',skin:'#9a9da3',top:'suit',topC:'#7a5230',tie:'#a03a2a',pants:'#6a4627',hat:'fedora',hatC:'#6a4627',hair:'none',hand:'#9a9da3',lw:8,line:'#1c130d'},
 athlete:{hair:'messy',hairC:'#b9bdc9',skin:'#ffffff',top:'bare',topC:'#ffffff',pants:'#9a86cf',shorts:1,legC:'#ffffff',shoes:null,line:'#7d8aa3',lw:4,eyes:'dot',body:1.12,glow:'#ffffff'},
 picto:{head:'round',headR:62,skin:'#ffffff',hair:'none',top:'tee',topC:'#ffffff',pants:'#ffffff',shoes:'#ffffff',hand:'#ffffff',line:'#ffffff',lw:0,noFace:1,shade:0},
 meme:{head:'round',headR:84,skin:'#ffffff',hat:'cap',hatC:'#2f66b5',hair:'none',top:'tee',topC:'#e0533a',limb:'stick',armC:'#15130f',legC:'#15130f',pants:null,shoes:null,eyes:'round',shade:0,line:'#15130f'},
 stick_king:{head:'human',skin:'#f6ece0',hat:'crown',hatC:'#f2b82e',hair:'none',beard:1,hairC:'#8a6a48',top:'cape',topC:'#c22d25',limb:'stick',armC:'#15130f',legC:'#15130f',pants:null,shoes:null},
 stick_flag:{head:'round',headR:96,skin:'#ffffff',hair:'none',top:'none',limb:'stick',eyes:'line',noBrow:1,shade:0,armC:'#2c8a4a',legC:'#2c8a4a',pants:null,shoes:null,line:'#15130f',lw:5},
 health:{hair:'short',hairC:'#5a3320',lw:9,line:'#111318',top:'tee',topC:'#3d82e0',pants:'#27364d',shoes:'#ffffff',skin:'#f6c19b'},
 sheru2d:{head:'lion',skin:'#eba845',headR:88,mane:'#8a4216',hair:'none',top:'suit',topC:'#f6f1e6',shirt:'#17151a',pants:'#ece6d8',shoes:'#17151a',hand:'#eba845',chain:1,shades:1,lw:7,body:1.18},
 bear2d:{head:'bear',skin:'#8a5a38',hair:'none',top:'vest',topC:'#2f7d6b',shirt:'#f3ead6',pants:'#3a3140',hand:'#8a5a38',body:1.2},
 rabbit2d:{head:'rabbit',skin:'#f1ece6',hair:'none',top:'tee',topC:'#4a7fc4',pants:'#33507f',hand:'#f1ece6',size:.8},
 monkey2d:{head:'monkey',skin:'#8b5a35',muz:'#e9b48e',hair:'none',top:'tee',topC:'#e0533a',pants:'#33507f',hand:'#8b5a35',size:.86},
 fox2d:{head:'fox',skin:'#e8792c',hair:'none',top:'shirt',topC:'#2f8f5b',pants:'#4a3a30',hand:'#e8792c'},
 wolf2d:{head:'wolf',skin:'#8b8f98',hair:'none',top:'vest',topC:'#3a2f46',shirt:'#c9c2cc',pants:'#2c2836',hand:'#8b8f98'},
 elephant2d:{head:'elephant',skin:'#93a5b5',hair:'none',top:'robe',topC:'#7a3a8f',belt:'#ffd23f',hand:'#93a5b5',size:1.12,body:1.25}};
export function toon(x,look,p={}){const o={...BASE,...(typeof look=='string'?LOOKS[look]:look)};const O=o.line,w=o.lw,B=o.body,S=(o.size||1)*(p.s||1),st=o.limb=='stick',lh=250*(o.legs||1),ph=p.walk,wa=p.wamt??(ph==null?0:1),bob=Math.abs(Math.sin(ph||0))*12*wa,lean=p.lean||0;p={...p,mood:p.mood||o.restMood||'neutral'};
 const hipY=-lh+bob,shY=hipY-215*(o.torso||1),tw=66*B;const lw1=st?16:50*Math.min(1.1,B),aw=st?14:42*Math.min(1.1,B);
 x.save();x.scale(S*(p.flip?-1:1),S);if(o.glow){x.shadowColor=o.glow;x.shadowBlur=26}if(p.shadow!==0&&w)ell(x,0,6,tw*1.7,14,'rgba(10,5,15,.28)');x.translate(0,-(p.hop||0));
 const lim=(pts,W0,c)=>{if(st||!w)curve(x,pts,c,W0);else limb(x,pts,W0,c,O,w*.85)};
 const legC=o.pants||o.legC||o.skin;[-1,1].forEach((s,i)=>{const q=Math.sin((ph||0)+(i?PI:0))*wa,l=Math.max(0,Math.cos((ph||0)+(i?PI:0)))*wa;const sp=(p.stance||0)*40;const kx=s*(tw*.5+sp*.6)+q*22,ky=hipY+lh*.5-l*14,fx=s*(tw*.52+sp)+q*56-(l*18),fy=-14-l*32;const a=[[s*tw*.44,hipY-6],[kx,ky],[fx,fy]];lim(a,lw1,o.shorts?(o.legC||o.skin):legC);if(o.shorts)lim([[s*tw*.44,hipY-6],[lerp(s*tw*.44,kx,.8),lerp(hipY,ky,.8)]],lw1*1.25,o.pants);if(o.shoes)rr(x,fx-30+(p.turn||0)*14,fy-12,64,28,[14,20,7,7],o.shoes,w?O:null,w*.85);else if(!st)ell(x,fx+4,fy+4,28,14,o.legC||o.skin,O,w*.8);else curve(x,[[fx,fy+6],[fx+24*((p.turn||0)<0?-1:1),fy+8]],legC,lw1)});
 x.translate(0,hipY);x.rotate(lean);x.translate(0,-hipY);
 const A=p.A||[[.22,.3],[.22,.3]],handC=o.hand||o.skin,arm=i=>{const s=i?1:-1,[a,b]=A[i],sx=s*(st&&o.top=='none'?0:tw*.92),sy=shY+(st&&o.top=='none'?26:26),l1=100,l2=96;const e=[sx+s*Math.sin(a)*l1,sy+Math.cos(a)*l1],h=[e[0]+s*Math.sin(a+b)*l2,e[1]+Math.cos(a+b)*l2];const sl=o.armC||(['bare','fur'].includes(o.top)?o.skin:o.top=='vest'?o.shirt:o.topC);lim([[sx,sy],e,h],aw,dkIf(sl,i&&o.shade&&!st&&w));if(!st)ell(x,h[0],h[1],aw*.52,null,handC,w?O:null,w*.8);else if(o.hand)ell(x,h[0],h[1],15,null,handC);return h};
 const behind=[A[0][0]<0,A[1][0]<0],HND=[0,0];[0,1].forEach(i=>{if(behind[i])HND[i]=arm(i)});
 if(o.hair=='long')at(x,(p.head||0)*20,shY-o.headR*.95,1,(p.head||0)*.6,x=>blob(x,[[-o.headR*.9,-o.headR*.5],[o.headR*.9,-o.headR*.5],[o.headR*1.15,o.headR*1.3],[o.headR*.7,o.headR*2.2],[-o.headR*.7,o.headR*2.2],[-o.headR*1.15,o.headR*1.3]],dk(o.hairC,-.15),O,w));
 if(o.top=='cape')blob(x,[[-tw*.7,shY+8],[tw*.7,shY+8],[tw*1.7,hipY+130],[0,hipY+160],[-tw*1.7,hipY+130]],o.topC,O,w);
 if(st&&(o.top=='none'||o.top=='cape'))curve(x,[[0,shY-30],[0,hipY]],o.armC,16);
 else{const hem={dress:120,robe:178,fur:46}[o.top]||8,flare={dress:1.55,robe:1.36,fur:1.2}[o.top]||.94;const T=()=>{x.beginPath();spl(x,[[-tw*.98,shY+14],[-tw*.42,shY-10],[tw*.42,shY-10],[tw*.98,shY+14],[tw*(o.top=='dress'?.78:1.0),shY+120],[tw*flare,hipY+hem],[0,hipY+hem+10],[-tw*flare,hipY+hem],[-tw*(o.top=='dress'?.78:1.0),shY+120]],true)};T();fs(x,o.topC,w?O:null,w);x.save();T();x.clip();
  if(o.shade&&w){x.fillStyle=dk(o.topC,-.18);x.beginPath();x.ellipse(tw*1.15,(shY+hipY)/2+20,tw*.5,250,0,0,7);x.fill()}
  if(o.camo){const R=rng(4);for(let i=0;i<16;i++)ell(x,(R()-.5)*tw*2.4,shY+R()*250,16+R()*16,10+R()*10,o.camo)}
  if(o.top=='fur'){const R=rng(2);for(let i=0;i<12;i++)ell(x,(R()-.5)*tw*2.2,shY+20+R()*230,9+R()*8,null,dk(o.topC,-.35))}
  if(o.top=='suit'||o.top=='vest'){poly(x,[[-tw*.42,shY-14],[tw*.42,shY-14],[0,shY+135]],o.shirt||'#f7f4ee',O,w*.7);if(o.tie)poly(x,[[-12,shY],[12,shY],[17,shY+92],[0,shY+118],[-17,shY+92]],o.tie,O,w*.6);curve(x,[[0,shY+135],[0,hipY+20]],O,w*.7);for(let i=0;i<2;i++)ell(x,-14,shY+158+i*36,5,null,O)}
  if(o.top=='hoodie')rr(x,-tw*.62,hipY-74,tw*1.24,56,16,dk(o.topC,-.12),O,w*.7);
  if(o.top=='shirt'||o.top=='uniform'){curve(x,[[0,shY],[0,hipY+20]],O,w*.6);for(let i=0;i<4;i++)ell(x,8,shY+30+i*45,4,null,O)}
  if(o.top=='bare'){curve(x,[[-tw*.7,shY+80],[-tw*.1,shY+92]],O,w);curve(x,[[tw*.7,shY+80],[tw*.1,shY+92]],O,w);curve(x,[[0,shY+30],[0,hipY-20]],O,w);for(let i=0;i<3;i++)curve(x,[[-tw*.32,shY+118+i*30],[tw*.32,shY+118+i*30]],O,w*.8)}
  if(o.belt)x.fillStyle=o.belt,x.fillRect(-200,hipY-26,400,24);x.restore();T();fs(x,null,w?O:null,w);
  if(o.top=='hoodie')blob(x,[[-tw*.8,shY+2],[0,shY-36],[tw*.8,shY+2],[tw*.5,shY+34],[0,shY+46],[-tw*.5,shY+34]],dk(o.topC,-.1),O,w*.85);
  if(o.chain){curve(x,[[-tw*.4,shY-4],[0,shY+82],[tw*.4,shY-4]],O,15);curve(x,[[-tw*.4,shY-4],[0,shY+82],[tw*.4,shY-4]],'#ffcc33',9);ell(x,0,shY+90,15,null,'#ffcc33',O,w*.6)}}
 [0,1].forEach(i=>{if(!behind[i])HND[i]=arm(i)});
 const neck=o.head=='round'?10:22;if(w&&!st&&o.head=='human')limb(x,[[0,shY],[0,shY-neck]],30,dk(o.skin,-.14),O,w*.8);
 at(x,(p.head||0)*20,shY-neck-o.headR*.86,1,(p.head||0)*.6,x=>{const R=o.headR;HEADS[o.head](x,o,p);if(!o.noFace)faceOn(x,o,p);
  if(o.beard){const c=o.hairC;x.beginPath();x.moveTo(-R*.84,R*.1);x.quadraticCurveTo(-R*.8,R*1.25,0,R*1.34);x.quadraticCurveTo(R*.8,R*1.25,R*.84,R*.1);x.quadraticCurveTo(R*.5,R*.42,R*.42,R*.3);x.quadraticCurveTo(0,R*.12,-R*.42,R*.3);x.quadraticCurveTo(-R*.5,R*.42,-R*.84,R*.1);fs(x,c,O,w*.8);const m={...p};x.save();faceOn(x,{...o,eyes:'line',eyeY:-9e3,mouthC:dk(c,-.55),blush:0,mouthY:R*.6},m);x.restore()}
  if(o.hair&&HAIR[o.hair])HAIR[o.hair](x,R,o,o.hairC);if(o.hat)HAT[o.hat](x,R,o,o.hatC);
  if(o.shades){const d=(p.shades??0)*R*.5,tx=(p.turn||0)*R*.3;for(const s of[-1,1])rr(x,tx+s*R*.4-R*.31,-R*.36+d,R*.62,R*.4,[8,8,20,20],'#141218',O,w*.6);curve(x,[[tx-R*.1,-R*.24+d],[tx+R*.1,-R*.24+d]],'#141218',10);for(const s of[-1,1])curve(x,[[tx+s*R*.4-R*.18,-R*.26+d],[tx+s*R*.4,-R*.12+d]],'rgba(255,255,255,.5)',5)}
  if(o.rim){x.strokeStyle=o.rim;x.lineWidth=7;x.beginPath();x.arc(0,0,R-3,-1.2,.9);x.stroke()}});
 x.restore();return HND.map(h=>[h[0]*S*(p.flip?-1:1),h[1]*S])}
const dkIf=(c,k)=>k&&c&&c[0]=='#'?dk(c,-.1):c;
export{dk};
