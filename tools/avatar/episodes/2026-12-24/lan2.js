import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,hold,SC,studio,lab,proj,V} from './base.js';
let S,D,C,jd,sq,acts,rec,rings=[],sp=[],R0=rng(5);
window.load=async()=>{D=await J('lan2.json');C=Q.capsFrom(D);S=Q.stage({sh:8,ki:2.4,env:.7,key:'#fff3dc',kp:[-5,9,7]});const sc=S.sc;sc.background=new THREE.Color('#ffe4c2');
 studio(sc,'#ffe4c2','#e9b98a','#fff0d6','#e8704a');
 jd=make('jadugar',0);sq=make('gilehri',0);sc.add(jd.g,sq.g);
 rec=G(box(sc,'#2a2a34',[.5,.8,.14],[0,0,0]),ball(mat('#ff3d5a'),[0,.25,.1],.07));sc.remove(rec.children[0]);rec.children[0]=null;
 rec=G();const rb=M(new THREE.BoxGeometry(.5,.8,.14),mat('#2a2a34',.4));rec.add(rb,ball(new THREE.MeshBasicMaterial({color:'#ff3d5a'}),[0,.25,.1],.07),M(new THREE.BoxGeometry(.38,.3,.02),new THREE.MeshBasicMaterial({color:'#5ec8ff'}),[0,-.1,.08]));sc.add(rec);
 for(let i=0;i<5;i++){const r=M(new THREE.TorusGeometry(.5,.05,8,32),new THREE.MeshBasicMaterial({color:'#4cc3ff',transparent:true,opacity:.8,fog:false}));r.rotation.y=PI/2;sc.add(r);rings.push(r)}
 for(let i=0;i<9;i++){const s=ball(new THREE.MeshBasicMaterial({color:'#ff9a3c'}),null,.1);sc.add(s);sp.push(s)}
 const m=sn(D);
 acts=[actor(jd,D,'N',{pos:[[0,-.8,.5]],ry:[[0,.25]],y:[[0,.2]],mood:[[0,'sly'],[m.a(3),'proud'],[m.a(4),'shocked'],[m.a(5),'happy']],h:[[0,0,0,0],[m.a(2),0,.3,0]],
   a0:[[m.a(1),IDLE],[m.a(1)+.3,[1.0,.5,.9,0]],[m.b(1),[1.0,.5,.9,0]],[m.b(1)+.4,IDLE],[m.a(3),[.5,.6,1.4,0]],[m.b(3),[.5,.6,1.4,0]],[m.b(3)+.4,IDLE]],
   a1:[[m.a(1),IDLE],[m.a(1)+.3,[1.1,.4,.7,0]],[m.b(1),[1.1,.4,.7,0]],[m.b(1)+.4,IDLE]]}),
  actor(sq,D,null,{pos:[[0,1.15,.7]],ry:[[0,-.5]],y:[[0,.2]],mood:[[0,'happy'],[m.a(4)+.5,'shocked'],[m.a(5),'laughing']],h:[[0,0,0,0],[m.a(4),0,-.2,.1]],
   a1:[[m.a(0),[.5,.5,1.2,0]],[m.a(4)-.4,[.5,.8,1.4,0]],[m.b(5),[.5,.8,1.4,0]]],a0:[[0,IDLE]]})];
};
window.frame=t=>{const m=sn(D),a=m.a,b=m.b;acts.forEach(f=>f(t));
 const hp=hand(sq,1,[0,-.12,.18]);rec.position.set(hp.x-.1,hp.y+.1,hp.z+.1);rec.rotation.y=-.3;rec.scale.setScalar(.65);
 const mouth=jd.head.getWorldPosition(V(0,-.2,.45));const rec2=rec.position;
 const air=ss(a(2),a(2)+.4,t),bone=ss(a(2)+2.0,a(2)+2.4,t),talk=env(D,t,'N');
 rings.forEach((r,i)=>{const u=((t*.9+i/5)%1);r.visible=air>.05;r.position.set(lerp(mouth.x,rec2.x-.2,u),lerp(mouth.y,rec2.y,u),lerp(mouth.z,rec2.z,u));r.scale.setScalar(.35+u*.9);r.material.opacity=.85*(1-u)*air});
 const hd=jd.head.getWorldPosition(V(0,0,0));sp.forEach((s,i)=>{const u=((t*.6+i/9)%1);s.visible=bone>.05;const ang=lerp(-2.2,.4,u);const rr=.75;s.position.set(hd.x+Math.cos(ang+.6)*rr*(i%2?1:-1)*.9+(i%2?0:0),hd.y-.55+Math.sin(u*PI)*1.25,hd.z+.1);s.scale.setScalar(.065*(.8+.6*Math.sin(u*PI)*bone))});
 cam(S,[[b(0)+.1,[.15,3.5,11.5],[.15,3.3,.4],[.15,3.5,9.8],[.1,3.4,.4],32],
  [b(1)+.15,[.5,3.2,9.6],[.3,3.1,.5],[.4,3.3,8.6],[.3,3.2,.5],32],
  [b(2)+.15,[-1.0,3.0,6.8],[-.8,2.9,.6],[-.9,3.1,5.8],[-.8,2.9,.6],34],
  [b(3)+.15,[-1.5,3.0,6.4],[-.8,2.9,.6],[-1.1,3.1,5.4],[-.8,2.9,.6],34],
  [b(4)+.15,[.6,2.4,6.8],[1.1,2.4,.6],[1.0,2.5,6.0],[1.1,2.4,.6],34],
  [99,[.3,3.4,11],[.2,3.2,.4],[.2,3.4,10],[.2,3.2,.4],32]],t);
 return S.out(x=>{Q.drawCap(x,C,t,{hot:/^(voice|recording|air|bone|skull|deep|thinner|you|talk)/i,y:1560});
  const P=(txt,t0,t1,X,Y,o)=>lab(x,txt,X,Y,Math.min(ss(t0,t0+.3,t),1-ss(t1-.3,t1,t)),o);
  P('SOUND PATH 1: AIR',a(2)+.2,b(2)+.4,540,380,{fg:'#7fd8ff',size:56});P('SOUND PATH 2: BONE',a(2)+2.0,b(3)-.4,540,380,{fg:'#ffb25e',size:56});P('BONE + AIR = DEEP YOU',a(3)+.2,b(3),540,380,{fg:'#ffe27a',size:54});
  P('RECORDER: AIR ONLY',a(4)+.3,b(4)+.4,540,380,{bg:'#f0506e',fg:'#fff',size:54});P('visual metaphor: rings = air, dots = bone',.2,2.6,540,1700,{bg:'rgba(42,21,48,.7)',fg:'#fff',size:34});})};
