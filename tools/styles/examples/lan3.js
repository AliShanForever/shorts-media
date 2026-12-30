// Lantern Tales: Why Does Thunder Come After Lightning? style 3d-cartoon
import * as Q from './lib.js';import{make}from'./cast100.js';import{capsFrom,drawCap,env}from'./lib.js';
const{THREE,G,at,ball,cap,M,mat,PI,ss,lerp,clamp,back,rng,blink,V}=Q;let S,gk,dn,D,C,T,E,bgA,bgB,bolt,ring,rings=[],nums=[],numP,labs={},fl1,house,FL=[],tree0,lite;
const lab=(s,w=4.2)=>{const c=document.createElement('canvas');c.width=1024;c.height=256;const x=c.getContext('2d');x.fillStyle='rgba(255,246,221,.96)';x.beginPath();x.roundRect(10,20,1004,216,60);x.fill();x.lineWidth=12;x.strokeStyle='#2a1a3a';x.stroke();x.fillStyle='#2a1a3a';x.font='120px Lilita';x.textAlign='center';x.textBaseline='middle';x.fillText(s,512,134);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const m=new THREE.Mesh(new THREE.PlaneGeometry(w,w/4),new THREE.MeshBasicMaterial({map:t,transparent:true}));return m};
const sky=(a,b)=>{const c=document.createElement('canvas');c.width=8;c.height=512;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g;x.fillRect(0,0,8,512);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t};
window.load=async()=>{D=await fetch('lan3.json').then(r=>r.json());C=capsFrom(D);T=D.sents.map(s=>s[1]);E=D.sents.map(s=>s[2]);FL=[T[1]-.2,T[3]+.1];
 S=Q.stage({sh:9,ki:1.6,env:.4,kp:[-5,9,7],key:'#c9d6ff',rim:'#9fb4ff',ri:1.2,rp:[5,5,-6],exp:1});const sc=S.sc,R=rng(7);bgA=sky('#2b2a52','#8a86b0');bgB=sky('#e9ecff','#ffffff');sc.background=bgA;sc.fog=new THREE.Fog('#6c6a92',24,70);
 sc.add(M(new THREE.PlaneGeometry(160,120),mat('#4f9a45',.95),[0,0,-20],null,[-PI/2,0,0]));
 for(let i=0;i<16;i++){const g=Q.tree(mat('#6a4a2d',.9),mat(['#3f8a3c','#4a9a45','#357a38'][i%3],.9),R,1+R()*.7);const sd=i%2?1:-1;at(g,sd*((sd<0?12:8.5)+(i>>1)*1.6)+(R()-.5),0,-6-R()*8);if(sd>0&&g.position.x<9.5)g.position.x+=3;sc.add(g)}
 const hl=new THREE.Mesh(new THREE.SphereGeometry(1,24,16),mat('#3c6d3a',.95));hl.scale.set(40,5,12);hl.position.set(-4,-1.2,-34);sc.add(hl);
 tree0=Q.tree(mat('#5a3a22',.9),mat('#2f6e34',.9),R,3.2);at(tree0,-6,3.5,-28);sc.add(tree0);
 bolt=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(-5,30,-28),V(-7,22,-28),V(-5.2,16,-28),V(-6.8,10,-28),V(-6,2,-28)],40),40,.22,6),new THREE.MeshBasicMaterial({color:'#fffbe0'}));sc.add(bolt);
 lite=new THREE.PointLight('#dfe6ff',0,80);lite.position.set(0,12,4);sc.add(lite);
 house=new THREE.Group();house.add(Q.rrect?M(new THREE.BoxGeometry(3,2.2,2.6),mat('#ffcf9a',.9),[0,1.1,0]):G());house.add(M(new THREE.ConeGeometry(2.5,1.5,4),mat('#d4564b',.8),[0,2.95,0],null,[0,PI/4,0]),M(new THREE.BoxGeometry(.8,1.4,.1),mat('#6a4226',.8),[-.5,.7,1.31]),M(new THREE.BoxGeometry(.7,.7,.1),new THREE.MeshStandardMaterial({color:'#ffe9a0',emissive:'#ffd76a',emissiveIntensity:.8}),[.8,1.2,1.31]));at(house,5.2,0,-1.2);house.rotation.y=-.35;sc.add(house);
 for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.RingGeometry(.94,1,64),new THREE.MeshBasicMaterial({color:'#dce8ff',transparent:true,side:THREE.DoubleSide,opacity:0}));m.rotation.x=-PI/2;m.position.set(-6,.06,-28);sc.add(m);rings.push(m)}
 for(let i=1;i<=5;i++){const l=lab(String(i),1.6);l.scale.set(.9,1.7,1);nums.push(l);l.visible=false;sc.add(l)}
 labs.l=lab('LIGHT: instant');labs.s=lab('SOUND: 5 s per mile');labs.f=lab('15 s = 3 miles');labs.d=lab('divide by 5');for(const k in labs){labs[k].visible=false;sc.add(labs[k])}
 gk=make('gainda',0);dn=make('don',0);sc.add(gk.g,dn.g)};
const flash=t=>{let v=0;for(const f of FL){const u=t-f;if(u>=0)v=Math.max(v,Math.exp(-u*5)*(.75+.25*Math.sin(u*70)))}return v};
window.frame=t=>{const sh=T.findLastIndex(q=>t>=q-.1),u=t-T[Math.max(sh,0)],fv=flash(t),eN=env(D,t,'N'),s5=D.sents[5][1],run=ss(s5+.2,s5+2.6,t);
 S.sc.background=fv>.15?bgB:bgA;S.sc.environmentIntensity=.4+fv*1.4;lite.intensity=fv*60;bolt.visible=FL.some(f=>t>=f&&t<f+.22&&((t-f)*30|0)%2==0||t>=f&&t<f+.1);
 rings.forEach((m,i)=>{const f=FL[i%FL.length],r=(t-f)*6;const on=i<2&&t>f&&r<36;m.visible=on;if(on){m.scale.setScalar(Math.max(.1,r));m.material.opacity=.8*(1-r/36)}});
 const boom=FL.some(f=>t>f+4.7&&t<f+5.3),shake=FL.reduce((a,f)=>a+(t>f+4.8&&t<f+5.6?Math.sin(t*90)*.04*(1-(t-f-4.8)/.8):0),0);
 const dx=lerp(1.1,5.0,run),gx=lerp(-1.1,4.2,ss(s5+.4,s5+2.8,t)),walk=run>0&&run<1?1:0;
 dn.g.position.set(dx,0,lerp(.6,-.3,run));gk.g.position.set(gx,0,lerp(.4,-.4,run));dn.g.rotation.y=run>0?lerp(-.35,1.2,run):-.4;gk.g.rotation.y=run>0?lerp(.4,1.2,run):.45;
 if(walk){Q.walk(dn,t*5,.6);Q.walk(gk,t*4.6,.5)}else{dn.L.forEach(l=>l.pose(0,0));gk.L.forEach(l=>l.pose(0,0))}
 const sky_=fv>.3||boom;dn.ex(sky_?'shocked':(sh==5?'happy':'neutral'));gk.ex(boom?'shocked':(sh==3?'worried':'neutral'));
 dn.A[1].pose(sh==1||sh==2?1.2:.2,sh==1?1.6:.3,.4,0);dn.A[0].pose(.2,.2,.3,0);gk.A.forEach(a=>a.pose(.2,boom?1.0:.2,.3,0));
 dn.face(blink(t,[1.2,6.5,11]),0,sh<=1?.3:0,eN*.9);gk.face(blink(t,[2.1,8,14]),0,sh<=1?.3:0,sh==3?.3+.3*Math.sin(t*14):0);dn.sway&&dn.sway(t);gk.sway&&gk.sway(t);
 dn.head.rotation.set(sh<=1?-.18:0,.1,0);gk.head.rotation.set(boom?-.25:0,-.1,0);
 nums.forEach((l,i)=>{const f=FL[1],k=Math.floor(t-f);l.visible=sh==3&&t>f&&k==i;l.position.set(gx,4.0+Math.sin(t*6)*.05,.6);l.rotation.set(0,0,0)});
 labs.l.visible=sh==1;labs.s.visible=sh==2;labs.f.visible=sh==4;labs.d.visible=sh==3&&t>FL[1]+3;
 labs.l.position.set(-.6,5.0,0);labs.s.position.set(0,5.0,0);labs.f.position.set(0,5.0,0);labs.d.position.set(1.0,5.0,0);
 let cp,ct,fov=32;if(sh<=0){cp=[Math.sin(t*.5)*.3,2.2,11.5-u*.1];ct=[0,1.8,0];fov=46}else if(sh==1){const k=ss(.2,1.8,u);cp=[-4,3,6];ct=[lerp(-2,-7,k),lerp(2,5.5,k),lerp(0,-28,k)];fov=lerp(44,22,k)}
 else if(sh==2){cp=[0,2.8,11.5];ct=[0,2.3,-2];fov=46}else if(sh==3){cp=[-.4,2.5,8.5];ct=[-.7,2.6,0];fov=40}else if(sh==4){cp=[0,2.8,11.5];ct=[0,2.3,-2];fov=46}else{cp=[lerp(0,3,run),2.4,11.5];ct=[lerp(0,3.4,run),1.9,0];fov=46}
 if(sh==1){const d=[ct[0]-cp[0],ct[1]-cp[1],ct[2]-cp[2]],L=Math.hypot(...d);labs.l.position.set(cp[0]+d[0]/L*15,cp[1]+d[1]/L*15+3.6,cp[2]+d[2]/L*15)}
 S.shot([cp[0]+shake,cp[1]+shake,cp[2]],ct,fov);return S.out(x=>drawCap(x,C,t,{y:1560,size:96,hot:/^(lightning|thunder|sound|light|five|seconds|mile|indoors|count)\W*$/i}))};
