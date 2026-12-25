// posture: the approved 5 s landscape demo (07). load() once, then the exported parts draw on any context; frame(t) draws the whole 1920x1080 demo on the world canvas X.
import{PI,clamp,lerp,ss,back,rng,cv as cv_,spl,fs,blob,curve,poly,ell,rr,limb,hull,lin,rad,at,noiseTex}from'./s2.js';
const W=1920,H=1080,cv=(w=W,h=H)=>cv_(w,h),X=cv();
// flat vector health: bad vs good posture, white background
const O='#111318';
function person(x,s,t,good){ // s slouch 1..0, seated facing right, seat at 0,0
 const br=Math.sin(t*2.4)*2;
 // chair
 const c='#6b7a90';limb(x,[[-10,60],[-10,190]],16,'#9aa7b8',O,7);for(const a of[-92,-10,72]){limb(x,[[-10,192],[a,214]],14,'#9aa7b8',O,7);ell(x,a,230,13,null,'#333c49',O,6)}rr(x,-92,34,180,34,16,c,O,8);limb(x,[[-88,46],[-122,-20],[-128,-70]],12,'#9aa7b8',O,7);rr(x,-150,-205,38,165,18,c,O,8);
 const hip=[-22,8],mid=[lerp(-28,-58,s),lerp(-105,-88,s)],sh=[lerp(-14,22,s),lerp(-212,-172,s)+br],nk=[lerp(-8,64,s),lerp(-248,-200,s)+br],hd=[lerp(6,104,s),lerp(-318,-254,s)+br];
 // far arm
 limb(x,[[sh[0]+14,sh[1]+22],[lerp(40,78,s),lerp(-110,-92,s)],[188,-92]],30,'#2c63b8',O,7);
 // legs
 limb(x,[hip,[128,12],[134,20]],62,'#27364d',O,8);limb(x,[[132,18],[lerp(134,96,s),120],[lerp(134,66,s),204]],50,'#27364d',O,8);curve(x,[[-10,8],[120,12]],'#27364d',62);rr(x,lerp(104,36,s),202,96,34,[16,26,8,8],'#fff',O,8);
 limb(x,[nk,[hd[0]-4,hd[1]+44]],34,'#eab08a',O,7);
 // torso
 x.beginPath();spl(x,[[hip[0]-44,34],[mid[0]-52,mid[1]+8],[sh[0]-54,sh[1]+26],[nk[0]-26,nk[1]+6],[nk[0]+18,nk[1]+14],[sh[0]+50,sh[1]+50],[mid[0]+lerp(56,74,s),mid[1]+26],[hip[0]+54,36]],true);fs(x,'#3d82e0',O,9);x.save();x.clip();x.globalAlpha=.9;curve(x,[[hip[0]-60,40],[mid[0]-62,mid[1]],[sh[0]-62,sh[1]+20]],'#2c63b8',40);x.restore();
 // spine
 const pts=[[hip[0]-14,16],[mid[0]-16,mid[1]+4],[sh[0]-20,sh[1]+16],[nk[0]-6,nk[1]-2],[hd[0]-20,hd[1]+26]];const col=good?'#23c268':'#f2352f',a=good?ss(.5,1,1-s+.35):1;x.save();x.globalAlpha=(good?.35:.35)+.25*Math.sin(t*9);curve(x,pts,col,44);x.globalAlpha=1;const L=9;for(let i=0;i<L;i++){const u=i/(L-1)*4,k=Math.min(3,Math.floor(u)),f=u-k,g=j=>pts[clamp(j,0,4)],cr=q=>{const A=g(k-1)[q],B=g(k)[q],C=g(k+1)[q],D=g(k+2)[q];return .5*(2*B+(C-A)*f+(2*A-5*B+4*C-D)*f*f+(3*B-A-3*C+D)*f*f*f)},px=cr(0),py=cr(1);const d=lerp(0,.6,s)*(i/L);at(x,px,py,1,d,x=>rr(x,-15,-9,30,18,7,'#fff',O,5))}x.restore();
 // head side view
 at(x,hd[0],hd[1],1,lerp(0,.3,s),x=>{x.beginPath();spl(x,[[-54,-18],[-30,-62],[22,-66],[56,-34],[60,-6],[74,12],[58,20],[54,44],[28,62],[-14,52],[-48,26]],true);fs(x,'#f6c19b',O,8);ell(x,-14,6,13,18,'#eab08a',O,6);x.beginPath();spl(x,[[-60,22],[-72,-30],[-40,-84],[24,-90],[66,-56],[58,-34],[20,-42],[-14,-34],[-18,-12],[-34,-8],[-38,24]],true);fs(x,'#5a3320',O,8);
  const tired=s>.5;if(tired){curve(x,[[32,-10],[52,-8]],O,7);curve(x,[[30,4],[48,8]],'#b98',5);curve(x,[[28,-24],[50,-30]],O,8);curve(x,[[38,42],[48,36],[58,38]],O,6)}else{ell(x,42,-8,6,9,O);curve(x,[[30,-30],[42,-35],[54,-30]],O,8);curve(x,[[32,34],[46,42],[58,33]],O,7);ell(x,24,24,11,7,'rgba(240,110,110,.5)')}
  if(tired)for(let i=0;i<1;i++){const u=(t*.8)%1;ell(x,72,-50+u*50,8,13,`rgba(80,180,250,${1-u})`,`rgba(17,19,24,${1-u})`,4)}});
 // desk+laptop
 rr(x,120,-66,310,26,8,'#e2a35c',O,8);x.fillStyle='#c98540';x.fillRect(376,-36,28,266);x.beginPath();x.rect(376,-36,28,268);fs(x,null,O,8);poly(x,[[196,-68],[318,-68],[314,-80],[200,-80]],'#cdd5df',O,7);const top=lerp(-176,-172,s);if(good&&s<.6){}poly(x,[[306,-80],[346,-182],[360,-178],[322,-78]],'#8f9bab',O,7);rr(x,372,-110,34,42,6,'#ff7a59',O,6);
 // near arm
 limb(x,[[sh[0]+4,sh[1]+34],[lerp(18,66,s),lerp(-98,-78,s)],[lerp(128,150,s),-96]],34,'#4c92f0',O,7);limb(x,[[lerp(132,152,s),-96],[212,-92]],24,'#f6c19b',O,7);ell(x,224,-90+Math.sin(t*26)*3,17,13,'#f6c19b',O,6);
 if(!good&&s>.35)for(const [a,b,k] of[[nk[0]-34,nk[1]-20,0],[mid[0]-78,mid[1]-4,.4]]){for(let i=0;i<3;i++){const g=PI+(i-1)*.55+ (k?0:.5),r=14+6*Math.sin(t*12+k*8);curve(x,[[a+Math.cos(g)*r,b+Math.sin(g)*r],[a+Math.cos(g)*(r+36),b+Math.sin(g)*(r+36)]],'#f2352f',11)}}
}
const frame=t=>{const x=X;x.setTransform(1,0,0,1,0,0);x.fillStyle='#fff';x.fillRect(0,0,W,H);
 const sp=ss(1.55,2.05,t),S=1.34,sl=lerp(.05,1,ss(.15,1.3,t));
 const lx=lerp(760,265,sp);x.save();x.beginPath();x.rect(0,0,lerp(W,W/2,sp),H);x.clip();x.fillStyle=`rgba(255,226,222,${sp})`;x.fillRect(0,0,W,H);ell(x,lx+110,948,400,26,'rgba(0,0,0,.08)');at(x,lx,630,S,0,x=>person(x,sl,t,false));x.restore();
 if(sp>0){x.save();const e=lerp(W,W/2,sp);x.beginPath();x.rect(e,0,W,H);x.clip();x.fillStyle='#dcf6e4';x.fillRect(0,0,W,H);const rx=lerp(1800,1225,sp);ell(x,rx+110,948,400,26,'rgba(0,0,0,.08)');at(x,rx,630,S,0,x=>person(x,1-back((t-2.35)/.55),t,true));x.restore();x.fillStyle=O;x.fillRect(e-6,0,12,H)}
 const b1=back((t-3.15)/.35),b2=back((t-3.55)/.35);if(b1>0)at(x,820,170,b1*(1+.03*Math.sin(t*8)),0,x=>{ell(x,0,0,82,null,'#f2352f',O,11);for(const s of[-1,1])curve(x,[[-34*s,-34],[34*s,34]],'#fff',24)});if(b2>0)at(x,1790,170,b2*(1+.03*Math.sin(t*8+1)),0,x=>{ell(x,0,0,82,null,'#23c268',O,11);x.beginPath();x.moveTo(-38,4);x.lineTo(-10,34);x.lineTo(42,-30);fs(x,null,'#fff',24)});
 const st=t-3.6;if(st>0&&st<.6)for(let i=0;i<10;i++){const a=i*PI/5,r=95+st*150;curve(x,[[1790+Math.cos(a)*r,170+Math.sin(a)*r],[1790+Math.cos(a)*(r+30*(1-st/.6)),170+Math.sin(a)*(r+30*(1-st/.6))]],'#23c268',10*(1-st/.6)+1)}};

const load=()=>{};
export{load,frame,X,person};
