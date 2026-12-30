import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,hold,SC,studio,lab,proj,V} from './base.js';
let S,D,C,ks,gl,acts,hose,drops=[],sparks=[],curve;
window.load=async()=>{D=await J('lan3.json');C=Q.capsFrom(D);S=Q.stage({sh:8,ki:2.5,env:.7,key:'#fff3dc',kp:[-5,9,7]});const sc=S.sc;sc.background=new THREE.Color('#cfeedd');
 studio(sc,'#cfeedd','#8fcf8a','#fff6dc','#e8b63a');
 curve=new THREE.CatmullRomCurve3([V(-2.3,.18,1.4),V(-1.5,.18,.7),V(-.5,.18,.9),V(.5,.18,1.0),V(1.4,.18,1.2),V(2.1,.18,.6)]);
 hose=M(new THREE.TubeGeometry(curve,60,.14,10),mat('#2f9e58',.5));sc.add(hose);cyl(sc,'#c9ccd4',.12,.12,.5,[2.2,.4,.6],null,.3);
 for(let i=0;i<22;i++){const d=ball(new THREE.MeshBasicMaterial({color:'#4cc3ff'}),null,.13);sc.add(d);drops.push(d)}
 for(let i=0;i<14;i++){const s=ball(new THREE.MeshBasicMaterial({color:'#ffd23f'}),null,.07);sc.add(s);sparks.push(s)}
 ks=make('kisaan',0);gl=make('gola',0);sc.add(ks.g,gl.g);const m=sn(D);
 acts=[actor(ks,D,'N',{pos:[[0,-1.1,.2],[m.a(2),-1.1,.2],[m.b(2),-.55,.8]],ry:[[0,.2]],y:[[0,.2]],mood:[[0,'happy'],[m.a(1),'worried'],[m.a(4),'shocked'],[m.a(5),'happy']],h:[[0,0,0,0],[m.a(1),.2,.2,0]],
   a0:[[m.a(1),IDLE],[m.a(1)+.3,[.5,.5,1.2,0]],[m.b(1),[.5,.5,1.2,0]],[m.b(1)+.4,IDLE],[m.a(4)+.8,[1.2,.3,.6,0]],[m.b(4),[1.2,.3,.6,0]],[m.b(4)+.4,IDLE]],a1:[[m.a(4)+.8,IDLE],[m.a(4)+1.1,[1.2,.3,.6,0]],[m.b(4),[1.2,.3,.6,0]],[m.b(4)+.4,IDLE]]}),
  actor(gl,D,null,{pos:[[0,2.6,.5]],ry:[[0,-.5]],y:[[0,.2]],mood:[[0,'happy'],[m.a(3),'sad'],[m.a(4)+.6,'laughing']],a0:[[0,IDLE]],a1:[[0,IDLE]]})];
};
const ph=t=>{let p=0;const st=1/60;const a=sn(window.__D).a;for(let x=0;x<t;x+=st){const blocked=x>a(3)-.2&&x<a(4)+.6;p+=st*(blocked?.02:x>a(2)?.28:.0)}return p};
window.frame=t=>{window.__D=D;const m=sn(D),a=m.a,b=m.b;acts.forEach(f=>f(t));
 const blocked=ss(a(3)-.2,a(3)+.1,t)*(1-ss(a(4)+.5,a(4)+.8,t));const press=ss(b(2)-.5,b(2),t)*(1-ss(a(4)+.4,a(4)+.7,t));
 ks.L[1].pose(0,.02);if(press>.5){ks.g.position.x=-.55}
 const lift=ss(a(4)+.5,a(4)+.9,t)*(1-ss(b(4)+.2,b(4)+.6,t));ks.L[0].pose(.1+lift*.6,.02+lift*1.2);ks.g.position.y=.2;
 const p=ph(t),flowOn=t>a(2);drops.forEach((d,i)=>{const u=(p+i/22)%1;const q=curve.getPoint(u);d.visible=flowOn;d.position.set(q.x,q.y+.16,q.z);d.scale.setScalar(blocked>.5&&q.x>-.4?.0001:.13)});
 // pinch: squash the hose under the boot
 hose.scale.y=1;gl.g.position.x=1.35;gl.g.position.z=.4;
 const burst=ss(a(4)+.55,a(4)+.8,t)*(1-ss(b(4)+.2,b(4)+1.0,t));sparks.forEach((s,i)=>{s.visible=burst>.05;const q=t*7+i*1.7;s.position.set(gl.g.position.x+Math.cos(q)*.7,.8+Math.abs(Math.sin(q*1.3))*1.4*(.5+.5*Math.sin(i)),gl.g.position.z+Math.sin(q)*.5);s.scale.setScalar(.07*(.8+.6*Math.sin(q*2)))});
 gl.g.position.y=.2+Math.abs(Math.sin(t*14))*.35*burst;gl.g.scale.setScalar(.76*(.9+.1*Math.sin(t*20)*burst));
 cam(S,[[b(0)+.1,[.2,3.4,11.5],[.2,2.6,.6],[.2,3.2,9.8],[.2,2.4,.6],32],
  [b(1)+.15,[-1.2,2.4,6.6],[-.8,2.2,.5],[-1.0,2.4,5.6],[-.7,2.0,.5],34],
  [b(2)+.15,[0,2.0,9.2],[-.2,.9,.9],[0,1.8,8.0],[-.2,.9,.9],34],
  [b(3)+.15,[-.3,1.2,5.0],[-.4,.3,.8],[-.2,1.2,4.4],[-.4,.3,.8],36],
  [b(4)+.15,[.5,2.6,8.6],[.5,1.8,.7],[.5,2.6,7.8],[.6,1.8,.7],34],
  [99,[.2,3.2,11],[.2,2.4,.6],[.2,3.0,10],[.2,2.4,.6],32]],t);
 return S.out(x=>{Q.drawCap(x,C,t,{hot:/^(foot|nerve|blood|hose|flow|needles|pins|stand|asleep|minutes)/i,y:1560});
  const P=(txt,t0,t1,X,Y,o)=>lab(x,txt,X,Y,Math.min(ss(t0,t0+.3,t),1-ss(t1-.3,t1,t)),o);
  P('HOSE = NERVE + BLOOD SUPPLY',a(2)+.3,b(2)+.3,540,380,{fg:'#9be7a8',size:50});P('FLOW BLOCKED',a(3)+.1,b(3)+.4,540,380,{bg:'#f0506e',fg:'#fff',size:60});P('PINS AND NEEDLES!',a(4)+.9,b(4)+.4,540,380,{fg:'#ffe27a',size:58});
  P('Educational only, not medical advice.',0,D.total,540,1745,{bg:'rgba(42,21,48,.7)',fg:'#fff',size:34});P('visual metaphor',.2,2.4,540,300,{bg:'rgba(42,21,48,.7)',fg:'#fff',size:34});})};
