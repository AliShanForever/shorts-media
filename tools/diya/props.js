// shared props for diya stories: const Q=require('./props.js')
const P=require('./parts.js');const {W,H,INK,cl,lerp,ease,dip,rng,wob,sm,sh,ln,rad,el,grad,bg,paint,cam,light,glow,sp,K,S}=P;
const box=(a,b,c,d)=>sm([[a,b,1],[c,b,1],[c,d,1],[a,d,1]]);
const txt=(x,s,X,Y,z,c,al='center')=>{x.font=z+'px Pop, Muk';x.textAlign=al;x.fillStyle=c;x.fillText(s,X,Y)};
const shade=(x,c)=>{x.fillStyle=c;x.fillRect(-900,-900,3000,3900)};
// cached flat backdrop, painted: wall(x,key,(g,w,h)=>..) covers x -160..1240, y -90..2010 in film units
const wall=(x,k,f)=>x.drawImage(bg(k,1400,2100,(g,w,h)=>{g.translate(160,90);f(g,w,h)}),-160,-90);
const fillw=(g,c,cols,seed=6,n=600)=>{g.fillStyle=c;g.fillRect(-160,-90,1400,2100);g.save();g.translate(-160,-90);paint(g,1400,2100,seed,n,cols,.25,200,26);g.restore()};
const hl=(g,y,w=9)=>ln(g,[[-160,y],[540,y-2],[1240,y+2]],w,INK,1,.01,.01);
function steam(x,X,Y,t,s=1,a=.3){for(let i=0;i<4;i++){const u=(t*.5+i*.27)%1,px=X+(i-1.5)*44*s;x.save();x.globalAlpha=a*Math.sin(u*Math.PI);ln(x,[[px,Y-u*140*s],[px+22*s*Math.sin(t*2+i),Y-60*s-u*140*s],[px-14*s*Math.sin(t*2+i),Y-130*s-u*140*s]],16*s,'#ffffff',1,.4,.4);x.restore()}}
function bulb(x,X,Y,t,c='#fff2c4'){x.save();x.translate(X,0);x.rotate(.03*Math.sin(t*1.3));ln(x,[[0,-300],[0,Y]],8,INK,1,.01,.01);sh(x,box(-16,Y,16,Y+34),'#3a2c2c',{lw:5});el(x,0,Y+66,36,40,c);const p=sp(x,0,Y+66);x.restore();return p}
function desk(x,Y,c='#9a6a40'){x.fillStyle=c;x.fillRect(-300,Y,1700,1100);ln(x,[[-300,Y],[500,Y-3],[1400,Y]],10,INK,1,.01,.01);x.fillStyle='rgba(20,8,20,.3)';x.fillRect(-300,Y+70,1700,1100);ln(x,[[-300,Y+70],[500,Y+72],[1400,Y+70]],7,INK,1,.01,.01);for(let i=0;i<5;i++)ln(x,[[i*260-120,Y+20+i*7%30],[i*260+40,Y+26],[i*260+160,Y+18]],5,'#3a2420',.4)}
function planks(x,k,c){x.drawImage(bg('pl'+k,1300,2120,(g,w,h)=>{g.fillStyle=c[0];g.fillRect(0,0,w,h);paint(g,w,h,15,900,c.slice(1),.3,700,12);for(let i=1;i<6;i++)ln(g,[[0,i*360],[600,i*360+4],[w,i*360]],9,INK,.7,.01,.01)}),-110,-100)}
function lampT(x,X,Y,s,c='#ffe0a0'){x.save();x.translate(X,Y);x.scale(s,s);sh(x,box(-10,-130,10,0),'#8a5a2c',{lw:5});el(x,0,0,70,16,INK);el(x,0,-2,62,11,'#a8703a');sh(x,sm([[-56,-250,1],[56,-250,1],[100,-120,1],[-100,-120,1]]),c,{lw:6});const p=sp(x,0,-170);x.restore();return p}
function streetlamp(x,X,Y,s,d=-1){x.save();x.translate(X,Y);x.scale(s*-d,s);sh(x,box(-9,-820,9,0),'#2c3650',{lw:5});ln(x,[[0,-812],[-60,-850],[-140,-846]],18,'#2c3650',1,.01,.1);sh(x,sm([[-196,-838],[-120,-858],[-104,-832],[-190,-820]]),'#2c3650',{lw:5});el(x,-152,-822,34,10,'#fff2c0');const p=sp(x,-152,-815);x.restore();return p}
// whole person standing, small in a wide shot: bust plus legs. f draws the bust; pants colour; s = scale of the bust, Y = ground line
function stand(x,X,Y,s,f,pants='#3b3f58',o={}){const L=o.len||620;x.save();x.translate(X,Y);x.scale(s,s);el(x,0,4,300,24,'rgba(0,0,0,.35)');x.translate(0,-(820+L));if(o.skirt)sh(x,sm([[-250,700,1],[250,700,1],[310,800+L,1],[-310,800+L,1]]),o.skirt,{lw:11,sd:[60,0]});else for(const e of[-1,1]){const k=(o.walk||0)*e;sh(x,sm([[e*15,760,1],[e*230,760,1],[e*200+k*60,790+L-Math.max(0,k)*90,1],[e*45+k*60,790+L-Math.max(0,k)*90,1]]),pants,{lw:11,sd:[30,0]});sh(x,sm([[e*34+k*60,780+L-Math.max(0,k)*90],[e*210+k*60,780+L-Math.max(0,k)*90],[e*226+k*60,820+L-Math.max(0,k)*90],[e*34+k*60,820+L-Math.max(0,k)*90]]),o.shoe||'#1d1824',{lw:10})}
 x.save();x.beginPath();x.rect(-900,-900,1800,1740);x.clip();x.scale(.84,1);f();x.restore();ln(x,[[-300,840],[0,846],[300,840]],10,INK,.9,.02,.02);x.restore()}
function folk(x,t,L){L.forEach(([w,X,Y,s,o],i)=>P.at(x,X,Y,s,()=>K[w](x,...(w=='kid'?[o.who||'son']:[]),{open:P.blink(t,i*1.3),breath:P.br(t,i),t,...o})))}
module.exports={box,txt,shade,wall,fillw,hl,steam,bulb,desk,planks,lampT,streetlamp,stand,folk};
