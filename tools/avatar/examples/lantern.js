import * as Q from './lib.js';import * as A from './avatars.js';
const {THREE,G,at,ball,cap,M,mat,PI,ss,lerp,clamp,back,rng,env,blink,V}=Q;let S,D,C,y,fr,fe,fe2,brain,cer,dial,ndl,arcs=[],card,room=[],stars=[],puffs;
function feather(col){const g=G(Q.tube(mat('#fff6e0'),[[0,0,0],[.02,.4,0],[-.02,.85,.03]],.013,20)),m=mat(col,.8);for(let i=0;i<13;i++)for(const s of[1,-1]){const u=i/12;g.add(ball(m,[s*(.075*Math.sin((u*.85+.12)*PI)+.01),.27+u*.6,.01],[.095*Math.sin((u*.8+.16)*PI)+.02,.055,.014],[0,0,s*.75]))}return g}
window.load=async()=>{D=await fetch('lantern.json').then(r=>r.json());C=Q.capsFrom(D);S=Q.stage({sh:5,ki:2.5,env:.6,kp:[-4,7,6]});const sc=S.sc;sc.background=new THREE.Color('#f6b98c');
 const wall=mat('#f6b98c',1),fl=mat('#d98a63',1);sc.add(M(new THREE.PlaneGeometry(40,24),wall,[0,8,-3.2]),M(new THREE.PlaneGeometry(40,30),fl,[0,0,5],null,[-PI/2,0,0]));
 sc.add(M(new THREE.CylinderGeometry(2.3,2.3,.05,64),mat('#fff0d6',1),[0,.025,.1]),M(new THREE.CylinderGeometry(1.9,1.9,.06,64),mat('#7d6bd0',1),[0,.03,.1]),M(new THREE.CylinderGeometry(1.5,1.5,.07,64),mat('#fff0d6',1),[0,.035,.1]));
 const win=G(Q.rrect(1.7,2.1,.5,.1,mat('#fff6e6',.6)),at(Q.rrect(1.42,1.82,.42,.1,new THREE.MeshBasicMaterial({color:'#8fd3e6'})),0,0,.05),M(new THREE.BoxGeometry(.07,1.85,.06),mat('#fff6e6'),[0,0,.12]),M(new THREE.BoxGeometry(1.45,.07,.06),mat('#fff6e6'),[0,0,.12]));at(win,-1.75,3.2,-3.1);sc.add(win);
 const lan=G(Q.tube(mat('#5a3a2a'),[[0,2.2,0],[0,1,0],[0,.42,0]],.02,8),M(new THREE.CylinderGeometry(.12,.3,.2,8),mat('#c9862b',.4,{metalness:.4}),[0,.34,0]),M(new THREE.CylinderGeometry(.26,.26,.46,8),new THREE.MeshStandardMaterial({color:'#ffd98a',emissive:'#ffb63d',emissiveIntensity:.9})),M(new THREE.CylinderGeometry(.3,.22,.12,8),mat('#c9862b',.4,{metalness:.4}),[0,-.28,0]));at(lan,1.7,4.05,-1.6);sc.add(lan);room.push(lan);
 y=A.yeti();sc.add(y.g);fr=A.yeti({cols:['#ff8fa8','#f97a97','#ffa5b8'],base:'#ee6f8d',skin:'#ffe3cf',seed:21});sc.add(fr.g);
 fe=feather('#ffcf3f');fe2=feather('#ffcf3f');sc.add(fe,fe2);fe.scale.setScalar(1.15);fe2.scale.setScalar(1.25);
 // brain with the cerebellum at the back, seen from the side
 brain=new THREE.Group();const pk=mat('#ff9fb2',.5);const w=(X,Y,Z)=>1+.035*Math.sin(X*9+Math.sin(Y*7)*1.8)+.04*Math.sin(Y*11+Math.cos(Z*6+X*4)*2);brain.add(Q.shell(pk,[.78,.56,.55],w,150));cer=Q.shell(mat('#ffcf3f',.45,{emissive:'#ff9d00',emissiveIntensity:.2}),[.32,.24,.36],(X,Y)=>1+.045*Math.sin(Y*30),90);at(cer,.56,-.4,0);brain.add(cer,cap(mat('#f28ba0',.5),.11,.34,[.22,-.62,0],[0,0,.25]));at(brain,0,3.62,.1);sc.add(brain);
 for(let i=0;i<4;i++){const b=ball(mat('#fff',.8),[.12+i*.03,2.36+i*.17,.35],.045+i*.028);brain.userData['b'+i]=b;sc.add(b);puffs=(puffs||[]).concat(b)}
 // tickle meter
 dial=new THREE.Group();dial.add(M(new THREE.CylinderGeometry(.92,.92,.12,64),mat('#fff6e6',.5),null,null,[PI/2,0,0]));const cl=['#5bb8e0','#6fcf97','#ffd23f','#ff9f43','#f0506e'];for(let i=0;i<5;i++){const a=PI-(i+.5)*PI/5;dial.add(M(new THREE.TorusGeometry(.66,.1,10,20,PI/5-.05),mat(cl[i],.5),[0,-.12,.08],null,[0,0,a-PI/10+.025]))}
 ndl=at(G(cap(mat('#3a2340',.5),.035,.5,[0,.28,0])),0,-.12,.2);dial.add(ndl,ball(mat('#3a2340',.5),[0,-.12,.2],.09));const cv=document.createElement('canvas');cv.width=512;cv.height=128;const x=cv.getContext('2d');x.font='92px Lilita';x.textAlign='center';x.textBaseline='middle';x.fillStyle='#3a2340';x.fillText('TICKLE',256,68);const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;dial.add(new THREE.Mesh(new THREE.PlaneGeometry(1,.25),new THREE.MeshBasicMaterial({map:tx,transparent:true})));dial.children.at(-1).position.set(0,-.47,.08);at(dial,0,3.62,.1);sc.add(dial);
 const sg=new THREE.Shape();for(let i=0;i<10;i++){const a=i*PI/5+PI/2,r=i%2?.45:1;sg[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}const ge=new THREE.ExtrudeGeometry(sg,{depth:.3,bevelEnabled:true,bevelSize:.1,bevelThickness:.1});for(let i=0;i<14;i++){const m=M(ge,mat(['#ffd23f','#fff6e6','#7d6bd0'][i%3],.5));sc.add(m);stars.push(m)}
};
window.frame=t=>{
 const v=env(D,t),A1=t>=.3&&t<6.3,laugh=ss(10.5,10.72,t),end=ss(13.1,13.5,t),kick=laugh*(1-end*.55);
 // self tickling: careful strokes, no reaction
 const st=Math.sin(t*9)*.16,self=1-ss(8.35,8.7,t);
 y.hips.position.y=y.hipY+Math.sin(t*2.1)*.012+kick*Math.abs(Math.sin(t*17))*.1;y.L.forEach((l,i)=>l.pose(kick*(.25+Math.sin(t*17+i*PI)*.5),kick*.3));
 y.g.rotation.set(-kick*.16,0,Math.sin(t*13)*.09*kick);y.chest.scale.set(1+kick*Math.sin(t*26)*.015,1-kick*Math.sin(t*26)*.02,1);
 y.A[1].pose(.28+self*.12,lerp(.35,.95,self)+st*.3*self,lerp(.35,1.55,self)+st*self,lerp(0,-.85,self));
 y.A[0].pose(lerp(.3,.55,1-self),.2,.4);
 if(kick>0){y.A[1].pose(1.0+Math.sin(t*21)*.35*kick,.5,1.0,.3);y.A[0].pose(.9+Math.sin(t*19+1)*.35*kick,.5,1.0,.3)}
 fe.visible=t<8.75;
 const sus=ss(9.2,9.5,t)*(1-laugh);y.head.rotation.set(lerp(.2,0,ss(1.9,2.2,t))*(t<2.3?1:0)-.16*kick+(t>2.3&&t<6.2?-.2*ss(2.4,2.9,t):0)*(1-ss(6,6.4,t)),(t<1.9?Math.sin(t*1.6)*.12:0)-sus*.55,Math.sin(t*1.3)*.04+(t>6.6&&t<8.7?.14*ss(6.6,7,t):0)+Math.sin(t*15)*.1*kick);
 const op=blink(t,[.9,2.2,4.1,5.8,7.6,9.05]);y.E.forEach((e,i)=>e.set(laugh>.5&&end<.5?.0:(t>6.7&&t<8.7?.55:1)*op,-sus*.5,t>2.4&&t<8.5?.35:-.12*(t<1.9)));y.br.forEach((b,i)=>{b.position.y=.25+sus*.05+kick*.05;b.rotation.z=PI/2+(i?1:-1)*(t<8.7?.18*ss(.6,1,t):0)});
 y.mouth(kick>.2?(.75+.25*Math.sin(t*25)):end>0?.5:0,1.05);
 // friend sneaks in from the left with the feather
 const f=back((t-9.0)/.55)*clamp((t-9)*20);fr.g.visible=t>9;fr.g.position.set(lerp(-4.2,-1.52,clamp(f)),Math.abs(Math.sin(t*9))*.05*(t<9.6?1:.3),.42);fr.g.rotation.y=1.05-end*.55;fr.L.forEach((l,i)=>l.pose(t<9.6?Math.sin(t*14+i*PI)*.4:0,.1));const tk=ss(10.2,10.55,t)*(1-end);
 fr.A[1].pose(.3,1.25*ss(9.8,10.4,t)*(1-end)+Math.sin(t*24)*.2*tk,.35+Math.sin(t*24+1)*.25*tk,.0);fr.A[0].pose(.35,.55,1.1);
 y.g.updateMatrixWorld(true);fr.g.updateMatrixWorld(true);const hw=y.A[1].ha.localToWorld(V(0,-.16,0));fe.position.set(hw.x+.12,hw.y-.1,Math.max(hw.z+.1,.86));fe.rotation.set(.12,0,1.3+Math.sin(t*9)*.24);const h2=fr.A[1].ha.localToWorld(V(0,-.16,0));fe2.visible=t>9;fe2.position.set(h2.x-.05,h2.y,Math.max(h2.z+.12,.98));fe2.rotation.set(0,0,lerp(-.35,-1.25,ss(9.8,10.4,t)*(1-end))+Math.sin(t*24)*.3*tk);fr.E.forEach(e=>e.set(blink(t,[9.7,11.6,13]),end>0?0:.25,0));fr.head.rotation.set(0,0,Math.sin(t*6)*.05);fr.mouth(t>10.4?.55+.2*Math.sin(t*20):0,.9);
 const bi=back((t-2.45)/.4)*clamp((t-2.45)*30)*(1-ss(6.3,6.5,t));brain.visible=bi>.01;brain.scale.setScalar(Math.max(.001,bi));brain.rotation.y=-.25+Math.sin(t*1.4)*.22;brain.position.y=3.62+Math.sin(t*2)*.03;const pu=ss(3.9,4.3,t);cer.material.emissiveIntensity=.15+pu*(.55+.45*Math.sin(t*9));cer.scale.setScalar(1+pu*(.09+.06*Math.sin(t*9)));
 const di=back((t-6.45)/.4)*clamp((t-6.45)*30);dial.visible=di>.01;dial.scale.setScalar(Math.max(.001,di)*(1+.05*kick*Math.sin(t*30)));let lev=lerp(.5,.04,ss(6.85,7.7,t));lev=lerp(lev,1,back((t-10.52)/.35)*clamp((t-10.52)*30));lev=clamp(lev,0,1.03)+Math.sin(t*41)*.018*kick;ndl.rotation.z=lerp(1.35,-1.35,lev);dial.rotation.z=Math.sin(t*37)*.03*kick;
 puffs.forEach((p,i)=>{const s=ss(2.3+i*.05,2.5+i*.05,t)*(1-ss(6.2,6.4,t));p.visible=s>0;p.scale.setScalar((.045+i*.028)*Math.max(.001,s));p.position.set(.1+i*.02,2.3+i*.16,.4)});
 stars.forEach((m,i)=>{const u=((t-10.55)*1.15+i/14)%1,on=t>10.55+i*.02&&end<.9;m.visible=on;const a=i*2.4;m.position.set(Math.cos(a)*(.75+u*1.7),1.3+Math.sin(a)*(.6+u*1.6)+u*.4,.35+Math.sin(a*3)*.3);m.scale.setScalar(.11*Math.sin(u*PI)+.001);m.rotation.z=a+u*3});
 room[0].rotation.z=Math.sin(t*1.2)*.05;
 if(t<2.38){const k=t/2.38;S.shot([.55-.2*k,1.45,5.3-.45*k],[.05,1.35,0],30)}
 else if(t<8.72){const k=ss(2.38,8.7,t);S.shot([.5-.75*k,2.35,8.9-.35*k],[0,2.2,0],30)}
 else if(t<10.45){const k=ss(8.72,10.45,t);S.shot([.0,2.0,9.4-.3*k],[-.32,2.05,.1],30)}
 else{const k=ss(10.45,14.3,t);S.shot([.35*k+Math.sin(t*31)*.02*kick,2.0,9.1-.5*k+Math.sin(t*23)*.02*kick],[-.32,2.05,.1],30)}
 return S.out(x=>{const a=ss(3.85,4.1,t)*(1-ss(6.1,6.3,t));if(a>0){const p=cer.getWorldPosition(V(0,0,0)).project(S.cam),X=(p.x+1)*540,Y=(1-p.y)*960;x.globalAlpha=a;x.strokeStyle='#3a2340';x.lineWidth=6;x.beginPath();x.moveTo(X+10,Y+50);x.lineTo(X+10,Y+118);x.stroke();x.font='50px Lilita';x.textAlign='center';x.textBaseline='middle';const tx=Math.min(X+10,890),w=x.measureText('cerebellum').width+52;x.fillStyle='#3a2340';x.beginPath();x.roundRect(tx-w/2,Y+112,w,82,41);x.fill();x.fillStyle='#ffcf3f';x.fillText('cerebellum',tx,Y+155);x.globalAlpha=1}Q.drawCap(x,C,t,{hot:/^(tickle|brain|predicts|down|else|prediction|full)$/,y:1545})})};
