// shared pieces for story files: const {...} = require('./parts.js')
const L=require('./lib.js'),K=require('./cast.js'),S=require('./sets.js');const {C,W,H,INK,cl,lerp,ease,dip,rng,wob,sm,sh,ln,rad,el,grad,bg,paint,cam,light,glow,sp,finish,flame,diya}=L;
const st={D:{sents:[],env:[]},G:0};
const mouth=who=>{const s=st.D.sents.find(s=>s[0]===who&&st.G>=s[1]&&st.G<=s[2]);if(!s)return 0;const g=Math.floor(st.G*12)/12;return cl((st.D.env[Math.round(g*30)]||0)*1.05)};
const at=(x,X,Y,s,f,r=0,sx=1)=>{x.save();x.translate(X,Y);x.rotate(r);x.scale(s*sx,s);f();x.restore()};
const blink=(t,s=0)=>{const p=(t+s)%3.3;return 1-cl(dip(p,1.7,.07)*1.2)};
const br=(t,s=0)=>Math.sin(t*1.7+s);
const flick=t=>1+.06*wob(t*4);
// seated mother in bust units; lap covers the bust base
function sit(x,o,t){x.save();x.beginPath();x.rect(-900,-900,1800,1760);x.clip();K.ma(x,{...o,t});x.restore();const sc='#e9dcc4',s=o.lit??1;sh(x,sm([[-300,660],[-470,800],[-540,1010],[-430,1120],[0,1150],[430,1120],[540,1010],[470,800],[300,660],[0,720]]),sc,{sd:[s*60,-20],sa:.34,lw:7});ln(x,[[-500,1060],[-300,1116],[0,1136],[300,1116],[500,1060]],28,'#a3262f',1,.03,.03);for(const e of[-1,1]){ln(x,[[e*120,720],[e*260,800],[e*380,930]],7,INK,.45);ln(x,[[e*60,760],[e*130,880],[e*180,1040]],6,INK,.35)}}
function rain(x,t,a,n=150){const r=rng(5);x.save();x.strokeStyle='#cfe2ff';for(let i=0;i<n;i++){const k=r(),X=r()*1300-50,Y=(r()*2100+t*(1700+k*900))%2100-90;x.globalAlpha=a*(.25+.5*k);x.lineWidth=1.5+k*2;x.beginPath();x.moveTo(X,Y);x.lineTo(X-9,Y+46+k*40);x.stroke()}x.restore()}
function leaves(x,t,n=22){const r=rng(9);for(let i=0;i<n;i++){const k=r(),X=(r()*1300+t*(170+k*120))%1300-100,Y=(r()*2000+t*(230+k*160))%2000;x.save();x.translate(X+30*Math.sin(t*3+i),Y);x.rotate(t*(1+k*2)+i);x.scale(1,.4+.6*Math.abs(Math.sin(t*2+i)));sh(x,sm([[-16,0,1],[0,-8],[16,0,1],[0,8]]),['#d98a3a','#b8562c','#e0b040'][i%3],{lw:2});x.restore()}}
function fly(x,t,n=14){const r=rng(77);for(let i=0;i<n;i++){const X=r()*W+50*Math.sin(t*.7+i),Y=900+r()*700+40*Math.sin(t*.9+i*2),a=Math.max(0,Math.sin(t*1.6+i*1.9));glow(x,X,Y,26,'#c8ff7a',.5*a);el(x,X,Y,2.6*a,2.6*a,'#f2ffc8')}}
const NIGHT='#46568c';
// front of the house with the seated mother; used for the wide, the years and the end
function porch(x,t,o){S.sky(x,t,{moon:o.moon,stars:o.stars});x.save();cam(x,o.cx??540,o.cy??960,o.z||1);S.house(x,{tally:o.tally});S.matka(x,870,1420,.9);
 if(o.ma!==0)at(x,500,1030,.345,()=>sit(x,{lit:1,grey:o.grey,wind:o.wind||.2,breath:br(t),open:o.open??blink(t),turn:o.turn??.35,smile:o.smile||0,gx:.5,blind:o.blind,sad:o.sad||.2},t));
 diya(x,735,1408,.62,t,{wind:o.fw||0});const p=sp(x,790,1385);if(o.extra)o.extra();x.restore();light(x,o.amb||NIGHT,[[p[0],p[1],900*p[2],'#ffae5c',1.15*flick(t)],[p[0],p[1],330*p[2],'#ffd9a0',.7]]);glow(x,p[0],p[1],300*p[2],'#ff9a3c',.42*flick(t))}
const lim=(x,pts,w,c)=>{x.lineCap='round';x.lineJoin='round';for(const[a,b]of[[w+12,INK],[w,c]]){x.strokeStyle=b;x.lineWidth=a;x.beginPath();pts.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke()}};
// helpers for covers
function word(x,t,y,z,col){x.textAlign='center';x.lineJoin='round';x.font=z+'px Muk, MukL';const w=x.measureText(t).width;if(w>980){z*=980/w;x.font=z+'px Muk, MukL'}x.lineWidth=z*.3;x.strokeStyle='#0c0716';x.strokeText(t,540,y);x.fillStyle=col;x.fillText(t,540,y)}
module.exports={...L,K,S,st,mouth,at,blink,br,flick,sit,rain,leaves,fly,porch,NIGHT,lim,word};
