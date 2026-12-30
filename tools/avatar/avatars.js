import {THREE,PI,G,at,ball,cap,lathe,tube,M,mat,rrect,shell,fur,eye,arm,leg,lerp,clamp} from './lib.js';
function mouthOpen(w,h,d,teeth=true){const g=new THREE.Group(),i=ball(mat('#5a1420',.5),null,[w,h,d]),t=ball(mat('#e4697a',.5),[0,-h*.45,d*.45],[w*.6,h*.4,d*.7]);g.add(i,t);if(teeth)g.add(ball(mat('#fffaf0',.3),[0,h*.62,d*.35],[w*.72,h*.22,d*.72]));return g}
export function sheru(){
 const suit=mat('#f7f2e8',.58),suit2=mat('#e6dfd0',.6),blk=mat('#17141a',.45),gold=mat('#f2b632',.22,{metalness:.75}),fc=mat('#e7a552',.6),cream=mat('#f8d9a4',.6),red=mat('#c8202f',.5);
 const g=new THREE.Group(),hipY=1.32,hips=at(new THREE.Group(),0,hipY,0),chest=at(new THREE.Group(),0,.12,0);g.add(hips);hips.add(ball(suit,[0,-.02,0],[.42,.3,.33]),chest);
 // jacket
 const prof=[[.0,-.24],[.43,-.22],[.46,0],[.5,.35],[.6,.72],[.56,.95],[.34,1.1],[0,1.14]];
 const c=document.createElement('canvas');c.width=2048;c.height=1024;const x=c.getContext('2d');x.fillStyle='#f7f2e8';x.fillRect(0,0,2048,1024);const cx=1024,P=(pts,f,st)=>{x.beginPath();pts.forEach(([a,b],i)=>x[i?'lineTo':'moveTo'](cx+a,b));x.closePath();x.fillStyle=f;x.fill();if(st){x.lineWidth=7;x.strokeStyle=st;x.lineJoin='round';x.stroke()}};
 P([[-215,70],[215,70],[0,640]],'#17141a');for(const s of[1,-1]){P([[s*200,60],[s*330,200],[s*285,290],[s*335,330],[s*4,700],[s*2,560]],'#fffdf6','#cbbf9f');P([[s*150,60],[s*232,60],[s*90,250]],'#2a2530')}x.strokeStyle='#cbbf9f';x.lineWidth=6;x.beginPath();x.moveTo(cx,690);x.lineTo(cx+4,1024);x.stroke();
 P([[215,420],[330,405],[332,425],[217,442]],'#e2d8c0');P([[228,418],[262,352],[282,392],[306,346],[322,408]],'#c8202f');
 const tex=new THREE.CanvasTexture(c);tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8;const jm=suit.clone();jm.color.set('#fff');jm.map=tex;
 const jk=lathe(jm,prof,[1,1,.68]);jk.rotation.y=PI;chest.add(jk);
 const spl=new THREE.SplineCurve(prof.map(p=>new THREE.Vector2(...p))).getPoints(200),surf=(a,y,o=0)=>{let r=0;for(const p of spl)if(Math.abs(p.y-y)<.012)r=Math.max(r,p.x);return[Math.sin(a)*(r+o),y,Math.cos(a)*(r*.68+o)]};
 for(const y of[.17,.0])chest.add(ball(gold,surf(.05,y,.01),.036));
 const cp=[];for(let i=-10;i<=10;i++){const u=i/10;cp.push(surf(u*.95,.62+.38*Math.pow(Math.abs(u),1.7),.03))}chest.add(tube(gold,cp,.032,90));const pd=surf(0,.53,.05);chest.add(M(new THREE.CylinderGeometry(.105,.105,.045,32),gold,pd,null,[PI/2-.12,0,0]),M(new THREE.TorusGeometry(.082,.012,8,32),mat('#fff0b8',.25,{metalness:.6}),[pd[0],pd[1],pd[2]+.026],null,[-.12,0,0]));
 const A=[-1,1].map(s=>{const a=arm(s,{mu:suit,mf:suit,mh:fc,r:.155,l1:.5,l2:.5,hr:.16,cuff:gold});at(a,s*.62,.84,0);chest.add(a,ball(suit,[s*.56,.84,0],[.21,.2,.2]));return a});
 const L=[-1,1].map(s=>{const l=leg(s,{m:suit,r:.185,l1:.55,l2:.58,shoe:G(ball(blk,[0,-.04,.1],[.17,.12,.31]),ball(blk,[0,0,-.03],[.15,.14,.16]))});at(l,s*.22,-.05,0);hips.add(l);return l});
 const tail=G(tube(fc,[[0,0,-.28],[0,-.2,-.6],[0,.1,-.9],[0,.55,-.95]],.05),ball(mat('#7d3d17',.8),[0,.68,-.95],[.13,.2,.13]));hips.add(tail);
 // head
 const head=at(new THREE.Group(),0,1.5,.02);chest.add(head);
 head.add(ball(fc,null,[.5,.5,.46]));
 const mm=(r,n,len,w,cols,z,seed,droop)=>{const f=fur({r:[r,r*1.02,r*.62],n,len,w,cols,seed,droop,jit:.3,skip:u=>u.z>.34||(u.y<-.62&&u.z>-.35)});f.position.set(0,.0,z);return f};
 head.add(ball(mat('#7d3d17',.85),[0,0,-.16],[.6,.62,.42]),mm(.6,260,.5,.125,['#7d3d17','#8f4a1c','#6d3212'],-.12,3,.5),mm(.52,190,.42,.115,['#c2691f','#b55a19','#d67c28'],.03,5,.4));
 for(let i=0;i<7;i++){const a=(i-3)*.2;head.add(ball(mat(i%2?'#d67c28':'#c2691f',.8),[Math.sin(a)*.4,.56-Math.abs(a)*.1,.2],[.085,.2,.075],[-.5,0,-a*1.3]))}
 for(const s of[1,-1])head.add(ball(fc,[s*.4,.46,.32],[.135,.145,.08]),ball(mat('#c97b62',.7),[s*.4,.46,.38],[.082,.092,.05]));
 const E=[-1,1].map(s=>{const e=eye(.125,'#7a4a17','#e7a552');at(e,s*.185,.1,.375);head.add(e);return e});
 const br=[-1,1].map(s=>{const b=cap(mat('#6d3212',.8),.036,.15,[s*.19,.3,.42],[0,0,PI/2+s*.2]);head.add(b);return b});
 for(const s of[1,-1]){head.add(ball(cream,[s*.105,-.13,.46],[.165,.135,.15]));for(let i=0;i<3;i++)head.add(ball(mat('#8a5a30'),[s*(.12+i*.045),-.12-(i%2)*.04,.605-i*.018],.011))}
 head.add(ball(cream,[0,.02,.44],[.12,.17,.12]),ball(mat('#2b1712',.3),[0,.0,.585],[.095,.062,.06]));
 const jaw=at(new THREE.Group(),0,-.2,.3);jaw.add(ball(mat('#5a1420'),[0,.025,.12],[.15,.05,.13]),ball(mat('#e4697a'),[0,.03,.17],[.09,.035,.08]),ball(cream,[0,-.045,.11],[.17,.085,.15]),M(new THREE.ConeGeometry(.06,.2,8),mat('#7d3d17',.8),[0,-.17,.15],null,[PI,0,0]));head.add(jaw);
 const lens=mat('#0d0c12',.06,{metalness:.3}),sh=at(new THREE.Group(),0,.105,.5);for(const s of[1,-1]){const f=rrect(.32,.215,.075,.035,gold);at(f,s*.19,0,0);f.rotation.y=s*.18;const l=rrect(.27,.165,.06,.05,lens);at(l,s*.19,0,.008);l.rotation.y=s*.18;sh.add(f,l,cap(gold,.014,.34,[s*.37,.02,-.18],[PI/2,0,s*.1]))}sh.add(cap(gold,.018,.06,[0,.03,.02],[0,0,PI/2]));head.add(sh);
 return{g,hips,chest,head,A,L,E,hipY,tail,sh,br,talk(a){jaw.rotation.x=a*.42;jaw.position.y=-.2-a*.035},shades(d){sh.position.set(0,.105-d*.15,.5+d*.09);sh.rotation.x=d*.28}}}
export function chick(col='#ffd23c'){const y=mat(col,.75),o=mat('#f28a1e',.5),g=new THREE.Group(),b=at(new THREE.Group(),0,.4,0);g.add(b);
 b.add(ball(y,[0,0,0],[.3,.29,.29]),ball(y,[0,.1,-.28],[.1,.12,.12]));const head=at(new THREE.Group(),0,.36,.05);b.add(head);head.add(ball(y,null,.235));
 for(const s of[-1,0,1])head.add(M(new THREE.ConeGeometry(.03,.16,6),y,[s*.035,.27,0],null,[0,0,-s*.5]));
 const E=[-1,1].map(s=>{const e=eye(.075,'#3a2216',col,{big:1.35});at(e,s*.095,.045,.18);head.add(e);head.add(ball(mat('#ffab6b',.8),[s*.16,-.05,.16],[.04,.028,.02]));return e});
 const up=M(new THREE.ConeGeometry(.062,.13,12),o,[0,-.015,.27],[1,1,.6],[PI/2,0,0]),lo=at(G(M(new THREE.ConeGeometry(.055,.1,12),o,[0,0,.05],[1,1,.5],[PI/2,0,0])),0,-.04,.215);head.add(up,lo);
 const Wn=[-1,1].map(s=>{const w=at(G(ball(y,[s*.05,-.1,0],[.06,.15,.12])),s*.27,.07,0);b.add(w);return w});
 const F=[-1,1].map(s=>{const f=at(G(cap(o,.022,.12,[0,-.08,0]),ball(o,[0,-.16,.04],[.065,.018,.09])),s*.1,.18,0);g.add(f);return f});
 return{g,b,head,E,talk(a){lo.rotation.x=a*.75},wings(a){Wn.forEach((w,i)=>w.rotation.z=(i?1:-1)*a)},walk(p){b.position.y=.4+Math.abs(Math.sin(p*PI))*.05;b.rotation.z=Math.sin(p*PI)*.1;F.forEach((f,i)=>{const q=Math.sin(p*PI+(i?PI:0));f.rotation.x=-q*.6;f.position.y=.18+Math.max(0,Math.cos(p*PI+(i?PI:0)))*.05})}}}
export function hen(){const w=mat('#fbf4e6',.75),r=mat('#d8323a',.5),o=mat('#f0962a',.5),g=new THREE.Group(),b=at(new THREE.Group(),0,.85,0);g.add(b);b.add(ball(w,null,[.52,.48,.62]));
 for(let i=0;i<5;i++)b.add(ball(mat(i%2?'#efe2c9':'#fbf4e6',.75),[(i-2)*.09,.32,-.62],[.07,.3,.12],[-.5,0,-(i-2)*.2]));
 const head=at(new THREE.Group(),0,.62,.38);b.add(head,ball(w,[0,.36,.28],[.25,.36,.25]));head.add(ball(w,null,.26));for(let i=0;i<3;i++)head.add(ball(r,[0,.25-(i==2)*.04,.1-i*.12],[.05,.1,.08]));head.add(ball(r,[0,-.2,.22],[.05,.1,.04]),M(new THREE.ConeGeometry(.075,.2,12),o,[0,-.03,.32],[1,1,.7],[PI/2,0,0]));
 const E=[-1,1].map(s=>{const e=eye(.07,'#5a3216','#f0dcc0',{lash:1});at(e,s*.13,.06,.18);head.add(e);return e});
 const d=mat('#d9467e',.7,{side:THREE.DoubleSide});const sc=M(new THREE.SphereGeometry(.31,32,20,0,PI*2,0,PI*.56),d,[0,.01,-.045],null,[-.62,0,0]);head.add(sc);for(let i=0;i<14;i++){const a=i/14*PI*2;const p=ball(mat('#ffd23c'),[Math.sin(a)*.3,-.05,Math.cos(a)*.3],.022);sc.add(p)}
 for(const s of[1,-1])b.add(ball(mat('#efe2c9',.75),[s*.47,.02,-.05],[.1,.27,.4]));
 const F=[-1,1].map(s=>{const f=at(G(cap(o,.035,.32,[0,-.18,0]),ball(o,[0,-.38,.07],[.11,.028,.16])),s*.2,.42,0);g.add(f);return f});
 return{g,b,head,E,walk(p){b.position.y=.85+Math.abs(Math.sin(p*PI))*.05;b.rotation.z=Math.sin(p*PI)*.07;head.position.z=.38+Math.sin(p*PI*2)*.07;F.forEach((f,i)=>{const q=Math.sin(p*PI+(i?PI:0));f.rotation.x=-q*.5;f.position.y=.42+Math.max(0,Math.cos(p*PI+(i?PI:0)))*.08})}}}
export function yeti({cols=['#2fa7a5','#3bb8b2','#289391'],skin='#ffd9b8',base='#2a9694',horn='#fff0d2',seed=2}={}){
 const b=mat(base,.9),sk=mat(skin,.6),h=mat(horn,.5),g=new THREE.Group(),hipY=.62,hips=at(new THREE.Group(),0,hipY,0),chest=at(new THREE.Group(),0,.0,0);g.add(hips);hips.add(chest);
 chest.add(ball(b,[0,.42,0],[.66,.72,.56]));const bf=fur({r:[.66,.72,.56],n:900,len:.23,w:.062,cols,seed,droop:.95,skip:u=>u.y>.93});bf.position.y=.42;chest.add(bf);
 const head=at(new THREE.Group(),0,1.32,.02);chest.add(head);head.add(ball(b,null,[.6,.55,.52]));head.add(fur({r:[.6,.55,.52],n:760,len:.22,w:.058,cols,seed:seed+4,droop:.55,skip:u=>u.z>.55&&Math.abs(u.x)<.66&&u.y<.42&&u.y>-.68}));
 head.add(ball(sk,[0,-.05,.2],[.46,.36,.38]));for(let i=0;i<5;i++)head.add(M(new THREE.ConeGeometry(.075,.34,7),mat(cols[i%3],.85),[(i-2)*.1,.5-Math.abs(i-2)*.03,.32],null,[1.05,0,-(i-2)*.28]));
 for(const s of[1,-1]){const p=[[s*.36,.4,0],[s*.52,.58,.02],[s*.56,.78,.05]];head.add(M(new THREE.ConeGeometry(.1,.36,16),h,[s*.45,.56,0],null,[0,0,-s*.5]),ball(sk,[s*.6,-.02,.0],[.09,.12,.06]),ball(mat('#ff9d8a',.8),[s*.32,-.15,.45],[.085,.055,.04]))}
 const E=[-1,1].map(s=>{const e=eye(.135,'#5b3a8c',skin,{big:1.25,happy:1});at(e,s*.17,.045,.48);head.add(e);return e});
 const br=[-1,1].map(s=>{const q=cap(mat(base,.9),.03,.13,[s*.18,.25,.52],[0,0,PI/2]);head.add(q);return q});
 head.add(ball(mat('#f0a184',.5),[0,-.09,.585],[.055,.042,.04]));
 const mo=at(mouthOpen(.15,.12,.08),0,-.22,.5),sm=tube(mat('#7a2e2a',.6),[[-.11,-.19,.535],[-.055,-.222,.558],[0,-.232,.565],[.055,-.222,.558],[.11,-.19,.535]],.013,24);head.add(mo,sm,M(new THREE.ConeGeometry(.026,.06,8),mat('#fff'),[.07,-.215,.57],null,[PI,0,0]));
 const A=[-1,1].map(s=>{const a=arm(s,{mu:b,mf:b,mh:sk,r:.13,l1:.36,l2:.38,hr:.14});at(a,s*.55,.78,.05);chest.add(a);for(const[p,l,y]of[[a,.36,-.18],[a.el,.34,-.17]]){const f=fur({r:[.145,l*.62,.145],n:150,len:.16,w:.05,cols,seed:seed+9,droop:1.3});f.position.y=y;p.add(f)}return a});
 const L=[-1,1].map(s=>{const l=leg(s,{m:b,r:.17,l1:.2,l2:.24,shoe:G(ball(sk,[0,-.06,.13],[.18,.12,.27]),...[-1,0,1].map(i=>ball(sk,[i*.1,-.06,.38],.068)))});at(l,s*.28,.0,.05);hips.add(l);const f=fur({r:[.2,.28,.2],n:170,len:.17,w:.055,cols,seed:seed+13,droop:1.2});f.position.y=-.1;l.add(f);return l});
 return{g,hips,chest,head,A,L,E,br,hipY,mouth(o,w=1){mo.visible=o>.06;sm.visible=!mo.visible;mo.scale.set(w,Math.max(.08,o),1)}}}
export function girl(){
 const sk=mat('#d99a6c',.55),hair=mat('#24161f',.38),kur=mat('#b8263f',.72),gold=mat('#f0bb45',.3,{metalness:.6}),shal=mat('#f3e3c3',.75),lip=mat('#b03a44',.45);
 const g=new THREE.Group(),hipY=1.3,hips=at(new THREE.Group(),0,hipY,0),chest=at(new THREE.Group(),0,.15,0);g.add(hips);
 const skirt=lathe(kur,[[.27,.12],[.31,-.05],[.38,-.35],[.5,-.72],[.56,-.8]],[1,1,.8]);skirt.material.side=THREE.DoubleSide;hips.add(skirt,chest);const hem=M(new THREE.TorusGeometry(.545,.026,10,60),gold,[0,-.775,0],[1,.8,1],[PI/2,0,0]);const hem2=M(new THREE.TorusGeometry(.5,.01,8,60),gold,[0,-.68,0],[1,.8,1],[PI/2,0,0]);hips.add(hem,hem2);
 for(let i=0;i<22;i++){const a=i/22*PI*2;hips.add(ball(gold,[Math.sin(a)*.44,-.55,Math.cos(a)*.44*.8],.017))}
 chest.add(lathe(kur,[[0,-.1],[.27,-.08],[.26,.1],[.31,.38],[.29,.54],[.13,.65],[0,.66]],[1,1,.72]),cap(sk,.085,.16,[0,.7,0]));

 const A=[-1,1].map(s=>{const a=arm(s,{mu:kur,mf:kur,mh:sk,r:.085,l1:.36,l2:.36,hr:.082,cuff:gold,f:4});at(a,s*.3,.51,0);chest.add(a,ball(kur,[s*.285,.51,0],.105));for(let i=0;i<3;i++)a.el.add(M(new THREE.TorusGeometry(.066,.011,8,24),mat(['#f0bb45','#2fa58b','#f0bb45'][i],.3),[0,-.375+i*-.022,0],null,[PI/2,0,0]));return a});
 const L=[-1,1].map(s=>{const l=leg(s,{m:shal,r:.12,l1:.52,l2:.6,shoe:G(ball(mat('#c9862b',.5),[0,-.03,.07],[.085,.055,.17]))});at(l,s*.13,-.05,0);hips.add(l);return l});
 const head=at(new THREE.Group(),0,1.12,.02);chest.add(head);
 head.add(shell(sk,[.37,.41,.35],(x,y,z)=>1-(y<-.1?Math.pow(-y-.1,1.5)*.16*(1+Math.abs(x)*.6):0)+(z>.2&&y<-.05&&y>-.6?.02*Math.abs(x):0)));
 const hl=(x,y,z)=>{const line=.8-Math.pow(Math.abs(x),1.7)*1.25;let k=z<-.02?(y<-.45?Math.max(0,1-(-.45-y)/.25):1):Math.min(1,Math.max(0,(y-line)/.07));k=k*k*(3-2*k);const part=z>-.5?Math.exp(-x*x/.0012)*.045:0;return lerp(.78,1.115,k)-part*k+k*.014*Math.sin(Math.atan2(x,y+.3)*26)};
 head.add(shell(hair,[.385,.425,.375],hl,170));
 for(const s of[1,-1])head.add(ball(sk,[s*.365,-.06,.02],[.035,.065,.045]),tube(hair,[[s*.345,.1,.13],[s*.375,-.06,.13],[s*.365,-.25,.12],[s*.335,-.38,.14]],.017,24),M(new THREE.TorusGeometry(.03,.008,8,20),gold,[s*.385,-.145,.04]),ball(gold,[s*.385,-.2,.04],[.036,.04,.036]),ball(gold,[s*.385,-.245,.04],.013),ball(mat('#ea8d74',.8),[s*.215,-.125,.236],[.066,.04,.03],[0,s*.65,0]));
 const E=[-1,1].map(s=>{const e=eye(.1,'#5a3218','#d99a6c',{lash:1,big:1.28});at(e,s*.142,-.005,.262);e.scale.set(1.0,1.12,.92);head.add(e);return e});
 const br=[-1,1].map(s=>{const b=tube(hair,[[s*.07,.172,.342],[s*.145,.197,.322],[s*.225,.172,.278]],.0125,16);head.add(b);return b});
 head.add(ball(mat('#cf8c60',.55),[0,-.1,.345],[.026,.026,.03]),ball(gold,[.024,-.103,.362],.007));
 const mo=at(mouthOpen(.058,.05,.035),0,-.222,.302),l1=tube(lip,[[-.06,-.2,.301],[-.025,-.207,.325],[0,-.212,.328],[.025,-.207,.325],[.06,-.2,.301]],.0105,20),l2=tube(lip,[[-.055,-.208,.308],[0,-.236,.324],[.055,-.208,.308]],.0135,20);head.add(mo,l1,l2);
 const braid=at(new THREE.Group(),0,-.08,-.4);const B=[];let par=braid;for(let i=0;i<9;i++){const s=at(new THREE.Group(),0,i?-.125:0,0);s.add(ball(hair,[0,-.05,0],[.1-i*.005,.095,.09-i*.004]));par.add(s);par=s;B.push(s)}par.add(ball(gold,[0,-.13,0],[.05,.035,.05]),ball(hair,[0,-.2,0],[.05,.09,.05]));head.add(braid);
 for(let i=0;i<5;i++)head.add(ball(mat('#fff6e0',.7),[-.25+i*.035,.05-i*.085+.12,-.36-i*.01],.036));
 // dupatta: two soft tails that the breeze moves
 const dm=mat('#f7d77a',.75,{side:THREE.DoubleSide,transparent:true,opacity:.96});const D=[-1,1].map(s=>{const ge=new THREE.PlaneGeometry(.3,1,8,24);const m=M(ge,dm);chest.add(m);return m});
 const loop=M(new THREE.TorusGeometry(.185,.045,12,48),dm,[0,.56,.01],[1.3,1,.8],[PI/2+.3,0,0]);chest.add(loop);
 const cloth=t=>D.forEach((m,k)=>{const s=k?1:-1,P=m.geometry.attributes.position;for(let i=0;i<=24;i++)for(let j=0;j<=8;j++){const v=i/24,u=j/8-.5,w=v*v;P.setXYZ(i*9+j,s*(.21+v*.16)+u*(.17+v*.2)+Math.sin(t*1.5+v*3+s)*.1*w+w*.16,.58-v*1.3+w*.12,-.2-Math.sin(v*PI*.5)*.32+Math.sin(u*9+v*2)*.022-Math.sin(t*1.9+v*4+k)*.12*w)}P.needsUpdate=true;m.geometry.computeVertexNormals()});
 return{g,hips,chest,head,A,L,E,br,hipY,cloth,br8:braid,braid(t){B.forEach((b,i)=>{b.rotation.z=Math.sin(t*1.5-i*.45)*.035;b.rotation.x=-.03+Math.sin(t*1.2-i*.4)*.03})},mouth(o){mo.visible=o>.08;mo.scale.set(1-.2*o,Math.max(.1,o),1);l2.position.y=mo.visible?-.075*o*.55:0;l1.position.y=mo.visible?.02*o:0}}}
