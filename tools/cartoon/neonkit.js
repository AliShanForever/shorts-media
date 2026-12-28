// Neon kit: glass tubes on a brick wall that switch on, draw themselves and melt into other shapes. Timing and morphs by anime.js.
import{createTimeline,stagger}from'animejs';
const W=1080,H=1920,cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');X.c=cv;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};let _s=21;const rnd=()=>{_s=(_s*16807)%2147483647;return _s/2147483647};
// shape(points): smooth closed tube through EXACTLY 18 points, so any two shapes can morph: tl.add(obj,{d:OTHER,duration:600},ms)
const shape=p=>{const n=p.length;let d=`M${p[0][0].toFixed(1)} ${p[0][1].toFixed(1)}`;for(let i=0;i<n;i++){const a=p[(i-1+n)%n],b=p[i],c=p[(i+1)%n],e=p[(i+2)%n],k=.17;d+=` C${(b[0]+(c[0]-a[0])*k).toFixed(1)} ${(b[1]+(c[1]-a[1])*k).toFixed(1)} ${(c[0]-(e[0]-b[0])*k).toFixed(1)} ${(c[1]-(e[1]-b[1])*k).toFixed(1)} ${c[0].toFixed(1)} ${c[1].toFixed(1)}`}return d};
const HEART=shape(Array.from({length:18},(_,i)=>{const a=i/18*Math.PI*2+Math.PI;return [Math.pow(Math.sin(a),3)*250,-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))*15.5]}));
// flying bird, facing right: starts under the beak and runs along belly, tail, back, wing, head
const bird=w=>shape([[70,60],[0,78],[-70,58],[-150,52],[-250,96],[-262,66],[-228,34],[-262,2],[-160,8],[-60,-4],...(w?[[-120,-110],[-150,-235],[-40,-190],[50,-70]]:[[-150,60],[-210,190],[-60,170],[42,30]]),[96,-50],[158,-44],[222,-6],[146,20]]);
const BIRD_UP=bird(1),BIRD_DOWN=bird(0);
const wall=mk(W,H);(()=>{const q=wall.getContext('2d');q.fillStyle='#241d2c';q.fillRect(0,0,W,H);const bw=112,bh=46;for(let r=0;r<38;r++)for(let c=-1;c<11;c++){const v=rnd(),x=c*bw+(r%2)*56,y=r*bh;const L=[142,104,112].map(k=>k*(.62+v*.5)|0);q.fillStyle=`rgb(${L})`;q.beginPath();q.roundRect(x+3,y+3,bw-6,bh-6,5);q.fill();q.fillStyle='rgba(255,255,255,.12)';q.fillRect(x+7,y+5,bw-14,3);q.fillStyle='rgba(0,0,0,.25)';q.fillRect(x+7,y+bh-8,bw-14,4)}
 for(let i=0;i<14000;i++){q.fillStyle=rnd()<.5?'rgba(0,0,0,.16)':'rgba(255,255,255,.09)';q.fillRect(rnd()*W,rnd()*H,1+rnd()*3,1+rnd()*3)}})();
const FL=1640;
const G=mk(W/4,H/4),g=G.getContext('2d'),B1=mk(W/4,H/4),b1=B1.getContext('2d'),B2=mk(W/8,H/8),b2=B2.getContext('2d'),T=mk(W,H),tx=T.getContext('2d'),S=mk(W,H),sx=S.getContext('2d');
// a tube: dark glass when off, coloured glow + hot core when on
function tube(path,col,on,wd,tf,dash,base=.5){const set=(c,k)=>{c.save();c.setTransform(k,0,0,k,0,0);if(tf)tf(c);c.lineCap='round';c.lineJoin='round'};
 if(base){set(tx,1);tx.strokeStyle=`rgba(190,190,215,${.16*base})`;tx.lineWidth=wd*.8;tx.stroke(path);tx.restore()}
 if(on<=.01)return;const D=c=>{if(dash)c.setLineDash([dash[0]*dash[1],1e5])};
 set(g,.25);D(g);g.globalAlpha=on;g.strokeStyle=col;g.lineWidth=wd*1.7;g.stroke(path);g.restore();
 set(tx,1);D(tx);tx.globalAlpha=on;tx.strokeStyle=col;tx.lineWidth=wd;tx.stroke(path);tx.strokeStyle='rgba(255,255,255,.88)';tx.lineWidth=wd*.42;tx.stroke(path);tx.restore()}
function letter(str,x,y,size,col,on){const d=(c,k,fn)=>{c.save();c.setTransform(k,0,0,k,0,0);c.font=`400 ${size}px Pacifico`;c.textBaseline='alphabetic';c.lineJoin='round';fn(c);c.restore()};
 d(tx,1,c=>{c.strokeStyle='rgba(190,190,215,.1)';c.lineWidth=7;c.strokeText(str,x,y)});if(on<=.01)return;d(g,.25,c=>{c.globalAlpha=on;c.strokeStyle=col;c.lineWidth=15;c.strokeText(str,x,y)});d(tx,1,c=>{c.globalAlpha=on;c.strokeStyle=col;c.lineWidth=10;c.strokeText(str,x,y);c.fillStyle='rgba(255,240,250,.92)';c.fillText(str,x,y)})}

/* sign(word,y,size,col,on): centred script lettering; on = number, or (i)=>0..1 per letter */
function sign(word,y,size,col,on=1){tx.font=`400 ${size}px Pacifico`;const m=s=>{tx.font=`400 ${size}px Pacifico`;return tx.measureText(s).width},w=m(word);[...word].forEach((c,i)=>letter(c,540-w/2+m(word.slice(0,i)),y,size,col,typeof on=='function'?on(i):on))}
/* circle, line and poly helpers return Path2D for tube(); pathLen(d) gives the length for the draw-on effect: tube(p,col,1,12,null,[progress,pathLen(d)]) */
const ring=(x,y,r)=>{const p=new Path2D();p.arc(x,y,r,0,7);return p},line=pts=>{const p=new Path2D();pts.forEach((q,i)=>i?p.lineTo(...q):p.moveTo(...q));return p};
const pathLen=d=>{const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',d);return p.getTotalLength()};
const MOON='M 210 -150 A 250 250 0 1 0 250 90 A 200 200 0 1 1 210 -150 Z',BOLT='M 40 -170 L -80 20 L -5 20 L -40 170 L 90 -40 L 10 -40 Z';
const flick=(t,t0)=>{const u=t-t0;return u<0?0:u<.06?1:u<.13?.15:u<.17?.8:u<.24?.2:1};            // switch-on flicker from second t0
const flight=(P,u)=>{const n=P.length-1,q=Math.min(.9999,Math.max(0,u))*n,i=Math.floor(q),k=q-i,g=j=>P[Math.max(0,Math.min(n,j))],a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);return [0,1].map(z=>.5*(2*b[z]+(c[z]-a[z])*k+(2*a[z]-5*b[z]+4*c[z]-d[z])*k*k+(3*b[z]-a[z]-3*c[z]+d[z])*k*k*k))};
const begin=()=>{for(const [c,K] of [[tx,T],[g,G]]){c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,K.width,K.height)}};
/* end(t,{zoom,at,room}): lights the wall with what was drawn, adds the wet pavement and returns the final context for captions. room = how light the wall is without neon (0..1) */
function end(t,{zoom=1,at=[540,900],room=.3}={}){b1.clearRect(0,0,W,H);b1.filter='blur(7px)';b1.drawImage(G,0,0);b1.filter='none';b2.clearRect(0,0,W,H);b2.filter='blur(22px)';b2.globalAlpha=1;b2.drawImage(G,0,0,W/8,H/8);b2.filter='none';
 sx.setTransform(1,0,0,1,0,0);sx.globalCompositeOperation='source-over';sx.fillStyle='#000';sx.fillRect(0,0,W,H);sx.globalCompositeOperation='lighter';sx.fillStyle=`rgb(${room*245|0},${room*200|0},${room*365|0})`;sx.fillRect(0,0,W,H);for(let i=0;i<4;i++)sx.drawImage(B2,0,0,W,H);sx.drawImage(B1,0,0,W,H);
 sx.globalCompositeOperation='multiply';sx.drawImage(wall,0,0);sx.globalCompositeOperation='source-over';
 // drop shadow of the glass, then glow and tubes
 sx.globalAlpha=.5;sx.filter='none';sx.globalAlpha=1;sx.globalCompositeOperation='screen';sx.globalAlpha=.62;sx.drawImage(B1,0,0,W,H);sx.globalAlpha=1;sx.globalCompositeOperation='source-over';sx.drawImage(T,0,0);
 const z=zoom;X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='source-over';X.fillStyle='#07060d';X.fillRect(0,0,W,H);X.save();X.translate(at[0],at[1]);X.scale(z,z);X.translate(-at[0],-at[1]);X.drawImage(S,0,0,W,FL,0,0,W,FL);
 // wet pavement: squeezed mirror in wavy strips
 X.save();X.beginPath();X.rect(-60,FL,W+120,H);X.clip();X.globalAlpha=.95;for(let y=0;y<300;y+=5){const sy=FL-8-y*3.1;X.drawImage(S,0,Math.max(0,sy-16),W,16,Math.sin(y*.16+t*2.3)*(2+y*.035),FL+y,W,5.5)}X.globalAlpha=1;let q=X.createLinearGradient(0,FL,0,H);q.addColorStop(0,'rgba(5,4,12,.05)');q.addColorStop(1,'rgba(5,4,12,.8)');X.fillStyle=q;X.fillRect(-60,FL,W+120,H);X.restore();
 X.fillStyle='rgba(5,4,10,.85)';X.fillRect(-60,FL-5,W+120,9);X.restore();
 q=X.createRadialGradient(540,900,560,540,900,1250);q.addColorStop(0,'rgba(4,2,10,0)');q.addColorStop(1,'rgba(4,2,10,.8)');X.fillStyle=q;X.fillRect(0,0,W,H);return X}
const fonts=async()=>{const f=new FontFace('Pacifico','url(node_modules/@fontsource/pacifico/files/pacifico-latin-400-normal.woff2)');await f.load();document.fonts.add(f)};
export{W,H,createTimeline,stagger,shape,HEART,BIRD_UP,BIRD_DOWN,MOON,BOLT,tube,letter,sign,ring,line,pathLen,flick,flight,begin,end,fonts};
