import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,tree,bush,flowers,hill,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,hold,SC} from './base.js';
let S,D,C,sh,zb,rm,az,H1,H2,sun,birds=[];const R=rng(3);
window.load=async()=>{D=await J('jkb1.json');C=Q.capsFrom(D);S=Q.stage({sh:8,ki:2.7,env:.6,key:'#ffe2b8',kp:[-5,8,7],rim:'#ffc99a',ri:1.8});const sc=S.sc;
 sky(sc,'#ff9f7a','#ffe7b8',['#ffdcae',16,60]);plane(sc,'#8fbf5a',90,90);
 hill(sc,'#7fa860',-9,-17,13,5,6);hill(sc,'#a2c77a',10,-19,15,6.5,6);hill(sc,'#6f9a55',0,-24,22,5,6);
 sun=sph(sc,'#fff1a8',1.6,[1,3.2,-21]);sun.material=new THREE.MeshBasicMaterial({color:'#fff1b0',fog:false});glow(sc,'#ffd27a',16,[1,3.4,-20.5],.8);glow(sc,'#fff3c0',7,[1,3.3,-20.4],.9);
 box(sc,'#c98f5a',[8,.22,5.6],[0,.11,-.4],null,.8);for(let i=0;i<9;i++)box(sc,i%2?'#b87d4a':'#d49a62',[.88,.02,5.6],[-3.5+i*.88,.23,-.4]);
 box(sc,'#7b5bd6',[1.3,.05,2.6],[-1.5,.27,.5],null,.9);box(sc,'#2fb5a8',[1.3,.05,2.6],[1.5,.27,.5],null,.9);box(sc,'#f06a95',[1.5,.05,1.5],[0,.27,-1.9],null,.9);
 box(sc,'#fff3dc',[1.2,.5,.8],[0,.5,-2.6],null,.7);cyl(sc,'#f2b632',.45,.45,.06,[0,.78,-2.6],[PI/2,0,0],.3);
 for(const x of[-5.5,5.5,-8,7.5,-11,10])tree(sc,x,-3-R()*5,1.4+R()*.5,R);for(let i=0;i<5;i++)bush(sc,-6+i*3,-6.5,1.3,undefined,R);
 flowers(sc,90,-6,6,2.4,5,undefined,R);
 sh=A.sheru();zb=make('zebra',0);rm=make('mendha',0);for(const c of[sh,zb,rm])sc.add(c.g);
 // little props: water bottle and a rolled mat for Sheru
 sc.add(cap(mat('#4aa8ff',.4),.09,.3,[2.4,.45,1.6]));
 for(let i=0;i<7;i++){const b=G(ball(mat('#2a2a2a'),null,[.14,.05,.05]));b.userData={x:R()*10-5,y:6+R()*3,z:-12-R()*4,s:.4+R()*.5};sc.add(b);birds.push(b)}
 H1=hgt(sh);H2=hgt(rm);const m=sn(D);az=[actor(zb,D,'Z',{pos:[[0,0,-1.9]],ry:[[0,0]],y:[[0,.28]],mood:[[0,'happy'],[m.a(2)+.6,'shocked'],[m.a(3),'laughing'],[m.a(5)-.2,'happy']],h:[[0,0,0,0],[m.a(1),.05,0,.1],[m.a(5),-.1,0,-.08]],
  a0:[[m.a(1),IDLE],[m.a(1)+.3,[1.2,.5,.6,0]],[m.b(1)+.2,[1.2,.5,.6,0]],[m.b(1)+.7,IDLE],[m.a(5),[.7,.4,.5,0]],[m.b(5),[.7,.4,.5,0]],[m.b(5)+.5,IDLE]],
  a1:[[m.a(1),IDLE],[m.a(1)+.3,[1.3,.4,.5,0]],[m.b(1)+.2,[1.3,.4,.5,0]],[m.b(1)+.7,IDLE],[m.a(5),[.9,.7,.5,0]],[m.b(5),[.9,.7,.5,0]],[m.b(5)+.5,IDLE]]}),
 actor(rm,D,'R',{pos:[[0,1.55,.4]],ry:[[0,-.25]],y:[[0,.28]],mood:[[0,'sly'],[m.a(2),'shocked'],[m.a(3)-.1,'laughing'],[m.a(4),'proud'],[m.a(4)+1.5,'worried'],[m.a(5)+.8,'happy']],look:[[0,-.3,0]],h:[[0,0,0,0],[m.a(3),-.2,-.15,.1]],
  a1:[[m.a(3),IDLE],[m.a(3)+.3,[.5,.2,1.4,0]],[m.b(3),[.5,.2,1.4,0]],[m.b(3)+.4,IDLE]]})];
 window.sh_act=actor(sh,D,'S',{pos:[[0,-3.4,.5],[1.4,-1.55,.5]],ry:[[0,0]],y:[[0,.28]],h:[[0,0,0,0],[m.a(0),-.05,.1,-.05],[m.a(6),-.12,0,.05]],
  a1:[[0,[.6,.55,.9,.2]],[m.a(0)-.3,[.6,.55,.9,.2]],[m.a(0),[.9,.5,.8,.2]],[m.b(0),[.9,.5,.8,.2]],[m.b(0)+.5,IDLE],[m.a(6),[.4,.8,1.1,0]],[m.b(6),[.4,.8,1.1,0]],[m.b(6)+.5,IDLE]],
  a0:[[m.a(6),IDLE],[m.a(6)+.3,[.4,.5,1.3,.2]],[m.b(6),[.4,.5,1.3,.2]],[m.b(6)+.5,IDLE]]});
};
window.frame=t=>{const m=sn(D),a=m.a,b=m.b;
 for(const f of az)f(t);window.sh_act(t);
 // Sheru: walks in with sunglasses on, flips into a tangle after the narrator says so, unwinds when Zeenat says breathe
 const rel=a(5)+1.0,k1=ss(a(2)+.7,a(2)+1.25,t)*(1-ss(rel+.3,rel+1.0,t)),k2=ss(a(4)+.9,a(4)+1.5,t)*(1-ss(rel+.6,rel+1.3,t));
 sh.g.rotation.z=PI*k1;sh.g.position.y=.28+H1*SC*.98*k1;rm.g.rotation.z=PI*k2;rm.g.position.y=.28+H2*SC*.98*k2;
 const w=Math.sin(t*9);if(k1>.5){sh.A[0].pose(.9+w*.3,.2,.6+w*.2,0);sh.A[1].pose(.9-w*.3,.2,.6-w*.2,0);sh.L[0].pose(.7+w*.12,1.6);sh.L[1].pose(-.5-w*.1,1.9);sh.g.rotation.x=Math.sin(t*5)*.05*k1}
 if(k2>.5){rm.A[0].pose(1.0+w*.3,.1,.5,0);rm.A[1].pose(1.0-w*.3,.1,.5,0);rm.L[0].pose(-.6,1.8+w*.1);rm.L[1].pose(.8,1.5-w*.1)}
 sh.shades(Math.max(ss(a(2)+.8,a(2)+1.1,t)*(1-ss(rel+.8,rel+1.2,t)),ss(b(6)-.6,b(6)-.3,t)));
 birds.forEach((o,i)=>{const u=o.userData;o.position.set(((u.x+t*u.s*1.5+30)%24)-12,u.y,u.z);o.scale.set(1,1+Math.sin(t*14+i)*.8,1)});
 const x=sn(D);
 cam(S,[[b(0)+.2,[-.6,2.5,7.4],[-1.3,2.3,.5],[-1.2,2.5,6.0],[-1.5,2.4,.5],31],
  [b(1)+.1,[1.7,2.2,5.6],[0,2.1,-1.6],[1.1,2.1,4.9],[0,2.0,-1.8],30],
  [b(2)+.15,[-2.6,2.3,6.5],[-1.5,1.7,.5],[-1.9,1.5,5.7],[-1.6,1.4,.5],34],
  [b(3)+.2,[2.4,2.0,4.8],[1.5,2.2,.4],[2.0,2.1,4.0],[1.5,2.2,.4],30],
  [b(4)+.2,[0,1.9,11.5],[0,1.8,.4],[0,1.9,10.5],[0,1.8,.4],34],
  [b(5)+.2,[.2,2.0,6.6],[-.2,1.9,-.8],[0,1.9,5.8],[-.2,1.9,-.6],30],
  [99,[-.9,2.1,6.4],[-1.2,2.0,.5],[-.6,2.2,5.4],[-1.2,2.1,.5],32]],t);
 return S.out(x=>{Q.drawCap(x,C,t,{hot:/^(aasan|mayurasan|phans|puzzle|saans|boss|student|sab|sheru)/i,y:1480})})};
