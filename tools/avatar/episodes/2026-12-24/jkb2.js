import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,stars,hill,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,hold,lamp,SC} from './base.js';
let S,D,C,sh,mr,mo,acts,ribs=[],beam,ln,zz=[];const R=rng(8);
window.load=async()=>{D=await J('jkb2.json');C=Q.capsFrom(D);S=Q.stage({sh:8,ki:1.9,env:.5,key:'#9fb6ff',kp:[-5,8,6],rim:'#7a8cff',ri:1.1});const sc=S.sc;
 sky(sc,'#0f1840','#26356e',['#1a2550',10,40]);
 // checker floor, walls, windows with moon beams, pillars
 for(let i=-8;i<8;i++)for(let j=-6;j<5;j++)box(sc,(i+j)%2?'#d7c8a8':'#6b5a46',[1,.08,1],[i+.5,0,j+.5],null,.5);
 box(sc,'#2b3566',[18,9,.3],[0,4.5,-6.3]);box(sc,'#232c58',[.3,9,14],[-9,4.5,0]);box(sc,'#232c58',[.3,9,14],[9,4.5,0]);
 for(const x of[-5,0,5]){box(sc,'#d8c8a0',[2.1,3.5,.2],[x,4.1,-6.1]);box(sc,'#2c4d9a',[1.8,3.2,.2],[x,4.1,-6.0]);const mm=new THREE.Mesh(new THREE.CircleGeometry(.5,32),new THREE.MeshBasicMaterial({color:'#fff6c8'}));mm.position.set(x+.3,4.6,-5.88);sc.add(mm);glow(sc,'#bcd0ff',4,[x+.3,4.6,-5.7],.5)}
 for(const x of[-7,7])for(const z of[-3,1.5]){cyl(sc,'#cdbd9c',.4,.45,6,[x,3,z],null,.6);box(sc,'#b3a384',[1.1,.3,1.1],[x,.15,z]);box(sc,'#b3a384',[1.1,.3,1.1],[x,6,z])}
 box(sc,'#b02f3a',[14,.02,2],[0,.09,3.3],null,.9);
 // display cases
 for(const x of[-5.5,5.5]){box(sc,'#5a3d28',[1.5,1.2,1.2],[x,.6,-4]);const g=box(sc,'#bfe6ff',[1.4,.9,1.1],[x,1.65,-4],null,.1);g.material.transparent=true;g.material.opacity=.3;sph(sc,'#ffd23f',.3,[x,1.5,-4])}
 // dinosaur: spine, ribs, skull, tail, legs
 const bone='#f1e8d0',dn=G();const bm=mat(bone,.7);
 dn.add(cap(bm,.16,4.2,[0,2.3,-2.4],[0,0,PI/2]));
 for(let i=0;i<8;i++){const x=-1.3+i*.34,r=.9-Math.abs(i-3.5)*.07;const t=new THREE.Mesh(new THREE.TorusGeometry(r,.055,8,26,PI*1.2),bm);t.position.set(x,2.3,-2.4);t.rotation.set(0,PI/2,PI*.9);t.castShadow=true;dn.add(t);ribs.push(t)}
 dn.add(ball(bm,[2.7,2.8,-2.4],[.75,.45,.4]),ball(bm,[3.2,2.55,-2.4],[.5,.22,.32]),ball(mat('#222'),[2.85,2.95,-2.18],.1),ball(mat('#222'),[2.85,2.95,-2.62],.1));
 for(let i=0;i<9;i++)dn.add(ball(bm,[-2.2-i*.45,2.2-i*.03,-2.4],.2-i*.014));
 for(const z of[-2.1,-2.7])for(const x of[-.7,1.2]){dn.add(cap(bm,.13,1.4,[x,1.2,z]),cap(bm,.11,.6,[x+.25,.1,z],[0,0,PI/2]))}
 dn.scale.setScalar(1.6);dn.position.z=1.0;sc.add(dn);box(sc,'#7b5a3a',[11,.35,3.6],[0,.18,-2.8],null,.7);for(let i=0;i<7;i++)sph(sc,'#2a2018',.1,[-1.4+i*.17+(i%2)*.08,.4,2.0-i*.55],[.1,.02,.17]);box(sc,'#f2d89a',[2.4,.5,.1],[0,.5,-1.17]);
 // tiny tent made from a hanky + pillow inside the ribcage
 const tent=G(M(new THREE.ConeGeometry(.45,.6,4),mat('#ff9fb8',.9),[0,.3,0],null,[0,PI/4,0]),box(sc,'#ffe27a',[.4,.1,.3],[.0,.4,.35]));tent.visible=true;at(tent,.4,.3,-.1);sc.add(tent);
 ln=new THREE.SpotLight('#fff0b0',0,18,.5,.5,1);sc.add(ln,ln.target);
 sh=A.sheru();mr=make('mor',0);mo=make('chuha',0);for(const c of[sh,mr,mo])sc.add(c.g);const m=sn(D);
 acts=[actor(sh,D,'S',{pos:[[0,-2.4,3.4],[1.4,-.9,2.6],[m.b(2),-.9,2.6],[m.b(2)+1.4,-1.5,.9],[99,-1.5,.9]],ry:[[0,.5],[m.a(0)+1.8,.1],[m.b(2),.1],[m.b(2)+.6,.3]],y:[[0,.16]],h:[[0,0,0,0],[m.a(2),.1,.2,0],[m.a(3),.35,.25,0],[m.a(5),0,.2,0]],
   a1:[[0,[.5,.9,1.1,0]],[m.a(2),[.6,.8,1.0,0]],[m.b(2),[.6,.8,1.0,0]],[m.b(2)+.4,IDLE],[m.a(6),[.4,.8,1.1,0]],[m.b(6),[.4,.8,1.1,0]],[m.b(6)+.5,IDLE]]}),
  actor(mr,D,'M',{pos:[[0,-5,2],[m.a(1)-1.2,-5,2],[m.a(1)+.2,2.0,2.3],[m.a(5),2.0,2.3],[m.b(5)+1,1.4,2.2]],ry:[[0,-.5],[m.a(1)+.2,-.4]],y:[[0,.16]],mood:[[0,'worried'],[m.a(1),'angry'],[m.a(4)+.4,'shocked'],[m.a(5),'shy'],[m.a(5)+1.3,'happy']],look:[[0,-.2,0]],h:[[0,0,0,0],[m.a(1),-.25,-.1,.1],[m.a(5),.1,.1,0]],
   a0:[[m.a(1),IDLE],[m.a(1)+.25,[1.5,.4,.5,0]],[m.b(1),[1.5,.4,.5,0]],[m.b(1)+.4,IDLE],[m.a(5)+.6,[.3,.7,1.0,0]],[m.b(5),[.3,.7,1.0,0]],[m.b(5)+.4,IDLE]],
   a1:[[m.a(1),IDLE],[m.a(1)+.25,[1.5,.4,.5,0]],[m.b(1),[1.5,.4,.5,0]],[m.b(1)+.4,IDLE]]}),
  actor(mo,D,'C',{pos:[[0,.5,-.6]],ry:[[0,0]],y:[[0,.4]],sc:[[0,.62]],mood:[[0,'sleepy'],[m.a(3)+1.2,'shocked'],[m.a(4),'sad'],[m.a(5),'happy']],h:[[0,.2,0,.1]],a0:[[0,[.5,.5,.9,0]]],a1:[[0,[.5,.5,.9,0]]]})];
 beam=M(new THREE.ConeGeometry(1.4,5,20,1,true),new THREE.MeshBasicMaterial({color:'#fff0b0',transparent:true,opacity:.14,side:THREE.DoubleSide,depthWrite:false}),null);sc.add(beam);
};
window.frame=t=>{const m=sn(D),a=m.a,b=m.b;acts.forEach(f=>f(t));
 // torch beam on Sheru's hand, aimed at the footprints then the ribcage
 const hp=hand(sh,1,[0,-.3,.25]);const tgx=lerp(-.2,-.2,1),aim=t<a(3)?[-1.2,0,2.6]:[-.2,.8,-2.4];ln.position.copy(hp);ln.target.position.set(...aim);ln.intensity=80;beam.visible=true;
 const dir=new THREE.Vector3(...aim).sub(hp),L=dir.length();beam.scale.set(.5+L*.12,L/5,.5+L*.12);beam.position.copy(hp).add(dir.clone().multiplyScalar(.5));beam.quaternion.setFromUnitVectors(new THREE.Vector3(0,-1,0),dir.clone().normalize());
 mo.g.visible=t>a(3)+.8||true;ribs.forEach((r,i)=>r.rotation.z=PI*.9+Math.sin(t*1.3+i)*.01);
 sh.shades(0);
 cam(S,[[b(0)+.2,[1.0,2.5,10.5],[-.6,2.2,.5],[.2,2.4,8.6],[-.9,2.2,1.5],32],
  [b(1)+.15,[3.8,2.0,6.5],[2.0,2.1,2.3],[3.2,2.0,5.2],[2.0,2.2,2.3],32],
  [b(2)+.15,[-1.6,2.5,9.6],[-.9,2.0,2.6],[-1.2,2.4,8.6],[-.9,2.0,2.6],32],
  [b(3)+.2,[-1.8,1.6,7.0],[-1.0,1.4,1.2],[-.4,1.4,4.6],[.4,1.0,-.3],36],
  [b(4)+.1,[-.5,1.3,4.2],[.4,1.2,-.5],[-.1,1.3,3.4],[.4,1.1,-.5],36],
  [b(5)+.15,[2.0,1.9,5.6],[1.7,2.1,2.2],[1.6,1.9,4.6],[1.0,2.1,1.6],32],
  [99,[-.2,2.0,6.6],[-.2,1.9,.2],[-.1,2.0,5.4],[-.2,1.9,.2],32]],t);
 return S.out(x=>{Q.drawCap(x,C,t,{hot:/^(chor|haddi|nishaan|batti|andhera|suno|shor|dinosaur|museum)/i,y:1480})})};
