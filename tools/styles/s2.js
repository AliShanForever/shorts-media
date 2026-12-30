// 2D drawing helpers, 1080x1920. X is the shared canvas context.
const W=1080,H=1920,PI=Math.PI,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{const k=clamp((x-a)/(b-a));return k*k*(3-2*k)},back=k=>{k=clamp(k);return k<=0?0:1+2.4*Math.pow(k-1,3)+1.4*Math.pow(k-1,2)};
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const cv=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.lineCap=x.lineJoin='round';x.c=c;return x};
const X=cv();
function spl(x,p,closed){const n=p.length,g=i=>closed?p[(i+n)%n]:p[clamp(i,0,n-1)];x.moveTo(...p[0]);for(let i=0;i<(closed?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);x.bezierCurveTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])}if(closed)x.closePath()}
function fs(x,f,s,w){if(f){x.fillStyle=f;x.fill()}if(s){x.strokeStyle=s;x.lineWidth=w||6;x.stroke()}}
const blob=(x,p,f,s,w)=>{x.beginPath();spl(x,p,true);fs(x,f,s,w)},curve=(x,p,s,w)=>{x.beginPath();spl(x,p);fs(x,null,s,w)},poly=(x,p,f,s,w)=>{x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.closePath();fs(x,f,s,w)},ell=(x,a,b,r,q,f,s,w,rot=0)=>{x.beginPath();x.ellipse(a,b,r,q??r,rot,0,7);fs(x,f,s,w)},rr=(x,a,b,w,h,r,f,s,l)=>{x.beginPath();x.roundRect(a,b,w,h,r);fs(x,f,s,l)};
const limb=(x,p,w,f,o='#1b1420',lw=6)=>{curve(x,p,o,w+lw*2);curve(x,p,f,w)};
function hull(x,x1,y1,r1,x2,y2,r2){const d=Math.hypot(x2-x1,y2-y1)||1e-3,a=Math.atan2(y2-y1,x2-x1),b=Math.acos(clamp((r1-r2)/d,-1,1));x.beginPath();x.arc(x1,y1,r1,a+b,a-b+2*PI);x.arc(x2,y2,r2,a-b,a+b);x.closePath();x.fill()}
const lin=(x,a,b,c,d,...s)=>{const g=x.createLinearGradient(a,b,c,d);s.forEach(([o,k])=>g.addColorStop(o,k));return g},rad=(x,a,b,r,...s)=>{const g=x.createRadialGradient(a,b,0,a,b,r);s.forEach(([o,k])=>g.addColorStop(o,k));return g};
const at=(x,a,b,s,r,f)=>{x.save();x.translate(a,b);if(r)x.rotate(r);if(Array.isArray(s))x.scale(...s);else x.scale(s,s);f(x);x.restore()};
function noiseTex(w,h,amp,seed,mid=128){const x=cv(w,h),d=x.createImageData(w,h),R=rng(seed);for(let i=0;i<w*h;i++){const v=mid+(R()-.5)*amp;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}x.putImageData(d,0,0);return x.c}

export{W,H,PI,clamp,lerp,ss,back,rng,cv,X,spl,fs,blob,curve,poly,ell,rr,limb,hull,lin,rad,at,noiseTex};
