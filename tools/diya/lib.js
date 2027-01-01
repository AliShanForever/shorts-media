const C=require('@napi-rs/canvas');const {createCanvas,Path2D}=C;
const W=1080,H=1920,INK='#150f1c';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,u)=>a+(b-a)*u;
const ease=(t,a=0,b=1)=>{const u=cl((t-a)/(b-a));return u*u*(3-2*u)};
const dip=(t,at,w=.07)=>Math.exp(-(((t-at)/w)**2));
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const wob=(t,s=0)=>Math.sin(t*1.9+s)*.5+Math.sin(t*3.3+s*2.1)*.3+Math.sin(t*7.1+s*.7)*.2;
// smooth closed/open path through points; a point with a 3rd value 1 is a sharp corner
function sm(p,closed=true,k=.5){const n=p.length,o=new Path2D();const g=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)];o.moveTo(p[0][0],p[0][1]);
 for(let i=0;i<(closed?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);const s=k/3*2;
  const b1=b[2]?[b[0]+(c[0]-b[0])*.25,b[1]+(c[1]-b[1])*.25]:[b[0]+(c[0]-a[0])*s/2,b[1]+(c[1]-a[1])*s/2];
  const c1=c[2]?[c[0]-(c[0]-b[0])*.25,c[1]-(c[1]-b[1])*.25]:[c[0]-(d[0]-b[0])*s/2,c[1]-(d[1]-b[1])*s/2];
  o.bezierCurveTo(b1[0],b1[1],c1[0],c1[1],c[0],c[1])}
 if(closed)o.closePath();return o}
// flat fill + one crescent shadow + thin rim + ink line
function sh(x,p,col,o={}){const r=o.rule||'nonzero';x.fillStyle=col;x.fill(p,r);
 const cres=(dx,dy,c,a)=>{x.save();x.clip(p,r);x.globalAlpha=a;x.translate(dx,dy);const q=new Path2D(p);q.rect(-6000,-6000,12000,12000);x.fillStyle=c;x.fill(q,'evenodd');x.restore()};
 if(o.sd)cres(o.sd[0],o.sd[1],o.sc||'#1a1030',o.sa||.38);
 if(o.rim)cres(o.rim[0],o.rim[1],o.rc||'#dff0ff',o.ra||.55);
 if(o.lw!==0){x.strokeStyle=o.ink||INK;x.lineWidth=o.lw||6;x.lineJoin='round';x.stroke(p)}}
// tapered pen line
function ln(x,pts,w,col=INK,a=1,e0=.25,e1=.35){const q=[];const n=pts.length,g=i=>pts[cl(i,0,n-1)];
 for(let i=0;i<n-1;i++){const A=g(i-1),B=g(i),D=g(i+1),E=g(i+2);for(let j=0;j<10;j++){const t=j/10,f=m=>.5*(2*B[m]+(D[m]-A[m])*t+(2*A[m]-5*B[m]+4*D[m]-E[m])*t*t+(3*B[m]-A[m]-3*D[m]+E[m])*t*t*t);q.push([f(0),f(1)])}}q.push(pts[n-1]);
 const L=[],R=[],N=q.length;q.forEach((p,i)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(N-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1];const d=Math.hypot(dx,dy)||1,u=i/(N-1),h=w/2*Math.sqrt(cl(u/e0,.04,1)*cl((1-u)/e1,.04,1));L.push([p[0]-dy/d*h,p[1]+dx/d*h]);R.push([p[0]+dy/d*h,p[1]-dx/d*h])});
 x.save();x.globalAlpha*=a;x.fillStyle=col;x.beginPath();[...L,...R.reverse()].forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.fill();x.restore()}
function rad(x,cx,cy,r,stops,mode){x.save();if(mode)x.globalCompositeOperation=mode;const g=x.createRadialGradient(cx,cy,0,cx,cy,r);stops.forEach(([a,c])=>g.addColorStop(a,c));x.fillStyle=g;x.fillRect(cx-r,cy-r,2*r,2*r);x.restore()}
function el(x,cx,cy,a,b,c,rot=0){x.fillStyle=c;x.beginPath();x.ellipse(cx,cy,a,b,rot,0,7);x.fill()}
function grad(x,y0,y1,...s){const g=x.createLinearGradient(0,y0,0,y1);s.forEach((c,i)=>g.addColorStop(i/(s.length-1),c));return g}
const cache={};function bg(k,w,h,f){if(!cache[k]){const c=createCanvas(w,h);f(c.getContext('2d'),w,h);cache[k]=c}return cache[k]}
// painterly strokes
function paint(x,w,h,seed,n,cols,a=.12,len=160,th=16,ang=0){const r=rng(seed);x.save();x.lineCap='round';for(let i=0;i<n;i++){x.globalAlpha=a*r();x.strokeStyle=cols[i%cols.length];x.lineWidth=th*(.3+r());const X=r()*w,Y=r()*h,l=len*(.3+r()),b=ang+(r()-.5)*.5;x.beginPath();x.moveTo(X,Y);x.quadraticCurveTo(X+Math.cos(b)*l/2,Y+Math.sin(b)*l/2+(r()-.5)*20,X+Math.cos(b)*l,Y+Math.sin(b)*l);x.stroke()}x.restore()}
function cam(x,cx,cy,z,rot=0){x.translate(W/2,H/2);x.rotate(rot);x.scale(z,z);x.translate(-cx,-cy)}
const LM=createCanvas(W/4,H/4),lx=LM.getContext('2d');
// light map: cold ambient + warm pools, multiplied over the picture. lights in screen px
function light(x,amb,L){lx.setTransform(1,0,0,1,0,0);lx.globalCompositeOperation='source-over';lx.fillStyle=amb;lx.fillRect(0,0,W,H);lx.scale(.25,.25);for(const [cx,cy,r,c,a=1] of L){lx.globalAlpha=a;rad(lx,cx,cy,r,[[0,c],[.35,c+'b0'],[.7,c+'38'],[1,c+'00']],'lighter')}lx.globalAlpha=1;
 x.save();x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='multiply';x.drawImage(LM,0,0,W,H);x.restore()}
function glow(x,cx,cy,r,c='#ff9a3c',a=.5){x.save();x.globalAlpha=a;rad(x,cx,cy,r,[[0,c],[.25,c+'80'],[1,c+'00']],'lighter');x.restore()}
const sp=(x,px,py)=>{const m=x.getTransform();return[m.a*px+m.c*py+m.e,m.b*px+m.d*py+m.f,Math.hypot(m.a,m.b)]};
const grains=[0,1,2,3].map(s=>{const c=createCanvas(540,960),g=c.getContext('2d'),d=g.createImageData(540,960),r=rng(99+s);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=13}g.putImageData(d,0,0);return c});
function finish(x,f,v=.62){x.setTransform(1,0,0,1,0,0);x.drawImage(grains[(f>>1)%4],0,0,W,H);const g=x.createRadialGradient(W/2,H*.47,520,W/2,H*.47,1250);g.addColorStop(0,'rgba(4,5,16,0)');g.addColorStop(1,`rgba(4,5,16,${v})`);x.fillStyle=g;x.fillRect(0,0,W,H)}
// flame at wick point, size s; wind -1..1
function flame(x,px,py,s,t,wind=0,k=1){const w=wob(t*2.2)*.16+wind*.55,h=(1+.07*wob(t*3,2))*(1-.28*Math.abs(wind))*k;x.save();x.translate(px,py);x.scale(s,s);
 const F=(a,b,c)=>{const p=new Path2D();p.moveTo(0,6);p.bezierCurveTo(-a*1.25,-2,-a*1.05,-b*.45,w*b*.7,-b);p.bezierCurveTo(a*.95+w*10,-b*.5,a*1.25,-2,0,6);x.fillStyle=c;x.fill(p)};
 x.shadowColor='#ff8a2a';x.shadowBlur=26*s;F(17,82*h,'#ff8a2b');x.shadowBlur=0;F(13,64*h,'#ffc04a');F(8.5,44*h,'#fff0b8');x.globalAlpha=.55;F(6,13,'#5a7cff');x.restore()}
function diya(x,px,py,s,t,o={}){x.save();x.translate(px,py);x.scale(s,s);const k=o.k??1;
 el(x,0,38,120,13,'rgba(0,0,0,.4)');
 const b=sm([[-96,-14,1],[-84,14],[-46,38],[20,40],[70,22],[118,-20,1],[60,-8],[0,-4]]);sh(x,b,'#b5562f',{sd:[-10,-16],sa:.42,lw:4});
 x.save();x.clip(b);ln(x,[[-88,10],[-30,26],[40,24],[92,2]],5,'#e6a067',.7);for(let i=-3;i<5;i++)el(x,i*19,18+Math.abs(i)*-2,3.4,3.4,'#f0cf9a');x.restore();
 x.fillStyle='#6d2f1c';x.beginPath();x.ellipse(4,-13,98,13,-.02,0,7);x.fill();x.strokeStyle=INK;x.lineWidth=4;x.stroke();el(x,8,-11,82,8,'#e0962f');el(x,26,-12,40,4,'#ffd67a');
 ln(x,[[36,-8],[66,-14],[88,-26]],9,'#f2e4c8');if(k>.02)flame(x,88,-27,1.0*(o.fs||1),t,o.wind||0,k);x.restore();return}
module.exports={C,createCanvas,Path2D,W,H,INK,cl,lerp,ease,dip,rng,wob,sm,sh,ln,rad,el,grad,bg,paint,cam,light,glow,sp,finish,flame,diya};
