import{W,H,C,cv,cut,disc,bg,at,bust}from'./parts.js';
export const S={},FO={};
const MAN={hair:'#9a4a1c',brow:'#6a300f',beard:.75,top:'#8a3b22',skin:'#e6a97c',skin2:'#c07f54',eye:'#3f7a3a'},LIE={hair:'#3a2a3a',brow:'#1c1424',beard:.75,top:'#1d2b4a',skin:'#8f93b8',skin2:'#62668f',eye:'#c9362b',lip:'#5a4468'};
const L=window.location.hash;
// the same face twice; the picture is torn down the middle
const tear=[];{let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<=26;i++)tear.push([(r()-.5)*58+(i-13)*-5,-20+i*43.2])}
const rays=(x,a,b,c1,c2)=>{for(let i=0;i<22;i++){const t=i/22*6.283,u=t+.143;x.fillStyle=i%2?c1:c2;x.beginPath();x.moveTo(a,b);x.lineTo(a+Math.cos(t)*2200,b+Math.sin(t)*2200);x.lineTo(a+Math.cos(t+.2856)*2200,b+Math.sin(t+.2856)*2200);x.fill()}};
export const thumb=x=>{const X0=1210;
 const half=(s,f)=>{x.save();x.beginPath();x.moveTo(X0+(s<0?-3000:3000),-60);tear.forEach(([a,b])=>x.lineTo(X0+a+s*13,b));x.lineTo(X0+(s<0?-3000:3000),1200);x.closePath();x.clip();f();x.restore()};
 half(-1,()=>{rays(x,X0,470,'#ffc53a','#ffb01f');at(x,X0,520,2.35,0,x=>bust(x,MAN,{look:-.2,brow:.9,mouth:-.3}))});
 half(1,()=>{rays(x,X0,470,'#16264f','#101c3e');at(x,X0,520,2.35,0,x=>bust(x,LIE,{look:-1.,brow:-.9,mouth:.9}));const g=x.createRadialGradient(X0+700,100,50,X0+700,100,1100);g.addColorStop(0,'rgba(120,140,255,.28)');g.addColorStop(1,'rgba(0,0,20,.25)');x.fillStyle=g;x.fillRect(0,0,W,H)});
 // the torn paper edge
 x.save();x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=26;x.shadowOffsetX=9;x.fillStyle='#fbf6ea';x.beginPath();tear.forEach(([a,b],i)=>i?x.lineTo(X0+a-17,b):x.moveTo(X0+a-17,b));[...tear].reverse().forEach(([a,b],i)=>x.lineTo(X0+a+15+(i%3)*5,b));x.closePath();x.fill();x.restore()};
const WIFE={hair:'#5a2e1a',brow:'#4a2412',long:1,top:'#2f6a4e',skin:'#f0bd97',skin2:'#cf936b',eye:'#2f6ea8',lip:'#b4443a',top2:x=>{cut(x,[[-132,70],[-146,-90],[-88,-196],[0,-216],[88,-196],[146,-90],[132,70],[106,-56],[62,-122],[0,-136],[-62,-122],[-106,-56]],'#f4ead4',{sm:1,raw:1,d:7})}};
window.wife=()=>{const c=cv(1400,1600);c.translate(700,520);c.scale(2,2);bust(c,WIFE,{look:.9,brow:1,mouth:-.8,open:.7});return c.c.toDataURL('image/png')};
