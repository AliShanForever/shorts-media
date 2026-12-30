import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,hold,SC,studio,lab,proj,V} from './base.js';
let S,D,C,gp,rb,acts,ring,flu,mk,bl,stars=[],disk;
window.load=async()=>{D=await J('lan1.json');C=Q.capsFrom(D);S=Q.stage({sh:8,ki:2.4,env:.7,key:'#fff3dc',kp:[-5,9,7]});const sc=S.sc;sc.background=new THREE.Color('#e8d9ff');
 studio(sc,'#e8d9ff','#cdb6f0','#fff0d6','#7d6bd0');
 disk=cyl(sc,'#ff9f43',1.0,1.05,.2,[-.95,.1,.6]);cyl(sc,'#ffd23f',.25,.25,.22,[-.95,.1,.6]);
 ring=G();ring.add(M(new THREE.TorusGeometry(1.05,.2,18,60),new THREE.MeshStandardMaterial({color:'#ffffff',transparent:true,opacity:.28,roughness:.1})));
 flu=M(new THREE.TorusGeometry(1.05,.14,14,60),new THREE.MeshStandardMaterial({color:'#4cc3ff',transparent:true,opacity:.7,roughness:.2}));ring.add(flu);
 mk=ball(mat('#ff3d5a',.4),null,.17);ring.add(mk);at(ring,.25,4.7,0);sc.add(ring);
 bl=ball(new THREE.MeshStandardMaterial({color:'#ffe24a',emissive:'#ffb000',emissiveIntensity:.6}),null,.2);sc.add(bl);glow(sc,'#ffe27a',1.2,[0,0,0],0);
 for(let i=0;i<5;i++){const s=ball(new THREE.MeshBasicMaterial({color:'#ffd23f'}),null,.12);sc.add(s);stars.push(s)}
 gp=make('gappu',0);rb=make('robina',0);sc.add(gp.g,rb.g);const m=sn(D);
 acts=[actor(gp,D,null,{pos:[[0,-.95,.6]],ry:[[0,0]],y:[[0,.2]],mood:[[0,'happy'],[m.a(2),'proud'],[m.b(3)-.3,'shocked'],[m.a(4),'worried'],[m.a(5),'proud']],
   a0:[[m.a(2)-.2,IDLE],[m.a(2)+.2,[1.4,.2,.4,0]],[m.b(3),[1.4,.2,.4,0]],[m.b(3)+.4,[.3,.5,1.0,0]],[m.a(5),IDLE]],a1:[[m.a(2)-.2,IDLE],[m.a(2)+.2,[1.4,.2,.4,0]],[m.b(3),[1.4,.2,.4,0]],[m.b(3)+.4,[.9,.2,.5,0]],[m.a(5),IDLE]]}),
  actor(rb,D,'N',{pos:[[0,1.2,.4]],ry:[[0,-.45]],y:[[0,.2]],mood:[[0,'happy'],[m.a(1),'proud'],[m.a(4),'worried'],[m.a(5),'laughing']],h:[[0,0,0,0],[m.a(1),-.15,-.3,0]],
   a1:[[m.a(1)-.2,IDLE],[m.a(1)+.3,[.9,.5,.9,0]],[m.b(1)+.2,[.9,.5,.9,0]],[m.a(3),[1.0,.6,.8,0]],[m.b(3),[1.0,.6,.8,0]],[m.b(3)+.4,IDLE]],
   a0:[[m.a(2),IDLE],[m.a(2)+.3,[.7,.4,.7,0]],[m.b(2),[.7,.4,.7,0]],[m.b(2)+.4,IDLE]]})];
};
const OM=6.5,TAU=.5,TAU2=1.3;
window.frame=t=>{const m=sn(D),a=m.a,b=m.b;const s0=a(2)+.3,s1=a(3)+.25;acts.forEach(f=>f(t));
 const R=OM*clamp(t-s0,0,s1-s0),w1=OM*(1-Math.exp(-(s1-s0)/TAU));
 const B=t<s0?0:t<s1?OM*((t-s0)-TAU*(1-Math.exp(-(t-s0)/TAU))):OM*((s1-s0)-TAU*(1-Math.exp(-(s1-s0)/TAU)))+w1*TAU2*(1-Math.exp(-(t-s1)/TAU2));
 const spin=t>s0&&t<s1?1:0;gp.g.rotation.y=R*.9;
 const dz=ss(s1,s1+.3,t)*(1-ss(b(5)-1.2,b(5)-.5,t));gp.g.rotation.z=Math.sin(t*5)*.12*dz;gp.g.rotation.x=Math.cos(t*4)*.07*dz;gp.g.position.x=-.95+Math.sin(t*3)*.14*dz;
 gp.face(blink(t,[1,3.2,15]),dz?Math.cos(t*7)*.6:0,dz?Math.sin(t*7)*.6:0,dz*.3);
 ring.rotation.z=R*.9;mk.position.set(1.05,0,0);mk.position.applyAxisAngle(V(0,0,1),0);flu.rotation.z=0;
 const ba=B*.9;bl.position.set(.25+Math.cos(ba)*1.05,4.7+Math.sin(ba)*1.05,.05);
 const hp=hand(gp,0,[0,0,0]);const hd=gp.head.getWorldPosition(V(0,.5,0));stars.forEach((s,i)=>{s.visible=dz>.05;const q=t*6+i*1.256;s.position.set(hd.x+Math.cos(q)*.7,hd.y+.55+Math.sin(q*2)*.05,hd.z+Math.sin(q)*.7);s.scale.setScalar(.12*(1+.3*Math.sin(t*9+i)))});
 const sh=t<b(0)?0:0;
 cam(S,[[b(0)+.1,[0,3.6,11.5],[.05,3.4,0],[.1,3.4,9.6],[.05,3.5,0],32],
  [b(1)+.15,[.5,4.6,7.4],[.25,4.6,0],[.4,4.6,6.6],[.25,4.6,0],32],
  [b(2)+.15,[0,3.0,11.5],[.05,3.1,.2],[0,3.2,10.5],[.05,3.1,.2],33],
  [b(3)+.15,[.4,4.5,7.2],[.25,4.5,0],[.4,4.5,6.4],[.25,4.5,0],32],
  [b(4)+.15,[-.4,2.2,6.2],[-.95,2.1,.6],[-.6,2.2,5.4],[-.95,2.1,.6],34],
  [99,[0,3.2,11.5],[.05,3.2,.2],[0,3.2,10.8],[.05,3.2,.2],33]],t);
 return S.out(x=>{Q.drawCap(x,C,t,{hot:/^(dizzy|spin|fluid|ear|ears|swirling|stop|eyes|brain)/i,y:1560});
  const P=(txt,t0,t1,X,Y,o)=>lab(x,txt,X,Y,Math.min(ss(t0,t0+.3,t),1-ss(t1-.3,t1,t))*1,o);
  P('INNER EAR FLUID',a(1)+.3,b(1)+.3,540,440,{bg:'#2a1530',fg:'#7fd8ff',size:58});P('SPIN!',s0,s1,300,820,{fg:'#ffc531',size:70});P('STOP!',s1,s1+1.1,300,820,{bg:'#f0506e',fg:'#fff',size:70});P('FLUID STILL SWIRLING',a(3)+1.2,b(3)+.5,540,440,{fg:'#ffe27a',size:54});
  P('EYES: STILL',a(4)+.3,b(4),310,260,{fg:'#9be7a8',size:50});P('EARS: SPINNING!',a(4)+1.6,b(4),770,260,{fg:'#ff9f9f',size:50});
  P('visual metaphor: the loop is a giant ear canal',.2,2.6,540,1700,{bg:'rgba(42,21,48,.7)',fg:'#fff',size:34});})};
