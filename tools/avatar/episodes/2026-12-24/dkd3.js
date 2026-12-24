import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,stars,hill,tree,flowers,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,SC,sit,dkCap,V} from './base.js';
let S,D,C,cw,dd,acts,steam=[],bows=[],R0=rng(13),puddles=[];const B=()=>D.bar;
window.load=async()=>{D=await J('dkd3.json');S=Q.stage({sh:9,ki:2.6,env:.6,key:'#ffe2b0',kp:[-5,8,6],rim:'#ffd9a0',ri:1.6});const sc=S.sc;sky(sc,'#7fc3e8','#ffe9c8',['#f4e6c8',16,60]);
 plane(sc,'#7fae5a',90,90,0);box(sc,'#b08a5a',[16,.03,5],[0,.02,1.2],null,.4);for(let i=0;i<6;i++){const p=M(new THREE.CircleGeometry(.5+R0()*.5,28),new THREE.MeshStandardMaterial({color:'#b9d4ee',roughness:.05,metalness:.5}),[-5+R0()*10,.05,.5+R0()*3.5],null,[-PI/2,0,0]);sc.add(p);puddles.push(p)}
 hill(sc,'#7fa860',-10,-17,13,5,6);hill(sc,'#9cc27a',11,-19,15,6,6);
 // banyan with hanging roots
 const bt=G(cyl(sc,'#6b4a2e',.7,1.0,4.6,[0,2.3,0]),ball(mat('#3f8a4a',.85),[0,5.4,0],[3.6,1.5,2.8]),ball(mat('#4f9a52',.85),[-2.0,5.0,.3],[2.0,1.1,1.8]),ball(mat('#4f9a52',.85),[2.1,5.0,-.2],[2.0,1.1,1.8]));for(let i=0;i<10;i++)bt.add(cap(mat('#7a5a38'),.04,2+R0()*1.6,[-2.6+i*.58,3.4,.9+R0()*.5]));at(bt,-4.8,0,-5);sc.add(bt);
 // chai stall
 box(sc,'#8a5a34',[3.2,1.1,1.1],[-.6,.55,-1.4]);box(sc,'#e8493e',[3.8,.14,1.6],[-.6,3.3,-1.5]);for(const x of[-2.4,1.2]){cyl(sc,'#5a3a2a',.07,.07,3.3,[x,1.65,-.9]);}for(let i=0;i<8;i++)sc.add(M(new THREE.ConeGeometry(.2,.4,3),mat(['#ffc531','#ff7aa8','#fff'][i%3],.8),[-2.4+i*.55,3.12,-.7],[1,1,.2],[PI,0,0]));
 cyl(sc,'#c9ccd4',.35,.45,.5,[-1.2,1.35,-1.4],null,.3);cyl(sc,'#c9ccd4',.25,.35,.3,[-1.2,1.7,-1.4],null,.3);cyl(sc,'#2a2a30',.05,.05,.5,[-.75,1.75,-1.4],[0,0,PI/2]);
 for(let i=0;i<4;i++){const c=cyl(sc,'#fff6e6',.13,.1,.2,[-.1+i*.3,1.2,-1.1],null,.4)}
 for(let i=0;i<7;i++){const s=glow(sc,'#ffffff',.6,[-1.2,1.9,-1.4],.5);steam.push(s)}
 // daadi's basket of gur on a mat
 cyl(sc,'#c9954a',.7,.8,.35,[2.6,.18,.6]);for(let i=0;i<6;i++)sc.add(ball(mat('#b9741f',.5),[2.6+(i%3-1)*.28,.42,.6+(i<3?-.2:.2)],[.2,.13,.16]));
 flowers(sc,60,-6,6,2.4,5,undefined,R0);
 // rainbow
 const cols=['#ff4a4a','#ff9f43','#ffd23f','#6fcf97','#4cc3ff','#5a6cf0','#a86cf0'];cols.forEach((c,i)=>{const r=M(new THREE.TorusGeometry(6.6-i*.28,.15,8,80,PI),new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:0,fog:false}),[.3,-.5,-10]);sc.add(r);bows.push(r)});
 cw=make('chaiwala',0);dd=make('daadi',0);sc.add(cw.g,dd.g);const b=B();
 acts=[actor(cw,D,'M',{pos:[[0,-.55,-.2]],ry:[[0,.2]],y:[[0,.2]],mood:[[0,'worried'],[1*b,'happy'],[4*b,'laughing']],h:[[0,0,0,0],[1*b,0,.2,.05]],look:[[0,.2,0]]}),
  actor(dd,D,'F',{pos:[[0,5,.6],[.8*b,1.2,.5]],ry:[[0,-.3]],y:[[0,.2]],mood:[[0,'happy'],[3*b,'proud'],[4*b,'laughing']],h:[[0,0,0,0],[2*b,0,-.2,.05]],look:[[0,-.2,0]]})];
};
window.frame=t=>{const b=B();acts.forEach(f=>f(t));const rb=ss(2.8*b,5.2*b,t);bows.forEach((r,i)=>r.material.opacity=.55*rb*ss(0,1,rb*1.5-i*.06));
 const pM=env(D,t,'M'),pF=env(D,t,'F');
 const poss=ss(.9*b,1.3*b,t);cw.A[1].pose(.4+pM*.5,.5+Math.sin(t*3)*.15*(1-poss*0)*0+pM*.3,.9,0);cw.A[0].pose(.2,.2,.4,0);const pour=ss(1.3*b,1.8*b,t)*(1-ss(2*b,2.3*b,t));if(pour>0){cw.A[1].pose(.5,.9+Math.sin(t*5)*.05,1.2,.3)}
 dd.A[0].pose(.5+pF*.5,.6,1.0,0);dd.A[1].pose(.3,.4,.8,0);const give=ss(1.8*b,2.2*b,t)*(1-ss(2.6*b,3*b,t));if(give>0){dd.A[1].pose(.7,1.0,.6,0)}
 const sa=ss(.2*b,.6*b,t);steam.forEach((s,i)=>{const u=((t*.5+i/7)%1);s.position.set(-1.2+Math.sin(t*2+i)*.15,1.9+u*1.6,-1.4+u*.3);s.scale.setScalar(.5+u*.9);s.material.opacity=.5*(1-u)*sa});
 puddles.forEach((p,i)=>p.scale.setScalar(1+Math.sin(t*2+i)*.03));
 cam(S,[[1*b,[.4,2.6,9.0],[.5,2.0,.2],[.4,2.4,7.8],[.3,2.0,.2],32],
  [2*b,[-1.6,2.0,5.8],[-.8,2.0,-.2],[-1.3,2.1,5.0],[-.8,2.0,-.2],33],
  [3*b,[2.6,1.8,6.0],[1.3,1.8,.5],[2.1,1.9,5.2],[1.3,1.8,.5],33],
  [4.2*b,[.3,2.4,8.6],[.3,3.6,-8],[.3,2.4,8.0],[.3,4.2,-9],34],
  [99,[.4,2.4,8.4],[.4,2.2,.1],[.3,2.4,7.6],[.4,2.2,.1],32]],t);
 return S.out(x=>dkCap(x,t,D,{band:'20,30,40',title:'رنگ برسے',tr:'Rainbow Wali Chai'}))};
