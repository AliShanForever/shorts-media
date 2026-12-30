// Stickman kit: story people made of simple shapes, one fixed rig. Engine adapted from github.com/krishnagoswami52/stickman-skill (MIT, see LICENSE-stickman-skill.txt); sets and vertical layout are ours.
// ===== STICKMAN ENGINE: core. Canvas helpers, layers, camera, finish, and the renderAt wrapper. =====
// A film sets FILM = {dur, cuts, cam(shot,u,t), draw(t,c)} and the wrapper does the rest.
const W=1080,H=1920,FPS=30;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const ease=t=>{t=clamp(t);return t*t*(3-2*t)};
const easeIO=t=>{t=clamp(t);return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2};
const seg=(t,a,b)=>clamp((t-a)/(b-a));
// keyframes: kf(t,[[t0,v0],[t1,v1]...]) smooth between keys. Every pose value goes through this.
function kf(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return lerp(k[i-1][1],k[i][1],ease((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]}
// seeded random. Always consume r() whatever the branch, or props change at a cut.
function rng(seed){let s=seed>>>0;return()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}}
function mk(w=W,h=H){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
const ctx=mk().getContext('2d');
// Layers are created on first use: layer('bg') etc.
const L={tmp:mk(),tmp2:mk()};
function clr(c){const x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.filter='none';x.globalAlpha=1;x.globalCompositeOperation='source-over';return x}
function camT(x,c,pf=1){const z=1+(c.z-1)*pf,cx=W/2+(c.x-W/2)*pf,cy=H/2+(c.y-H/2)*pf;x.setTransform(z,0,0,z,W/2-cx*z,H/2-cy*z)}
// layer(name,cam,parallax): clears the layer, applies the camera, returns the context.
function layer(name,cam,pf=1){if(!L[name])L[name]=mk();const x=clr(L[name]);if(cam)camT(x,cam,pf);return x}
function blit(dst,src,blur=0,alpha=1,mode='source-over'){dst.save();dst.globalAlpha=alpha;dst.globalCompositeOperation=mode;dst.filter=blur>.4?`blur(${blur}px)`:'none';dst.drawImage(src,0,0);dst.restore()}
// comp([['bg',blur,alpha],...]): draw layers bottom to top onto the screen.
function comp(list){ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.filter='none';ctx.globalCompositeOperation='source-over';ctx.fillStyle='#120a1c';ctx.fillRect(0,0,W,H);for(const [n,b=0,a=1,m] of list)if(L[n])blit(ctx,L[n],b,a,m)}
// wet floor reflection of a layer about a world line y. Long soft smear, never discs.
function reflect(name,wy,cam,a=.24,bl=5){const y=H/2+(wy-cam.y)*cam.z;ctx.save();ctx.beginPath();ctx.rect(0,y,W,H-y);ctx.clip();ctx.globalAlpha=a;ctx.filter=`blur(${bl}px)`;ctx.translate(0,2*y);ctx.scale(1,-1);ctx.drawImage(L[name],0,0);ctx.restore()}
function limb(x,p0,p1,w0,w1,col){const dx=p1[0]-p0[0],dy=p1[1]-p0[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l;
 x.fillStyle=col;x.beginPath();x.moveTo(p0[0]+nx*w0/2,p0[1]+ny*w0/2);x.lineTo(p1[0]+nx*w1/2,p1[1]+ny*w1/2);
 x.arc(p1[0],p1[1],w1/2,Math.atan2(ny,nx),Math.atan2(ny,nx)+Math.PI,true);x.lineTo(p0[0]-nx*w0/2,p0[1]-ny*w0/2);
 x.arc(p0[0],p0[1],w0/2,Math.atan2(-ny,-nx),Math.atan2(-ny,-nx)+Math.PI,true);x.closePath();x.fill()}
// two-bone IK. over = how far the target was out of reach (audited).
function ik(s,t,a,b,dir){let dx=t[0]-s[0],dy=t[1]-s[1],d=Math.hypot(dx,dy);const reach=a+b-.5;let tt=t;
 if(d>reach){dx*=reach/d;dy*=reach/d;d=reach;tt=[s[0]+dx,s[1]+dy]}
 d=Math.max(d,Math.abs(a-b)+1);const ca=clamp((a*a+d*d-b*b)/(2*a*d),-1,1),ang=Math.atan2(dy,dx)+dir*Math.acos(ca);
 return {e:[s[0]+Math.cos(ang)*a,s[1]+Math.sin(ang)*a],h:tt,over:Math.max(0,Math.hypot(t[0]-s[0],t[1]-s[1])-reach)}}
const grainTile=(()=>{const c=mk(256,256),x=c.getContext('2d'),id=x.createImageData(256,256),r=rng(7);for(let i=0;i<id.data.length;i+=4){const v=r()*255;id.data[i]=id.data[i+1]=id.data[i+2]=v;id.data[i+3]=255}x.putImageData(id,0,0);return c})();
// vignette, warm grade, moving grain. warm 0..1 lifts the grade for golden moments.
function finish(x,t,warm=0){const g=x.createRadialGradient(W/2,H/2,H*.45,W/2,H/2,H*1.05);g.addColorStop(0,'rgba(20,8,30,0)');g.addColorStop(1,'rgba(20,8,34,.6)');x.fillStyle=g;x.fillRect(0,0,W,H);
 x.save();x.globalCompositeOperation='soft-light';x.globalAlpha=.5;x.fillStyle=`rgb(255,${180+warm*30},${150+warm*10})`;x.fillRect(0,0,W,H);x.restore();
 x.save();x.globalAlpha=.05;x.globalCompositeOperation='overlay';const fi=0;x.translate(-((fi*97)%256),-((fi*57)%256));x.fillStyle=x.createPattern(grainTile,'repeat');x.fillRect(0,0,W+256,H+256);x.restore()}
function fadeTo(x,a){if(a>0){x.setTransform(1,0,0,1,0,0);x.fillStyle=`rgba(10,5,18,${a})`;x.fillRect(0,0,W,H)}}
// ---- timeline + reports -----
const EVENTS=[];const say=(t,k,o={})=>EVENTS.push(Object.assign({t,k},o));
let REPORT=null; // filled per frame for audit.py
function report(id,p,extra={}){if(!REPORT)return;REPORT.people[id]=Object.assign({x:p.x,y:p.y,s:p.s,face:p.face||1,walk:!!p.walk,settle:!!p.settle,hand:p._h,over:p._over,elbow:p._e,tuck:p.tuck||{},world:p._w||null},extra)}
// contact(name,a,b): two world points that must stay together (hand on prop). Audited to 3 px.
function contact(name,a,b){if(REPORT)REPORT.contacts.push([name,a,b])}
// ===== STICKMAN ENGINE: characters. One rig, fixed proportions, so identity never drifts. =====
const INK='#1c1a2b';
const HERO={skin:'#F8E9CC',cloth:'#FF6B5E',hood:'#E4493F',hand:'#F8E9CC',face:INK,leg:'#2C2A49',shoe:'#17141F',finger:INK};
const FRIEND={skin:'#17141F',cloth:'#F6B73C',hood:'#D9962A',hand:'#17141F',face:'#FFFFFF',leg:'#3A2F55',shoe:'#17141F',finger:'#5b5468'};
const WOMAN={skin:'#E9C6A0',cloth:'#2DB2AE',hood:'#187E86',hand:'#E9C6A0',face:INK,leg:'#2C2A49',shoe:'#17141F',finger:INK,hair:'#3A2230'};
const STRANGER={skin:'#C9C3CF',cloth:'#2A2536',hood:'#191622',hand:'#C9C3CF',face:'#17141F',leg:'#17141F',shoe:'#0f0d15',finger:'#17141F',coat:true};
const GUEST_A={skin:'#17141F',cloth:'#7A56A0',hood:'#5C3F80',hand:'#17141F',face:'#FFFFFF',leg:'#2C2A49',shoe:'#17141F',finger:'#5b5468'};
const GUEST_B={skin:'#E9C7A2',cloth:'#3A5C9A',hood:'#223A6C',hand:'#E9C7A2',face:INK,leg:'#2C2A49',shoe:'#17141F',finger:INK};
// rig units: full figure height is about 800 at s=1
const UA=102,FA=98,HR=96,TH=235,THIGH=130,SHIN=130,STANDY=TH+250,TW=215;
/* pose p: x,y,s  face(1 right,-1 left)  breath  look lookY blink brow sad mouth mouthW open wide laugh tilt headX headY
   hands{l,r}(rig units) showH{l,r} tuck{l,r} walk feet{l,r} noLegs noFace bend(hip lean radians)
   accessories: hat glasses glassY glassR  coat flutter: flut time
   Idle arms end with no hand, on purpose. Show a hand only when it is doing something. */
function drawPerson(x,ch,p){x.save();x.translate(p.x,p.y);x.scale(p.s,p.s);const br=Math.sin(p.breath||0)*3,face=p.face||1;
 const ft=p.feet||{l:[-48,STANDY],r:[48,STANDY]};
 if(!p.noLegs)for(const k of (face<0?['r','l']:['l','r'])){const hip=[k=='l'?-46:46,TH-14],f=ft[k],r=ik(hip,f,THIGH,SHIN,face<0?1:-1);limb(x,hip,r.e,62,50,ch.leg);limb(x,r.e,r.h,50,38,ch.leg);
  x.fillStyle=ch.shoe;x.beginPath();x.roundRect(r.h[0]-(face<0?58:20),r.h[1]+6,78,28,13);x.fill()}
 if(p.bend){x.translate(0,TH-14);x.rotate(p.bend);x.translate(0,-(TH-14))}
 x.fillStyle=ch.hood;x.beginPath();x.ellipse(-8,-30+br,98,70,0,0,7);x.fill();
 if(ch.coat){const fl=p.flut||0,fa=Math.sin((p.time||0)*5.5),fb=Math.sin((p.time||0)*4.1+1),hem=TH+150;
  x.fillStyle=ch.cloth;x.beginPath();x.moveTo(-TW/2,70);x.quadraticCurveTo(-TW/2,-5,-TW/2+60,-8+br);x.lineTo(TW/2-60,-8+br);x.quadraticCurveTo(TW/2,-5,TW/2,70);
  x.quadraticCurveTo(TW/2+8,TH,TW/2+34+fl*(20+fa*20),hem+fb*fl*10);x.quadraticCurveTo(50,hem+24+fa*fl*12,0,hem+8);x.quadraticCurveTo(-60,hem+24-fb*fl*12,-TW/2-34-fl*(46+fb*20),hem-fa*fl*12);x.quadraticCurveTo(-TW/2-8,TH,-TW/2,70);x.closePath();x.fill();
  x.strokeStyle=ch.hood;x.lineWidth=7;x.lineCap='round';x.beginPath();x.moveTo(0,10);x.lineTo(0,hem);x.stroke();x.lineWidth=16;x.beginPath();x.moveTo(-TW/2+6,TH-20);x.lineTo(TW/2-6,TH-20);x.stroke();
  x.fillStyle=ch.hood;x.beginPath();x.moveTo(-70,-10);x.lineTo(0,70);x.lineTo(70,-10);x.lineTo(30,-16);x.lineTo(0,18);x.lineTo(-30,-16);x.closePath();x.fill()}
 else{x.fillStyle=ch.cloth;x.beginPath();x.moveTo(-TW/2,TH);x.lineTo(-TW/2,60);x.quadraticCurveTo(-TW/2,-5,-TW/2+60,-8+br);x.lineTo(TW/2-60,-8+br);x.quadraticCurveTo(TW/2,-5,TW/2,60);x.lineTo(TW/2,TH);x.quadraticCurveTo(0,TH+14,-TW/2,TH);x.closePath();x.fill();
  x.strokeStyle=ch.hood;x.lineWidth=14;x.lineCap='round';x.beginPath();x.arc(0,-8+br,52,.15*Math.PI,.85*Math.PI);x.stroke();x.lineWidth=6;x.globalAlpha=.55;x.beginPath();x.moveTo(-60,TH-90);x.lineTo(60,TH-90);x.stroke();x.globalAlpha=1}
 const sh={l:[-TW/2+34,34+br],r:[TW/2-34,34+br]},hd=p.hands||{};p._h={};p._over={};p._e={};
 for(const k of ['l','r']){const s=sh[k],tgt=hd[k]||[s[0]+(k=='l'?-24:24),s[1]+UA+FA-14],side=k=='l'?1:-1;
  // walking: elbows trail the direction of travel. A tucked arm folds toward the body to hold something close.
  const dir=(p.tuck&&p.tuck[k])?-side:(p.walk?(face>0?1:-1):side),r=ik(s,tgt,UA,FA,dir);
  limb(x,s,r.e,66,54,ch.hood);limb(x,r.e,r.h,54,44,ch.hood);limb(x,s,r.e,58,48,ch.cloth);limb(x,r.e,r.h,46,38,ch.cloth);
  if(p.showH&&p.showH[k]){const a=Math.atan2(r.h[1]-r.e[1],r.h[0]-r.e[0]);x.save();x.translate(r.h[0],r.h[1]);x.rotate(a);x.fillStyle=ch.hand;x.beginPath();x.roundRect(-4,-12,32,24,12);x.fill();x.restore()}
  p._h[k]=r.h;p._over[k]=r.over;p._e[k]=r.e}
 x.save();x.translate(p.headX||0,-HR-20+br+(p.headY||0));x.rotate(p.tilt||0);
 if(ch.hair){x.fillStyle=ch.hair;x.beginPath();x.moveTo(-HR-16,44);x.quadraticCurveTo(-HR-24,-HR-22,0,-HR-16);x.quadraticCurveTo(HR+24,-HR-22,HR+16,44);x.quadraticCurveTo(HR+8,66,HR-18,62);x.lineTo(-HR+18,62);x.quadraticCurveTo(-HR-8,66,-HR-16,44);x.fill()}
 x.fillStyle=ch.skin;x.beginPath();x.arc(0,0,HR,0,7);x.fill();
 if(ch.hair){x.fillStyle=ch.hair;x.beginPath();x.moveTo(-HR-4,-6);x.quadraticCurveTo(-HR+4,-HR-10,10,-HR-6);x.quadraticCurveTo(HR+4,-HR+4,HR+4,-6);x.quadraticCurveTo(HR-16,-52,44,-58);x.quadraticCurveTo(-30,-44,-HR-4,-6);x.fill()}
 if(!p.noFace){const lk=p.look||0,ly=p.lookY||0,fx=lk*46,fy=ly*18+6;x.strokeStyle=ch.face;x.fillStyle=ch.face;x.lineCap='round';const bl=p.blink||0;
  for(let i=0;i<2;i++){const e=(i?30:-30)+fx*(i?1.1:.9);x.lineWidth=8;
   if(p.laugh){x.beginPath();x.arc(e,fy+6,13,Math.PI*1.1,Math.PI*1.9);x.stroke()}
   else if(bl>.5){x.beginPath();x.moveTo(e-12,fy);x.lineTo(e+12,fy);x.stroke()}
   else{x.beginPath();x.ellipse(e,fy,7,13*(1-bl*1.6)+2+(p.wide||0)*4,0,0,7);x.fill()}
   // brows: positive sad lifts the inner end. Negative sad reads angry.
   const by=fy-30-(p.brow||0)*7,sl=(p.sad||0)*8*(i?-1:1);x.lineWidth=6;x.beginPath();x.moveTo(e-14,by+sl);x.lineTo(e+14,by-sl);x.stroke()}
  const m=p.mouth||0,my=fy+44,mx=fx*.95,mw=p.mouthW||26;x.lineWidth=7;x.beginPath();
  if(p.open>.02){x.ellipse(mx,my+6,14+p.open*7,5+p.open*17,0,0,7);x.fill()}else{x.moveTo(mx-mw,my-m*5);x.quadraticCurveTo(mx,my+m*22,mx+mw,my-m*5);x.stroke()}
  if(p.glasses){x.save();x.translate(0,p.glassY||0);x.rotate(p.glassR||0);x.fillStyle='#0d0b14';for(const s of [-1,1]){x.beginPath();x.roundRect(fx+s*32-26,fy-15,52,31,12);x.fill()}x.strokeStyle='#0d0b14';x.lineWidth=5;x.beginPath();x.moveTo(fx-8,fy-6);x.lineTo(fx+8,fy-6);x.moveTo(fx-58,fy-6);x.lineTo(-92,fy-14);x.moveTo(fx+58,fy-6);x.lineTo(92,fy-14);x.stroke();x.strokeStyle='rgba(255,255,255,.28)';x.lineWidth=3;x.beginPath();x.moveTo(fx-48,fy+7);x.lineTo(fx-34,fy-7);x.stroke();x.restore()}}
 if(p.hat){x.fillStyle='#14111B';x.beginPath();x.ellipse(0,-68,150,20,0,0,7);x.fill();x.beginPath();x.moveTo(-82,-70);x.quadraticCurveTo(-78,-165,-30,-168);x.quadraticCurveTo(0,-154,30,-168);x.quadraticCurveTo(78,-165,82,-70);x.closePath();x.fill();x.fillStyle='#8E2F2C';x.fillRect(-81,-94,162,18);x.strokeStyle='rgba(255,190,150,.32)';x.lineWidth=3;x.beginPath();x.moveTo(-140,-62);x.quadraticCurveTo(0,-48,140,-62);x.stroke()}
 x.restore();x.restore()}
// Rim light: a tinted, offset copy of the silhouette under the figure. Legs are skipped because rim on dark trousers reads as an outline.
function personRim(dst,ch,p,rimCol='rgba(255,196,150,1)',dx=4,dy=-1){const qr=Object.assign({},p,{noLegs:true}),t2=L.tmp2,tc=t2.getContext('2d');tc.setTransform(1,0,0,1,0,0);tc.globalCompositeOperation='source-over';tc.clearRect(0,0,W,H);tc.setTransform(dst.getTransform());drawPerson(tc,ch,qr);tc.setTransform(1,0,0,1,0,0);tc.globalCompositeOperation='source-in';tc.fillStyle=rimCol;tc.fillRect(0,0,W,H);tc.globalCompositeOperation='source-over';dst.save();dst.setTransform(1,0,0,1,0,0);dst.drawImage(t2,dx,dy);dst.restore();drawPerson(dst,ch,p);return p}
// actor(x,id,ch,p,cam): rim + draw + report for audit. Use this for every character.
function actor(x,id,ch,p,cam,rim='rgba(255,196,150,1)',side=1){personRim(x,ch,p,rim,side*(3+1.4*(cam?cam.z:1)),-1);report(id,p);return p}
// rig-space hand point to world, and back
const h2w=(p,k)=>[p.x+p._h[k][0]*p.s,p.y+p._h[k][1]*p.s];
const w2l=(p,w)=>[(w[0]-p.x)/p.s,(w[1]-p.y)/p.s];
// ===== STICKMAN ENGINE: motion. Planted-foot walking and small acting helpers. =====
const blinkAt=(t,l)=>{for(const b of l)if(t>b&&t<b+.16)return Math.sin((t-b)/.16*Math.PI);return 0};
// speaking mouth for on-screen talk between times a and b
const talk=(t,a,b,sp=10)=>(t>a&&t<b)?(.22+.34*Math.abs(Math.sin(t*sp)*Math.sin(t*sp*.37+1))):0;
// accelerate, cruise, decelerate. A sine ease over a whole walk makes the first step take far too long.
const ramp=(t,a,b,r=.14)=>{const u=seg(t,a,b);return u<r?u*u/(2*r*(1-r)):u>1-r?1-(1-u)*(1-u)/(2*r*(1-r)):(u-r/2)/(1-r)};
// path through world points on the floor, 0..1 by length
function pathFn(pts){const L_=[0];for(let i=1;i<pts.length;i++)L_.push(L_[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));const T=L_[L_.length-1]||1;
 return u=>{const d=clamp(u)*T;let i=1;while(i<pts.length-1&&L_[i]<d)i++;const k=(d-L_[i-1])/((L_[i]-L_[i-1])||1);return [lerp(pts[i-1][0],pts[i][0],k),lerp(pts[i-1][1],pts[i][1],k)]}}
const stepF=(U,n)=>{const q=U*n,i=Math.floor(q),f=q-i;return {st:clamp((i+.5)/n),sw:clamp(lerp((i-.5)/n,(i+1.5)/n,ease(f))),lift:Math.sin(f*Math.PI)*(U<1?1:0),even:i%2==0,f,i}};
/* makeWalk({pts:[[x,floorY],...],t0,t1,steps,scale:y=>s})
   w.at(t) returns {c:[x,y],s,lW,rW,bob,moving,U}. The walk's clock is position along the path,
   so a stance foot never slides. w.plants() gives footfall times for the sound mix. */
function makeWalk(o){const P=pathFn(o.pts),sc=o.scale||(()=>o.s||.66),n=o.steps;
 const U=t=>ramp(t,o.t0,o.t1,o.r||.14);
 return {U,P,at(t){const u=U(t),c=P(u),s=sc(c[1]),F=stepF(u,n),a=P(F.st),b0=P(F.sw),b=[b0[0],b0[1]-F.lift*34*s],moving=u>0&&u<1;return {c,s,lW:F.even?a:b,rW:F.even?b:a,bob:Math.sin(F.f*Math.PI)*7*(moving?1:0)*s,moving,U:u}},
  plants(dur=60){const out=[];let pn=null;for(let f=0;f<dur*30;f++){const t=f/30,u=U(t);if(u>0&&u<1){const i=stepF(u,n).i;if(pn!==null&&i!==pn)out.push(t);pn=i}}return out}}}
/* standOn: pose fields for someone standing at floor point c at scale s. */
const standY=(floorY,s)=>floorY-(STANDY+22)*s;
/* walkPose(p,w,{lat}): adds planted feet, swinging free arms and walk flag. Set p.face first.
   Clear any tuck on a free arm. Pass arms:false when the hands hold something. */
function walkPose(p,w,o={}){const lat=(o.lat??42)*w.s,toL=q=>[(q[0]-p.x)/p.s,(q[1]-p.y)/p.s-22];p.y-=w.bob;
 const l=[w.lW[0]-lat,w.lW[1]],r=[w.rW[0]+lat,w.rW[1]];p.feet={l:toL(l),r:toL(r)};p._w={l,r};
 if(w.moving){p.walk=true;if(o.arms!==false){const sw=clamp((p.face||1)*(w.rW[0]-w.lW[0])/w.s/110,-1,1);p.hands=Object.assign(p.hands||{},{l:[-96+sw*38,222],r:[96-sw*38,222]})}}else p.settle=true;return p}
// ===== STICKMAN ENGINE: props. Draw grip hands AFTER the prop so fingers wrap over it. =====
function gripHand(x,gx,gy,a,ch,s){x.save();x.translate(gx,gy);x.rotate(a);x.scale(s,s);x.fillStyle=ch.hand;x.beginPath();x.roundRect(-21,-20,42,40,14);x.fill();x.strokeStyle=ch.finger;x.lineWidth=2.6;x.lineCap='round';for(const y of [-8,2,12]){x.beginPath();x.moveTo(-15,y);x.lineTo(13,y);x.stroke()}x.restore()}
function cupGrip(x,cx,cy,a,ch,s){x.save();x.translate(cx,cy);x.rotate(a);x.scale(s,s);x.fillStyle=ch.hand;x.beginPath();x.roundRect(-40,-34,76,46,18);x.fill();x.strokeStyle=ch.finger;x.lineWidth=3;x.lineCap='round';for(const y of [-21,-10,1]){x.beginPath();x.moveTo(-24,y);x.lineTo(30,y);x.stroke()}x.restore()}
function openHand(x,hx,hy,fl,ch,s){x.save();x.translate(hx,hy);x.rotate(lerp(0,1.25,fl));x.scale(s,s);x.fillStyle=ch.hand;x.beginPath();x.roundRect(-20,-30,40,56,16);x.fill();x.strokeStyle=ch.hand;x.lineCap='round';x.lineWidth=9;for(let i=0;i<4;i++){const a=-.3+i*.2,fx=-14+i*9.5;x.beginPath();x.moveTo(fx,-24);x.lineTo(fx+Math.sin(a)*46,-24-Math.cos(a)*46);x.stroke()}x.beginPath();x.moveTo(-18,0);x.lineTo(-46,-20);x.stroke();x.restore()}
// ---- umbrella: g = grip point, a = tilt, s = scale -----
const SHAFT_UP=525,SHAFT_DN=150,CAN_W=330,CAN_H=165;
function umbrellaGeo(g,a,s){const d=[Math.sin(a),-Math.cos(a)];return {d,top:[g[0]+d[0]*SHAFT_UP*s,g[1]+d[1]*SHAFT_UP*s],bot:[g[0]-d[0]*SHAFT_DN*s,g[1]-d[1]*SHAFT_DN*s],g,a,s}}
function drawUmbrella(x,u){const {top,bot,a,s}=u;x.strokeStyle='#D9D2DE';x.lineWidth=11*s;x.lineCap='round';x.beginPath();x.moveTo(top[0],top[1]);x.lineTo(bot[0],bot[1]);x.stroke();
 x.strokeStyle='#5A2F2A';x.lineWidth=15*s;x.beginPath();x.moveTo(bot[0],bot[1]-20*s);x.lineTo(bot[0],bot[1]);x.arc(bot[0]+24*s,bot[1],24*s,Math.PI,0,true);x.stroke();
 x.save();x.translate(top[0],top[1]);x.rotate(a);x.scale(s,s);const n=6,w=CAN_W,h=CAN_H;x.beginPath();x.moveTo(-w,h);x.quadraticCurveTo(-w*.82,-h*.1,0,-4);x.quadraticCurveTo(w*.82,-h*.1,w,h);for(let i=n;i>0;i--){const x1=-w+2*w*(i-1)/n,xm=-w+2*w*(i-.5)/n;x.quadraticCurveTo(xm,h-34,x1,h)}x.closePath();
 const g=x.createLinearGradient(-w,0,w,0);g.addColorStop(0,'#55D6CC');g.addColorStop(.45,'#2DB2AE');g.addColorStop(1,'#187E86');x.fillStyle=g;x.fill();x.strokeStyle='rgba(12,60,70,.5)';x.lineWidth=4;for(let i=1;i<n;i++){const k=-w+2*w*i/n;x.beginPath();x.moveTo(0,0);x.quadraticCurveTo(k*.62,h*.15,k,h-14);x.stroke()}x.fillStyle='#D9D2DE';x.beginPath();x.roundRect(-6,-24,12,26,5);x.fill();x.restore()}
// ---- cup: origin at the base. tilt toward the mouth so the coffee shows. -----
function drawCup(x,cx,cy,s,tilt=0,rip=0){x.save();x.translate(cx,cy);x.rotate(tilt);x.scale(s,s);x.strokeStyle='#F2E7D6';x.lineWidth=9;x.beginPath();x.arc(46,-40,17,-1.5,1.5);x.stroke();x.fillStyle='#F2E7D6';x.beginPath();x.moveTo(-44,-66);x.lineTo(44,-66);x.lineTo(30,0);x.lineTo(-30,0);x.closePath();x.fill();x.fillStyle='#E6D9C6';x.beginPath();x.ellipse(0,-66,44,9,0,0,7);x.fill();x.fillStyle='#4A2616';x.beginPath();x.ellipse(0,-66,37,6.5,0,0,7);x.fill();
 if(rip>.01){x.strokeStyle=`rgba(190,130,90,${rip})`;x.lineWidth=1.3;for(const q of [.35,.65,.92]){x.beginPath();x.ellipse(0,-66,37*q,6.5*q,0,0,7);x.stroke()}}x.restore()}
function saucer(x,cx,cy,s){x.fillStyle='#E6D6C0';x.beginPath();x.ellipse(cx,cy+2,74*s,9*s,0,0,7);x.fill()}
// ---- table seen side on. top at y; for a foreground table draw on a layer over the figures. -----
function sideTable(x,x0,x1,y,leg=270){const c=(x0+x1)/2;x.fillStyle='#5A2F2A';x.fillRect(c-18,y+20,36,leg);x.fillStyle='#17141F';x.beginPath();x.ellipse(c,y+24+leg,120,13,0,0,7);x.fill();x.fillStyle='#8A4A3A';x.beginPath();x.roundRect(x0,y,x1-x0,28,10);x.fill()}
function sideChair(x,cx,floorY,face=1){const b=cx-face*78;x.fillStyle='#5A2F2A';x.fillRect(b-11,floorY-488,22,330);x.fillRect(cx-85,floorY-168,170,18);x.fillRect(cx+69,floorY-150,16,150);x.fillRect(cx-85,floorY-150,16,150)}
// ---- pistol, held in world space. a is the barrel angle. -----
function drawGun(x,h,a,s,ch){x.save();x.translate(h[0],h[1]);x.scale(-s,s);x.rotate(-a);x.fillStyle='#3D3A4E';x.beginPath();x.roundRect(-14,-38,132,30,6);x.fill();x.fillStyle='#17141F';x.fillRect(4,-14,94,10);x.fillStyle='#4A2F2A';x.beginPath();x.moveTo(-14,-10);x.lineTo(22,-10);x.lineTo(14,52);x.lineTo(-20,52);x.closePath();x.fill();x.fillStyle=ch.hand;x.beginPath();x.roundRect(-30,-16,62,58,20);x.fill();x.strokeStyle=ch.finger;x.lineWidth=3;for(const y of [-2,12,26]){x.beginPath();x.moveTo(-14,y);x.lineTo(28,y);x.stroke()}x.restore()}
function drawBullet(x,px,py,a,trail,s=1){x.save();x.translate(px,py);x.rotate(a);x.scale(s,s);if(trail>0){const g=x.createLinearGradient(0,0,trail,0);g.addColorStop(0,'rgba(255,236,200,.62)');g.addColorStop(1,'rgba(255,236,200,0)');x.fillStyle=g;x.beginPath();x.moveTo(6,-4);x.lineTo(trail,0);x.lineTo(6,4);x.closePath();x.fill()}x.fillStyle='#E0AE50';x.fillRect(-6,-6,32,12);x.fillStyle='#B8703C';x.beginPath();x.moveTo(-6,-6);x.quadraticCurveTo(-22,-5,-28,0);x.quadraticCurveTo(-22,5,-6,6);x.closePath();x.fill();x.fillStyle='#8A6A2E';x.fillRect(22,-6,4,12);x.restore()}
function muzzle(x,px,py,R0,seed){x.save();x.translate(px,py);x.globalCompositeOperation='screen';x.rotate(seed*.7);const n=9,star=(k,o)=>{x.beginPath();for(let i=0;i<n*2;i++){const a=i/(n*2)*Math.PI*2,r=i%2?R0*.28:R0*k*(o?(.7+.3*Math.sin(i*2.1)):1);i?x.lineTo(Math.cos(a)*r,Math.sin(a)*r):x.moveTo(Math.cos(a)*r,Math.sin(a)*r)}x.closePath();x.fill()};x.fillStyle='#FFD08A';star(1,1);x.fillStyle='#FFF5DC';x.scale(.5,.5);star(.9,0);x.restore()}
// ---- wall clock. secA, minA in radians. -----
function drawClock(x,cx,cy,r,secA,minA,hourA=5.05){x.fillStyle='#231631';x.beginPath();x.arc(cx,cy,r*1.12,0,7);x.fill();x.fillStyle='#F2E3C8';x.beginPath();x.arc(cx,cy,r,0,7);x.fill();x.strokeStyle=INK;x.lineCap='round';for(let i=0;i<12;i++){const a=i/12*6.283,o=r*.92,n=r*(i%3?.84:.76);x.lineWidth=r*(i%3?.018:.035);x.beginPath();x.moveTo(cx+Math.sin(a)*o,cy-Math.cos(a)*o);x.lineTo(cx+Math.sin(a)*n,cy-Math.cos(a)*n);x.stroke()}
 const hand=(a,l,w,c)=>{x.strokeStyle=c;x.lineWidth=w;x.beginPath();x.moveTo(cx-Math.sin(a)*l*.14,cy+Math.cos(a)*l*.14);x.lineTo(cx+Math.sin(a)*l,cy-Math.cos(a)*l);x.stroke()};hand(hourA,r*.5,r*.055,INK);hand(minA,r*.74,r*.04,INK);hand(secA,r*.82,r*.016,'#E4493F');x.fillStyle=INK;x.beginPath();x.arc(cx,cy,r*.05,0,7);x.fill()}
// ---- rain: world-space streaks, deterministic from t. -----
const RAIN_OLD=(()=>{const r=rng(77),a=[];for(let i=0;i<1100;i++)a.push({x:r()*2700-400,y:r()*1500,sp:1500+r()*700,l:34+r()*44,w:1+r()*1.5,a:.14+r()*.22});return a})();
const SLOPE=.13;
function drawRain(x,t,alpha=1,count=1100,x0=0,y0=-200,h=1400){x.lineCap='round';x.strokeStyle='#E8E4F4';for(let i=0;i<count;i++){const d=RAIN[i],py=((d.y+t*d.sp)%h)+y0,px=x0+d.x-SLOPE*py;x.globalAlpha=d.a*alpha;x.lineWidth=d.w;x.beginPath();x.moveTo(px,py);x.lineTo(px-d.l*SLOPE,py+d.l);x.stroke()}x.globalAlpha=1}
// splash ticks on an arc such as a head or canopy; keyed to frame so it stays deterministic
function rainHits(x,pts,t,n,seed){const r=rng(Math.floor(t*30)*131+seed);x.strokeStyle='rgba(235,232,250,.75)';x.lineWidth=1.8;x.lineCap='round';for(let i=0;i<n;i++){const p=pts(r()),a=-Math.PI/2+(r()-.5)*1.9,l=6+r()*9;x.beginPath();x.moveTo(p[0],p[1]);x.lineTo(p[0]+Math.cos(a)*l,p[1]+Math.sin(a)*l);x.stroke()}}
function groundHits(x,t,y0,y1,n){const r=rng(Math.floor(t*30)*17+5);x.strokeStyle='rgba(235,232,250,.4)';x.lineWidth=1.6;for(let i=0;i<n;i++){const px=r()*2500-300,py=y0+r()*(y1-y0),w=5+r()*9;x.beginPath();x.moveTo(px-w,py);x.lineTo(px+w,py);x.stroke()}}
function softShadow(x,cx,y,rx,ry=14,a=.42){x.save();x.fillStyle=`rgba(8,4,20,${a})`;x.filter='blur(7px)';x.beginPath();x.ellipse(cx,y,rx,ry,0,0,7);x.fill();x.restore()}

const GY=1400;                                            // floor line. A person at s=.95 is about 685 px tall
const cache={},once=(n,f)=>{if(!cache[n]){cache[n]=mk();f(cache[n].getContext('2d'))}return cache[n]};
const SKY={dusk:['#231a45','#5b2f6e','#c2566c','#f2a35e'],night:['#070b22','#111c48','#24386e','#3c5590'],day:['#4aa7dd','#8fd0ea','#d3eef0','#fff0cf'],storm:['#1d2536','#33415a','#566980','#8696a4'],dawn:['#39406f','#8a6c9a','#e59a92','#ffd9a0']};
const TINT={dusk:['#4a2a63','#2b1d47','#3b2a55','#130d22'],night:['#1b2850','#101a3a','#1d294d','#080d1f'],day:['#8fb6c9','#5f8ea6','#8b9aa5','#59656f'],storm:['#3c4a60','#29354a','#3a4558','#161c28'],dawn:['#7a5f8c','#54436f','#6a5674','#2c2338']};
function sky(x,cols){let g=x.createLinearGradient(0,0,0,1300);cols.forEach((c,i)=>g.addColorStop(i/(cols.length-1),c));x.fillStyle=g;x.fillRect(0,0,W,H);
 const r=rng(3);x.filter='blur(14px)';for(let i=0;i<16;i++){x.fillStyle=`rgba(${i%2?'40,22,70':'240,150,130'},.16)`;x.beginPath();x.ellipse(r()*1080,120+r()*780,180+r()*260,18+r()*32,0,0,7);x.fill()}x.filter='none'}
function blocks(x,seed,base,min,max,col,win,wa){const r=rng(seed);let px=-60;while(px<1140){const w=110+r()*130,h=min+r()*(max-min);x.fillStyle=col;x.fillRect(px,base-h,w+2,h);if(r()<.5){x.fillRect(px+w*.3,base-h-34,w*.28,36)}if(r()<.4)x.fillRect(px+w*.7,base-h-80,5,80);
  for(let yy=base-h+30;yy<base-60;yy+=52)for(let xx=px+18;xx<px+w-28;xx+=38){const q=r();if(q<.42){x.fillStyle=q<.3?win:'#ffe3a8';x.globalAlpha=wa*(.5+r()*.5);x.fillRect(xx,yy,18,26);x.globalAlpha=1}}px+=w}}
function lamp(x,px){x.fillStyle='#17122a';x.fillRect(px-8,GY-1010,16,1010);x.fillRect(px-20,GY-60,40,60);x.beginPath();x.moveTo(px,GY-1000);x.strokeStyle='#17122a';x.lineWidth=14;x.quadraticCurveTo(px,GY-1080,px-90,GY-1080);x.stroke();x.beginPath();x.roundRect(px-150,GY-1092,80,30,12);x.fill();x.fillStyle='#ffe9b0';x.beginPath();x.roundRect(px-142,GY-1066,64,12,6);x.fill()}
const RAINY=rng(5);const RAIN=Array.from({length:900},()=>({x:RAINY()*1500-60,y:RAINY()*2300,sp:1500+RAINY()*900,l:26+RAINY()*42,w:1.2+RAINY()*1.8,a:.13+RAINY()*.33}));
/* city(cam,mood): paints sky, two rows of buildings and the street on layers sky, far, near, mid. Then draw people on layer('act',cam). */
function city(cam,mood='dusk'){const T=TINT[mood],wa=mood=='day'?0:1;let x=layer('sky',cam,.2);x.drawImage(once('sky'+mood,q=>sky(q,SKY[mood])),0,0);
 x=layer('far',cam,.45);x.drawImage(once('far'+mood,q=>blocks(q,11,GY+10,430,820,T[0],'#ffb46b',.55*wa)),0,0);x=layer('near',cam,.75);x.drawImage(once('near'+mood,q=>blocks(q,27,GY+14,190,430,T[1],'#ffc879',.95*wa)),0,0);street(cam,T)}
function street(cam,T=TINT.dusk){const x=layer('mid',cam);x.drawImage(once('road'+T[2],q=>{const g=q.createLinearGradient(0,GY-26,0,H);g.addColorStop(0,T[2]);g.addColorStop(1,T[3]);q.fillStyle=g;q.fillRect(0,GY-26,W,H);q.fillStyle='rgba(255,220,170,.14)';q.fillRect(0,GY-26,W,3)}),0,0,W,H,-300,0,W+600,H)}
/* rain(cam,t,amount,u): rain in front of everything; u = umbrella (umbrellaGeo) keeps the space under it dry */
function rain(cam,t,amt=1,u){const x=layer('rain',cam);x.save();if(u){const e=CAN_W*u.s,ty=u.top[1]+165*u.s*.9;x.beginPath();x.rect(-400,-400,1900,2700);x.moveTo(u.top[0]-e,ty);x.lineTo(u.top[0]+e,ty);x.lineTo(u.top[0]+e-SLOPE*(GY-ty),GY);x.lineTo(u.top[0]-e-SLOPE*(GY-ty),GY);x.closePath();x.clip('evenodd')}drawRain(x,t,amt,820,0,-300,2300);x.restore()}
/* show(cam,{wet,layers,warm,t}): puts the layers together, adds wet-street reflections, vignette and grain; returns the final context for captions */
function show(cam,t,{wet=0,rain:r=0,warm=0,bg=['sky','far','near','mid']}={}){comp(bg.map(n=>[n]));if(wet){reflect('far',GY,cam,.2*wet,9);reflect('act',GY+6,cam,.27*wet,5)}blit(ctx,L.act);if(r)blit(ctx,L.rain);finish(ctx,t,warm);ctx.setTransform(1,0,0,1,0,0);ctx.c=ctx.canvas;return ctx}
/* handTo(p,'r',[wx,wy]) after x,y,s are set: put a hand on a world point */
const handTo=(p,k,w)=>{p.hands={...(p.hands||{}),[k]:w2l(p,w)};return p};
const folk=(skin,cloth,o={})=>({skin,cloth,hood:o.hood||shade(cloth),hand:skin,face:INK,leg:o.leg||'#2C2A49',shoe:'#17141F',finger:INK,...o});
const shade=c=>{const n=parseInt(c.slice(1),16);return '#'+[16,8,0].map(s=>Math.round((n>>s&255)*.78).toString(16).padStart(2,'0')).join('')};
export{W,H,clamp,lerp,ease,easeIO,seg,kf,rng,mk,L,layer,comp,blit,reflect,limb,ik,INK,HERO,WOMAN,GUEST_B,STANDY,CAN_W,actor,personRim,drawPerson,h2w,w2l,blinkAt,talk,ramp,makeWalk,standY,walkPose,gripHand,cupGrip,openHand,umbrellaGeo,drawUmbrella,drawCup,drawClock,rainHits,groundHits,softShadow,lamp,blocks,GY,once,SKY,TINT,city,street,rain,show,handTo,folk,ctx};
