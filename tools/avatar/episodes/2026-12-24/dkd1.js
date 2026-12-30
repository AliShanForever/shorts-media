import {K,Q,A,make,key,actor,cam,box,cyl,sph,plane,sky,glow,stars,pill,pop,hand,THREE,PI,G,at,ball,cap,M,mat,ss,lerp,clamp,back,rng,env,blink,hgt,J,sn,IDLE,SC,sit,dkCap,V} from './base.js';
let S,D,C,nn,tb,acts,lotus=[],ff=[],moon,sunG,lanternL,water,R0=rng(6),needle,thread;const B=()=>D.bar;
window.load=async()=>{D=await J('dkd1.json');S=Q.stage({sh:9,ki:1.0,env:.28,key:'#a9b8ff',kp:[-5,8,6],rim:'#6f7cff',ri:1.0});const sc=S.sc;sc.background=new THREE.Color('#10164a');sc.fog=new THREE.Fog('#141b55',14,48);
 water=plane(sc,'#17306e',90,90,0);water.material.metalness=.35;water.material.roughness=.25;
 stars(sc,160,4);moon=ball(new THREE.MeshBasicMaterial({color:'#fff6d0',fog:false}),[3,11,-24],2.6);sc.add(moon);glow(sc,'#fff1b0',16,[3,11,-23.8],.7);glow(sc,'#fff1b0',5,[3,.1,-14],.5).scale.set(1.5,9,1);
 sunG=glow(sc,'#ffb066',20,[-4,3,-26],0);
 for(let i=0;i<9;i++){const g=G();for(let k=0;k<8;k++){const a=k*PI/4;g.add(ball(mat('#ff8fb8',.5,{emissive:'#ff5f98',emissiveIntensity:.35}),[Math.cos(a)*.22,.08,Math.sin(a)*.22],[.17,.07,.1],[0,-a,.4]))}g.add(ball(mat('#ffd23f',.5,{emissive:'#ffb000',emissiveIntensity:.5}),[0,.12,0],.1));g.add(M(new THREE.CylinderGeometry(.5,.5,.015,18),mat('#3f8f56',.7),[0,.0,0]));at(g,-5+R0()*10,.02,-3-R0()*9+(i<3?9:0));if(Math.abs(g.position.x)<2&&g.position.z>0)g.position.x+=4*(g.position.x<0?-1:1);sc.add(g);lotus.push(g)}
 // boat
 box(sc,'#8a5a34',[4.0,.28,1.8],[0,.22,0],null,.8);box(sc,'#a56a3a',[4.0,.4,.12],[0,.5,.9]);box(sc,'#a56a3a',[4.0,.4,.12],[0,.5,-.9]);for(const s of[-1,1]){M(new THREE.ConeGeometry(.9,.9,4),mat('#a56a3a',.8),[s*2.35,.5,0],[1,.5,1],[0,PI/4,s*PI/2]);const c=M(new THREE.ConeGeometry(.9,.9,4),mat('#a56a3a',.8),[s*2.3,.55,0],[1,.55,.9],[0,PI/4,-s*PI/2]);sc.add(c)}
 box(sc,'#e8493e',[1.6,.18,1.2],[1.0,.45,.1]);box(sc,'#ffc531',[1.2,.18,1.0],[-1.0,.45,.1]);
 // canopy poles + lantern
 for(const x of[-1.7,1.7])cyl(sc,'#5a3a2a',.05,.05,2.6,[x,1.6,-.85]);lanternL=new THREE.PointLight('#ffc24a',6,9,1.6);lanternL.position.set(1.5,2.3,.6);sc.add(lanternL);box(sc,'#ffd98a',[.3,.4,.3],[1.5,2.3,.6]).material=new THREE.MeshBasicMaterial({color:'#ffd98a'});glow(sc,'#ffc24a',2.6,[1.5,2.3,.6],.9);cap(mat('#5a3a2a'),.02,.8,[1.5,2.9,.6]);
 nn=make('darzi',0);tb=make('bhaluguriya',0);sc.add(nn.g,tb.g);
 needle=ball(new THREE.MeshBasicMaterial({color:'#fff6c0'}),null,.05);sc.add(needle);glow(sc,'#fff1b0',.9,[0,0,0],0);thread=needle;
 for(let i=0;i<60;i++){const s=glow(sc,i%3?'#ffe27a':'#d8f06a',.28+R0()*.2,[(R0()-.5)*16,.4+R0()*3,-9+R0()*13],.0);ff.push([s,R0()*6.28,(R0()-.5)*16,.4+R0()*3,-9+R0()*13])}
 const b=B();acts=[actor(nn,D,null,{pos:[[0,-1.1,.1]],y:[[0,.5]],ry:[[0,.25]],mood:[[0,'happy'],[2.5*b,'proud'],[4.5*b,'happy']],h:[[0,.15,.1,0],[3*b,.2,-.3,.05]],look:[[0,.2,-.2],[3*b,.4,-.3]]}),
  actor(tb,D,null,{pos:[[0,1.0,.15]],y:[[0,.45]],ry:[[0,-.25]],mood:[[0,'happy'],[2*b,'shy'],[3*b,'sleepy'],[4*b,'sleepy']],h:[[0,0,0,0],[3*b,.25,0,.15],[4.2*b,.4,0,.25]]})];
};
window.frame=t=>{const b=B();acts.forEach(f=>f(t));const tot=D.total;
 sit(nn,.62,1.45,.3);sit(tb,.5,1.4,.25);const st=Math.sin(t*3.2)*.5;
 nn.A[1].pose(.5,.9+st*.15,1.2,.3);nn.A[0].pose(.4,.7-st*.2,1.1,-.2);tb.A[0].pose(.3,.5,.9,0);tb.A[1].pose(.3,.5,.9,0);
 const hp=hand(nn,1,[0,-.2,.1]);needle.position.set(hp.x+.1,hp.y+Math.sin(t*3.2)*.12,hp.z+.2);
 const slp=ss(3*b,4.2*b,t);tb.face(blink(t,[1.5])*(1-slp*.92),0,-.1*slp,0);
 lotus.forEach((l,i)=>{l.position.y=.02+Math.sin(t*1.2+i)*.03;l.rotation.y=t*.1+i});
 const dawn=ss(5.2*b,6.6*b,t);sc_bg(dawn);S.sc.environmentIntensity=.28+.25*dawn;
 const bobY=Math.sin(t*1.1)*.04;S.sc.children.forEach(o=>{});
 ff.forEach(([s,ph,x0,y0,z0],i)=>{s.position.set(x0+Math.sin(t*.5+ph)*.5,y0+Math.sin(t*.8+ph)*.3,z0+Math.cos(t*.4+ph)*.4);s.material.opacity=(.1+.9*Math.max(0,Math.sin(t*1.6+ph*3)))*ss(.5*b,2*b,t)*(1-dawn*.7)});
 moon.position.y=11-dawn*3;
 const k=t/tot;
 cam(S,[[1*b+b,[-.8,2.4,9.5],[0,1.6,0],[.2,2.2,8.2],[.1,1.6,0],32],
  [3.3*b,[-1.4,2.0,5.8],[-1.1,1.9,.1],[-.9,1.9,5.0],[-.5,1.8,.1],33],
  [5*b,[1.2,1.5,6.0],[.7,1.1,.1],[.9,1.4,5.0],[.7,1.1,.1],34],
  [6.3*b,[.4,2.6,10.5],[.2,2.2,-1],[.2,3.0,12],[.2,3.0,-3],32],
  [99,[0,3.0,12],[0,3.0,-3],[0,3.4,13],[0,3.8,-4],32]],t);
 return S.out(x=>dkCap(x,t,D,{title:'چاند کی کشتی',tr:'Chaand Ki Kashti'}))};
function sc_bg(d){const c=new THREE.Color('#10164a').lerp(new THREE.Color('#f59a78'),d);S.sc.background=c;S.sc.fog.color.copy(c.clone().lerp(new THREE.Color('#141b55'),.4));sunG.material.opacity=.9*d}
