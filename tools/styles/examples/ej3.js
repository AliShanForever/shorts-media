// Jungle Ka Boss: Gajar Chor Kaun, style 3d-cartoon (Sheru 3D + bhulakkar + munna, carrot garden)
import * as Q from './lib.js';import * as A from './avatars.js';import{make}from'./cast100.js';
const{THREE,G,at,ball,cap,M,mat,PI,ss,lerp,clamp,back,rng,env,blink,V}=Q;let S,D,C,T,E,sh,bh,mu,car,gone=[],prints=[],lens,clouds=[],bushG;
const carrot=()=>{const g=new THREE.Group();const pts=[[.001,-1.55],[.07,-1.5],[.17,-1.1],[.31,-.6],[.44,-.12],[.47,.1],[.4,.27],[.18,.34],[.001,.35]];const c=new THREE.SplineCurve(pts.map(p=>new THREE.Vector2(...p)));const ge=new THREE.LatheGeometry(c.getPoints(60),40);g.add(M(ge,mat('#ff7f1f',.42)));const m1=mat('#4fb548',.6),m2=mat('#79cf5a',.6);for(let i=0;i<7;i++){const a=i*.9,o=.16+(i%3)*.1;g.add(Q.tube(i%2?m1:m2,[[0,.3,0],[Math.cos(a)*o*.6,.62,Math.sin(a)*o*.6],[Math.cos(a)*o*1.7,1.0,Math.sin(a)*o*1.7]],.036,12))}return g};
window.load=async()=>{D=await fetch('ej3.json').then(r=>r.json());C=Q.capsFrom(D);T=D.sents.map(s=>s[1]);E=D.sents.map(s=>s[2]);
 S=Q.stage({sh:7,ki:3,env:.55,kp:[-5,8,6],key:'#ffe2b0',rim:'#ffd0a0',ri:2.2,rp:[6,4,-6]});const sc=S.sc,R=rng(5);const c=document.createElement('canvas');c.width=8;c.height=512;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,512);[[0,'#5cb8ee'],[.5,'#aee0f2'],[.8,'#ffe9c4'],[1,'#ffd9a0']].forEach(a=>g.addColorStop(...a));x.fillStyle=g;x.fillRect(0,0,8,512);const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;sc.background=tx;sc.fog=new THREE.Fog('#ffe3b8',14,42);
 sc.add(M(new THREE.PlaneGeometry(70,50),mat('#7fc04e',.95),[0,0,-2],null,[-PI/2,0,0]));
 const soil=mat('#7a4a2c',1);for(let r=0;r<3;r++)for(let i=0;i<26;i++)sc.add(ball(soil,[-6.4+i*.52+R()*.1,-.06,[.55,-1.0,-2.5][r]+(R()-.5)*.12],[.42,.2+R()*.05,.42]));
 const m1=mat('#4fb548',.6),m2=mat('#79cf5a',.6),or=mat('#ff7f1f',.45);for(let r=1;r<3;r++)for(let i=0;i<9;i++){const X=-5.4+i*1.35+(r%2)*.4,Z=[.55,-1.0,-2.5][r];const q=new THREE.Group();q.add(ball(or,[0,.16,0],[.15,.1,.15]));for(let j=0;j<5;j++){const a=j*1.26;q.add(cap(j%2?m1:m2,.035,.34,[Math.cos(a)*.1,.42,Math.sin(a)*.1],[Math.sin(a)*.4,0,-Math.cos(a)*.4]),ball(j%2?m2:m1,[Math.cos(a)*.19,.64,Math.sin(a)*.19],[.085,.1,.085]))}at(q,X,0,Z);sc.add(q);if(r==1&&[1,2,3,4,6].includes(i))gone.push([q,i])}
 const wd=mat('#fff3df',.8);for(let i=0;i<19;i++){const X=-9+i;sc.add(at(Q.rrect(.34,1.25,.12,.12,wd),X,.62,-4.1))}for(const y of[.45,.92])sc.add(at(Q.rrect(19,.15,.05,.08,wd),0,y,-4.16));
 const h=G(at(Q.rrect(3,2.1,.12,2.2,mat('#ffcf9a',.9)),0,1.05,-1),M(new THREE.ConeGeometry(2.6,1.7,4),mat('#e2574c',.8),[0,2.9,0],null,[0,PI/4,0]),at(Q.rrect(.72,1.25,.3,.1,mat('#7a4a2c',.8)),-.4,.62,1.28));at(h,-6.2,.1,-6.4);h.rotation.y=.35;sc.add(h);
 for(const [a,z,s] of[[5.4,-7,1.2],[8.2,-9,1.5],[-9.8,-9,1.4],[2.4,-11,1.3],[-1.6,-12,1.2]]){const t=Q.tree(mat('#8a5a35',.9),mat(['#5cb34a','#74c552','#4ba04a'][(a*a|0)%3],.9),R,s);at(t,a,.3,z);sc.add(t)}
 for(let i=0;i<5;i++){const c=new THREE.Group(),m=mat('#ffffff',1,{emissive:'#fff2e0',emissiveIntensity:.35,fog:false});for(let j=0;j<6;j++)c.add(ball(m,[(j-2.5)*.75,Math.sin(j*1.9)*.25,0],[.8,.55+.3*Math.sin(j/5*PI),.5]));at(c,-14+i*7.2,8.2+(i%2)*1.5,-22);sc.add(c);clouds.push(c)}
 bushG=G();const bg=[mat('#3f8a3c',.9),mat('#4a9a45',.9),mat('#357a38',.9)];for(let k=0;k<9;k++)bushG.add(ball(bg[k%3],[(k%3-1)*.55,.5+(k>>2)*.4,(k%2)*.3],.62));at(bushG,3.8,0,-1.6);sc.add(bushG);
 for(let i=0;i<9;i++){const p=ball(mat('#4a2c18',1),[0,.015,0],[.13,.012,.09]);const u=i/8;p.position.set(lerp(-1.4,3.1,u),.02,lerp(.9,-.7,u)+(i%2?.12:-.12));p.rotation.y=-.5;sc.add(p);prints.push([p,u])}
 lens=G();lens.add(M(new THREE.TorusGeometry(.2,.035,10,24),mat('#2a2a30',.4)),cap(mat('#6a4a2d',.7),.03,.34,[0,-.38,0]),M(new THREE.CircleGeometry(.19,20),mat('#cfe9f6',.15,{transparent:true,opacity:.55}),[0,0,.005]));sc.add(lens);
 car=carrot();sc.add(car);sh=A.sheru();bh=make('bhulakkar',0);mu=make('munna',0);sc.add(sh.g,bh.g,mu.g);sh.g.scale.setScalar(.9)};
const eSv=t=>env(D,t,'S'),eB=t=>env(D,t,'B'),eM=t=>env(D,t,'M');
window.frame=t=>{const sh_=T.findLastIndex(q=>t>=q-.1),u=t-T[Math.max(sh_,0)];S.x.filter='none';
 // carrots vanish over the first shots
 gone.forEach(([q,i])=>q.visible=!(t>T[0]+.8+i*.35&&t<T[0]+99)&&!(t>T[0]+1));
 const vS=eSv(t),vB=eB(t),vM=eM(t);
 // Bhulakkar
 const bx=lerp(-1.9,.2,ss(T[7]-.3,T[7]+1.2,t));bh.g.position.set(bx,0,1.4);bh.g.rotation.y=sh_>=7?.2:.5;const bsc=sh_<=1;bh.A[0].pose(.2,sh_==1?1.0+Math.sin(t*9)*.1:.2,.3,0);bh.A[1].pose(.2,sh_==0?1.5+Math.sin(t*6)*.12:.2,.4,0);bh.L.forEach(l=>l.pose(0,0));
 bh.ex(sh_<=1?'worried':(sh_>=7?'laughing':'neutral'));bh.face(blink(t,[1.3,5.7,9.8,13]),0,0,vB);bh.sway&&bh.sway(t);bh.head.rotation.set(sh_==0?.2:0,.2,sh_==0?Math.sin(t*5)*.08:0);
 // Sheru walks in at shot 2, follows prints in shot 3, stands at bush in 4
 const w2=ss(T[2]-.2,T[2]+1.5,t),w3=ss(T[3],E[3],t),w4=ss(T[4]-.5,T[4],t);let sx=lerp(-6,-.2,w2),sz=lerp(1.5,.9,w2);if(t>=T[3]){sx=lerp(-.2,1.9,w3);sz=lerp(.9,-.5,w3)}if(t>=T[7]){sx=lerp(1.9,1.4,ss(T[7],T[7]+.8,t));sz=lerp(-.5,.5,ss(T[7],T[7]+.8,t))}
 sh.g.visible=t>T[2]-.3;sh.g.position.set(sx,0,sz);const moving=(w2>0&&w2<1)||(w3>0&&w3<1);sh.g.rotation.y=t<T[3]?lerp(1.2,.35,w2):lerp(.6,1.3,w3);
 if(moving)Q.walk(sh,t*1.9,.5);else{sh.L.forEach(l=>l.pose(0,.02));sh.hips.position.y=sh.hipY}
 const pt=t>=T[4]&&t<T[5]+.3?1:0,kn=sh_>=7?ss(T[7],T[7]+.6,t):0;if(!moving){sh.A[1].pose(.25+pt*.5,.15+pt*1.2,.4,0);sh.A[0].pose(.25,.12,.4,0)}else{sh.A[1].pose(.5,1.1,.5,0);sh.A[0].pose(.2,.2,.4,0)}
 sh.head.rotation.set(sh_==3?.35:(sh_==1?0:-.05),sh_==1?.4:0,0);sh.talk(clamp(vS*1.15));sh.tail.rotation.y=Math.sin(t*2.3)*.35;sh.shades(sh_==3?.9:(sh_==2?.0+Math.max(0,Math.sin((t-T[2])*3))*.5:0));sh.E.forEach(e=>e.set(blink(t,[2,9,14]),0,.1));
 sh.chest.rotation.x=kn*.35+(sh_==3?.28:0);
 const gp=sh.g.position;lens.visible=sh_==3||sh_==2;lens.position.set(gp.x+.55,sh_==3?.7:1.7,gp.z+.45);lens.rotation.y=.5;
 prints.forEach(([p,u])=>p.visible=true);
 // munna emerges
 const e6=ss(T[5]-.1,T[5]+.5,t),m6=ss(T[6],E[6]-.6,t);mu.g.visible=t>T[5]-.1;mu.g.position.set(lerp(3.6,2.7,m6),lerp(-.5,0,e6),lerp(-.9,.9,m6));mu.g.rotation.y=.25;
 mu.ex(sh_==5?'happy':(sh_>=6?'happy':'neutral'));mu.face(blink(t,[T[5]+.5,T[6]+2]),0,0,vM);mu.sway&&mu.sway(t);
 if(m6>0&&m6<1)Q.walk(mu,t*3.2,.4);else mu.L.forEach(l=>l.pose(0,0));mu.A.forEach(a=>a.pose(.5,sh_>=6?1.2:.3,.6,0));
 car.visible=sh_>=6;car.scale.setScalar(.62);car.position.set(mu.g.position.x+.05,.78,mu.g.position.z+.35);car.rotation.set(.2,0,0);
 // shots
 clouds.forEach((c,i)=>c.position.x=-14+i*7.2+t*.18);
 if(sh_<=0)S.shot([lerp(-.3,-.9,u/6),2.5,lerp(10,9,u/6)],[-.8,1.4,0],38);
 else if(sh_==1)S.shot([-1.0,2.4,6.4],[-1.9,2.0,1.4],30);
 else if(sh_==2)S.shot([.2,1.9,9.0],[lerp(-2.6,-.4,w2),1.5,.9],38);
 else if(sh_==3){const k=w3;S.shot([lerp(-1,1.6,k),1.7,8.2],[lerp(.2,2.6,k),1.1,lerp(.9,-.5,k)],38)}
 else if(sh_==4)S.shot([1.2,1.8,8.6],[2.6,1.4,-.4],36);
 else if(sh_==5)S.shot([2.4,1.5,6.0],[3.0,.9,-.8],34);
 else if(sh_==6)S.shot([1.6,1.6,6.6],[2.4,1.0,.6],36);
 else S.shot([lerp(.4,.9,u/4),2.1,lerp(9.2,8.4,u/4)],[1.1,1.4,.4],38);
 return S.out(x=>Q.drawCap(x,C,t,{y:1560,size:96,hot:/^(gajar|gajrein|chor|jasoos|bhooke|khana|jhaadi)\W*$/i}))};
