import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,stars,hill,rain,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,hold,lamp,SC} from './base.js';
let S,D,C,sh,tg,bn,acts,rn,U1,U2,Up,puddles=[];const R=rng(12);
function umb(sc,col,r){const g=G();g.add(cap(mat('#3a2a22',.5),.025,r*1.5,[0,-r*.7,0]));const c=M(new THREE.SphereGeometry(r,32,16,0,PI*2,0,PI*.42),mat(col,.6,{side:THREE.DoubleSide}),[0,0,0]);c.scale.y=.75;g.add(c);g.add(ball(mat('#3a2a22'),[0,r*.32,0],.04));for(let i=0;i<8;i++){const a=i*PI/4;g.add(cap(mat('#2a2a30'),.01,r*.9,[Math.cos(a)*r*.46,-.0,Math.sin(a)*r*.46],[Math.sin(a)*1.0,0,-Math.cos(a)*1.0]))}sc.add(g);return g}
window.load=async()=>{D=await J('jkb3.json');C=Q.capsFrom(D);S=Q.stage({sh:8,ki:1.4,env:.3,key:'#c6d4ff',kp:[-5,8,6],rim:'#8fa0ff',ri:1.2});const sc=S.sc;
 sky(sc,'#2a3556','#6b7fa8',['#4a5a82',9,38]);plane(sc,'#38424f',70,70);
 box(sc,'#59606e',[30,.05,6],[0,.03,2.6],null,.3);box(sc,'#7a828f',[30,.2,1.6],[0,.1,-1.9]);for(let i=0;i<12;i++)box(sc,'#ffd23f',[.9,.02,.12],[-9+i*1.8,.07,3]);
 for(let i=0;i<5;i++){puddles.push(M(new THREE.CircleGeometry(.5+R()*.5,28),new THREE.MeshStandardMaterial({color:'#9fb4d8',roughness:.05,metalness:.6}),[-5+R()*10,.07,.8+R()*3],null,[-PI/2,0,0]))}puddles.forEach(p=>sc.add(p));
 // bus shelter
 box(sc,'#e8493e',[4.4,.18,2.2],[0,3.4,-2.1]);box(sc,'#2a2e3a',[.12,3.3,.12],[-2.1,1.65,-1.2]);box(sc,'#2a2e3a',[.12,3.3,.12],[2.1,1.65,-1.2]);box(sc,'#2a2e3a',[.12,3.3,.12],[-2.1,1.65,-3]);box(sc,'#2a2e3a',[.12,3.3,.12],[2.1,1.65,-3]);
 const gl=box(sc,'#a8d8ff',[4.1,2.8,.05],[0,1.7,-3.05],null,.1);gl.material.transparent=true;gl.material.opacity=.35;box(sc,'#7a4a2a',[3.2,.14,.7],[0,.8,-2.7]);box(sc,'#ffe38a',[1.9,.7,.05],[0,2.9,-2.95]);
 for(const x of[-7,7]){lamp(sc,x,4.6,-1.2,'#ffd98a',6,3.5);}
 for(let i=0;i<7;i++){const h=3+R()*4;box(sc,['#3a4468','#4a3a68','#2f4a6a'][i%3],[2.2,h,1.8],[-9+i*3,h/2,-9]);for(let k=0;k<4;k++)for(let l=0;l<2;l++)if(R()<.6)box(sc,'#ffd98a',[.3,.35,.05],[-9.6+i*3+l*.8,1+k*.9,-8.05])}
 rn=rain(sc,360,'#cfe0ff',3);
 sh=A.sheru();tg=make('khooni',0);bn=make('khargoshbaby',0);for(const c of[sh,tg,bn])sc.add(c.g);
 U1=umb(sc,'#1e2a5a',1.35);U2=umb(sc,'#ff4a5a',.62);const m=sn(D);
 acts=[actor(tg,D,'T',{pos:[[0,-.7,-1.5]],ry:[[0,.1]],y:[[0,.2]],mood:[[0,'angry'],[m.a(3)+.3,'shocked'],[m.a(5),'shy'],[m.a(6)+.4,'happy']],look:[[0,.2,0]],h:[[0,0,0,0],[m.a(1),-.2,.25,0],[m.a(5),.25,0,.1]],
   a0:[[0,[.5,.7,1.4,0]],[m.a(1),[.5,.7,1.4,0]],[m.a(1)+.2,[.9,.5,.9,0]],[m.b(1),[.9,.5,.9,0]],[m.b(1)+.4,[.5,.7,1.4,0]]],a1:[[0,[.4,.9,1.6,0]]]}),
  actor(bn,D,'B',{pos:[[0,-5,2],[.4,1.1,1.4],[99,1.1,1.4]],ry:[[0,-.4],[m.a(5),-.2],[m.a(6),-.5]],y:[[0,.2]],mood:[[0,'sad'],[m.a(2),'worried'],[m.a(4),'shy'],[m.a(6),'happy']],h:[[0,0,0,0],[m.a(2),.2,0,.1]],a0:[[0,[.4,1.0,1.2,0]]],a1:[[m.a(6),[.4,1.0,1.2,0]]]}),
  actor(sh,D,'S',{pos:[[0,5.5,3],[m.a(3)+.3,5.5,3],[m.b(3)+.5,2.5,1.8],[99,2.5,1.8]],ry:[[0,-.6],[m.a(4),-.3]],y:[[0,.2]],h:[[0,0,0,0],[m.a(4),-.1,-.3,0]],a0:[[0,IDLE],[m.a(4),IDLE],[m.a(4)+.3,[1.0,.4,.8,0]],[m.b(4),[1.0,.4,.8,0]],[m.b(4)+.5,IDLE]]})];
};
window.frame=t=>{const m=sn(D),a=m.a,b=m.b;acts.forEach(f=>f(t));rn(t);
 const share=ss(a(5),b(6)+.3,t),flip=ss(a(3)+.2,a(3)+.55,t),sx=lerp(-.7,.45,share);
 // Dahaad: big umbrella up, flips inside out in the gust, then he steps under the red one
 tg.g.position.x=sx;tg.g.position.z=lerp(-1.5,.8,share);bn.g.position.x=lerp(1.1,.95,share);bn.g.position.z=lerp(1.4,.8,share);
 const hp=hand(tg,0,[0,-.2,.1]);U1.visible=t<b(4);U1.position.set(hp.x,hp.y+1.9,hp.z);U1.rotation.set(0,0,Math.sin(t*20)*.18*ss(a(3)-.3,a(3)+.3,t)*(1-flip)+flip*PI);U1.scale.setScalar(1-ss(b(3)+.2,b(3)+.8,t)*.0);
 const hq=hand(bn,0,[0,-.12,.05]),up=1+share*.3;const s2=lerp(1,2.7,share);U2.position.set(lerp(hq.x,(tg.g.position.x+bn.g.position.x)/2,share),hq.y+.9*s2+.1,hq.z);U2.scale.setScalar(s2);U2.rotation.z=Math.sin(t*2)*.03;
 puddles.forEach((p,i)=>p.scale.setScalar(1+Math.sin(t*3+i)*.05));
 sh.shades(ss(b(6)-.2,b(6)+.2,t));
 cam(S,[[b(0)+.2,[1.6,2.8,11],[0,1.8,-.5],[.6,2.4,8.6],[0,1.8,-.5],31],
  [b(1)+.15,[-1.7,2.2,4.2],[-.7,2.2,-1.5],[-1.2,2.3,3.5],[-.7,2.3,-1.5],32],
  [b(2)+.15,[2.2,.9,3.4],[1.1,1.0,1.4],[1.7,1.0,3.0],[1.1,1.1,1.4],34],
  [b(3)+.2,[0,2.6,7.2],[-.2,2.3,-.3],[0,2.6,5.8],[-.1,2.5,-.2],32],
  [b(4)+.15,[1.0,2.4,9.2],[.8,2.0,1.2],[.9,2.4,8.2],[.8,2.0,1.2],34],
  [b(6)+.2,[-.3,1.9,5.4],[.1,1.7,.8],[-.1,1.9,4.6],[.2,1.9,.8],34],
  [99,[.4,2.2,7.6],[.2,2.0,1.2],[.2,2.2,6.4],[.2,2.0,1.2],33]],t);
 return S.out(x=>{Q.drawCap(x,C,t,{hot:/^(baarish|jagah|chhatri|chhoti|dil|bada|dada|dahaad|paas)/i,y:1480})})};
