import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,stars,hill,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,SC,sit,dkCap,V} from './base.js';
let S,D,C,fa,so,acts,snow,sunG,tele,fire,R0=rng(9);const B=()=>D.bar;
window.load=async()=>{D=await J('dkd2.json');S=Q.stage({sh:9,ki:1.2,env:.35,key:'#bcd0ff',kp:[-5,8,6],rim:'#8fa3ff',ri:1.0});const sc=S.sc;sc.background=new THREE.Color('#162055');sc.fog=new THREE.Fog('#1c2a68',14,50);
 plane(sc,'#dfe9ff',100,100,0);stars(sc,140,6);
 for(const [x,z,s,c] of [[-10,-24,9,'#c8d6f5'],[8,-26,11,'#d6e0f8'],[0,-32,14,'#b9c9ee'],[-18,-30,10,'#d0dcf6'],[18,-30,9,'#c3d1f2']]){const m=M(new THREE.ConeGeometry(s,s*1.5,6),mat(c,.9),[x,s*.7,z]);sc.add(m);sc.add(M(new THREE.ConeGeometry(s*.34,s*.5,6),mat('#ffffff',.9),[x,s*1.28,z]))}
 for(let i=0;i<26;i++){const g=G();for(let k=0;k<3;k++){g.add(M(new THREE.ConeGeometry(.9-k*.2,1.3,8),mat('#2f5f4a',.9),[0,1+k*.8,0]));g.add(M(new THREE.ConeGeometry(.55-k*.14,.5,8),mat('#f6fbff',.9),[0,1.35+k*.8,0]))}g.add(cyl(sc,'#5a3a2a',.12,.14,.8,[0,.4,0]));const x=(R0()-.5)*28,z=-4-R0()*16;if(Math.abs(x)<3&&z>-12)continue;at(g,x,0,z);g.scale.setScalar(.8+R0()*.8);sc.add(g)}
 // hut with glowing window, rock, path of light, campfire
 box(sc,'#7a4f33',[3.2,2.2,2.4],[-5.2,1.1,-1.6]);sc.add(M(new THREE.ConeGeometry(2.7,1.4,4),mat('#f4f8ff',.9),[-5.2,2.9,-1.6],null,[0,PI/4,0]));const wnd=box(sc,'#ffcc66',[.8,.8,.06],[-4.2,1.3,-.38]);wnd.material=new THREE.MeshBasicMaterial({color:'#ffd27a'});glow(sc,'#ffc24a',4,[-4.2,1.3,-.2],.8);
 const rock=ball(mat('#8a93a8',.9),[1.0,.4,.5],[1.1,.6,.9]);sc.add(rock);
 fire=new THREE.PointLight('#ff9d3a',7,9,1.6);fire.position.set(-2.2,.9,1.2);sc.add(fire);for(let i=0;i<4;i++)sc.add(cap(mat('#5a3a2a'),.07,.7,[-2.2+(i-1.5)*.1,.25,1.2+(i%2)*.1],[PI/2.5,i,0]));glow(sc,'#ff9d3a',2.0,[-2.2,.8,1.2],.9);
 const path=new THREE.CatmullRomCurve3([V(-.5,.03,-30),V(3,.03,-20),V(-1,.03,-12),V(2.5,.03,-5),V(-1.2,.03,2)]);const pm=M(new THREE.TubeGeometry(path,60,.7,6),mat('#c5d3f0',.8));pm.scale.y=.03;sc.add(pm);window.__path=path;
 sunG=glow(sc,'#ffb066',26,[0,2.2,-33],0);
 const sn_=[];for(let i=0;i<260;i++)sn_.push([(R0()-.5)*22,R0()*10,-8+R0()*18,.4+R0()*.7,R0()*6]);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(new Float32Array(260*3),3));snow=new THREE.Points(g,new THREE.PointsMaterial({color:'#fff',size:.09,transparent:true,opacity:.9,fog:false}));snow.userData.d=sn_;sc.add(snow);
 so=make('scientist',0);fa=make('guitarist',0);sc.add(so.g,fa.g);
 // telescope on the rock
 tele=G(cap(mat('#c9862b',.4,{metalness:.5}),.1,1.1,[0,0,0],[0,0,PI/2]),cap(mat('#2a3a8a',.4),.14,.5,[-.35,0,0],[0,0,PI/2]),cap(mat('#5a3a2a'),.03,1.0,[0,-.5,0]));sc.add(tele);
 const b=B();acts=[actor(so,D,null,{pos:[[0,.2,1.4]],y:[[0,.55]],ry:[[0,.5],[3*b,.1],[4.6*b,.5]],mood:[[0,'sad'],[2*b,'worried'],[4*b,'shocked'],[4.5*b,'laughing']],look:[[0,.4,.1],[3.4*b,.6,.1]],h:[[0,0,.3,0],[3.4*b,-.1,.5,0]]}),
  actor(fa,D,null,{pos:[[0,-9,-20],[3*b,-.5,-12],[4.2*b,.9,-3],[5.4*b,-.35,1.2]],ry:[[0,0]],y:[[0,0]],mood:[[0,'worried'],[4*b,'happy'],[5.4*b,'laughing']],look:[[0,0,0]]})];
};
window.frame=t=>{const b=B();acts.forEach(f=>f(t));const tot=D.total;
 const dawn=ss(3.2*b,5.4*b,t);const c=new THREE.Color('#162055').lerp(new THREE.Color('#ffa070'),dawn);S.sc.background=c;S.sc.fog.color.copy(c.clone().lerp(new THREE.Color('#9fb4e8'),.3));sunG.material.opacity=.95*dawn;S.sc.environmentIntensity=.35+.3*dawn;fire.intensity=7*(1-dawn*.4)+Math.sin(t*20)*.6;
 const run=ss(4.9*b,5.6*b,t);so.g.position.x=lerp(.2,.95,run);so.g.position.z=lerp(1.4,1.35,run);
 const hp=hand(so,1,[0,-.2,.2]);tele.position.set(.55,1.35,1.55);tele.scale.setScalar(.6);tele.rotation.set(0,.5-ss(0,3.4*b,t)*.2,0.15+ss(0,3*b,t)*.1);tele.visible=t<4.6*b;
 so.A[1].pose(.5,.9,1.3,0);so.A[0].pose(.5,.9,1.2,0);if(t>4.6*b){so.A[0].pose(.6,1.0,1.2,0);so.A[1].pose(.6,1.0,1.2,0)}
 fa.A[1].pose(.3,.6,1.4,0);fa.A[0].pose(.2,.6,1.4,0);if(t>5.2*b){fa.A[0].pose(.6,1.0,1.2,0);fa.A[1].pose(.6,1.0,1.2,0)}
 const P=snow.geometry.attributes.position;snow.userData.d.forEach((q,i)=>{P.setXYZ(i,q[0]+Math.sin(t*.6+q[4])*.4,((q[1]-t*q[3])%10+10)%10,q[2])});P.needsUpdate=true;snow.material.opacity=.9*(1-dawn*.6);
 cam(S,[[1.3*b,[-1.0,2.4,10.8],[-.2,1.8,.6],[.2,2.2,9.4],[.2,1.8,.6],32],
  [3*b,[2.8,2.2,9.0],[.5,1.9,1.3],[2.2,2.2,8.0],[.5,1.9,1.3],33],
  [4.2*b,[.6,1.6,7.0],[.4,3.0,-12],[.5,1.9,7.0],[.6,2.4,-9],33],
  [5.4*b,[.5,2.2,10.2],[.4,1.9,.5],[.4,2.2,9.2],[.4,1.9,1.0],33],
  [99,[.3,2.3,9.4],[.3,2.0,1.0],[.3,2.5,10.4],[.3,2.1,1.0],32]],t);
 return S.out(x=>dkCap(x,t,D,{title:'پہاڑ کا انتظار',tr:'Pahaad Ka Intezaar'}))};
