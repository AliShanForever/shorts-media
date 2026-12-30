import * as THREE from 'three';import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const W=1080,H=1920,PI=Math.PI,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{const k=clamp((x-a)/(b-a));return k*k*k*(k*(k*6-15)+10)},out=k=>1-Math.pow(1-clamp(k),4);
let D,T,R,sc,cam,key,rim,fill,cv,x,rc,rx,floor,root,tea,duo,ring,pil,A,B,cardA,cardB,big=[],you,past,golds=[],steps=[],steam=[],grain,C,steamTex;
const phys=(c,r,o={})=>new THREE.MeshPhysicalMaterial({color:c,roughness:r,...o});
const mesh=(g,m)=>{const o=new THREE.Mesh(g,m);o.castShadow=o.receiveShadow=true;return o};
const lat=(p,m,smooth=true)=>mesh(new THREE.LatheGeometry(smooth?new THREE.CatmullRomCurve3(p.map(a=>new THREE.Vector3(a[0],a[1],0)),false,'centripetal').getPoints(110).map(v=>new THREE.Vector2(Math.max(.0001,v.x),v.y)):p.map(a=>new THREE.Vector2(...a)),112),m);
function cup(m,trim,liq,o={}){const g=new THREE.Group();
 g.add(lat([[.0,.07],[.2,.07],[.24,.075],[.25,.1],[.3,.13],[.42,.27],[.485,.47],[.51,.68],[.515,.7],[.5,.71],[.487,.69],[.462,.47],[.395,.28],[.27,.16],[0,.14]],m));
 const c=new THREE.CatmullRomCurve3([[.47,.58,0],[.6,.62,0],[.74,.56,0],[.74,.4,0],[.6,.28,0],[.42,.26,0]].map(p=>new THREE.Vector3(...p)));g.add(mesh(new THREE.TubeGeometry(c,60,.036,16),m));
 const l=new THREE.Mesh(new THREE.CircleGeometry(.482,96),liq);l.rotation.x=-PI/2;l.position.y=.6;l.receiveShadow=true;g.add(l);
 if(trim){const t=mesh(new THREE.TorusGeometry(.505,.009,12,120),trim);t.rotation.x=PI/2;t.position.y=.706;g.add(t)}
 if(!o.bare){g.add(lat([[0,.03],[.3,.03],[.34,.045],[.6,.075],[.8,.125],[.815,.135],[.8,.145],[.6,.1],[.33,.066],[0,.06]],m));if(trim){const t=mesh(new THREE.TorusGeometry(.81,.008,12,140),trim);t.rotation.x=PI/2;t.position.y=.138;g.add(t)}}
 return g}
function card(price,name,bg,ink,acc){const c=document.createElement('canvas');c.width=900;c.height=640;const q=c.getContext('2d');q.fillStyle=bg;q.fillRect(0,0,900,640);q.strokeStyle=acc;q.lineWidth=5;q.strokeRect(36,36,828,568);q.textAlign='center';q.fillStyle=acc;q.font='600 46px Man';q.letterSpacing='12px';q.fillText(name,456,150);q.letterSpacing='0px';q.fillStyle=ink;q.font='330px Ser';q.fillText(price,450,470);q.font='600 40px Man';q.letterSpacing='10px';q.fillStyle=acc;q.fillText('RUPEES',455,556);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;
 const g=new THREE.Group(),b=mesh(new RoundedBoxGeometry(.92,.655,.022,3,.01),phys(bg,.8)),f=new THREE.Mesh(new THREE.PlaneGeometry(.9,.64),phys('#c4c0ba',.95,{map:t,envMapIntensity:.6}));f.position.z=.0125;f.receiveShadow=true;const p=new THREE.Group();p.add(b,f);p.position.y=1.17;p.rotation.x=-.05;g.add(p);const gm=phys('#e2a740',.25,{metalness:1}),sm=mesh(new THREE.CylinderGeometry(.014,.014,.86,16),gm);sm.position.set(0,.43,-.03);const bs=mesh(new THREE.CylinderGeometry(.16,.17,.025,48),gm);bs.position.set(0,.013,-.03);g.add(sm,bs);return g}
function pillar(m,w){const g=new RoundedBoxGeometry(w,1,w,5,.025);g.translate(0,.5,0);return mesh(g,m)}
window.load=async()=>{D=await fetch('stand_next_to.json').then(r=>r.json());T=D.sents.map(s=>s[1]);
 R=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.setSize(W,H);R.setClearColor(0,0);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.08;
 sc=new THREE.Scene();cam=new THREE.PerspectiveCamera(28,W/H,.05,100);
 const es=new THREE.Scene();es.background=new THREE.Color('#0b0908');const sb=(p,s,c,k)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(...s),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(k),side:2}));m.position.set(...p);m.lookAt(0,0,0);es.add(m)};
 sb([-6,5,3],[3,7],'#ffe2bd',11);sb([6,4,-3],[1.4,8],'#fff0dd',9);sb([0,9,0],[6,3],'#fff0dc',4);sb([3,2,8],[2,2],'#ffd9a8',2);sc.environment=new THREE.PMREMGenerator(R).fromScene(es,.02).texture;
 key=new THREE.SpotLight('#ffe0b5',170,0,.62,.75,2);key.position.set(-4.2,6.6,4.2);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.camera.near=2;key.shadow.camera.far=22;key.shadow.radius=7;key.shadow.normalBias=.02;key.shadow.bias=-.0004;rim=new THREE.DirectionalLight('#ffe6cc',1.1);rim.position.set(4,4,-6);sc.add(key,key.target,rim);
 const ac=document.createElement('canvas');ac.width=ac.height=512;const aq=ac.getContext('2d'),gr=aq.createRadialGradient(256,256,20,256,256,256);gr.addColorStop(0,'#fff');gr.addColorStop(.45,'#bbb');gr.addColorStop(1,'#000');aq.fillStyle=gr;aq.fillRect(0,0,512,512);
 floor=new THREE.Mesh(new THREE.PlaneGeometry(26,26),phys('#1b1512',.55,{transparent:true,opacity:.86,alphaMap:new THREE.CanvasTexture(ac)}));floor.rotation.x=-PI/2;floor.receiveShadow=true;sc.add(floor);
 root=new THREE.Group();sc.add(root);const ivory=phys('#f3ebdd',.22,{clearcoat:1,clearcoatRoughness:.08}),gold=phys('#e2a740',.22,{metalness:1}),roy=phys('#7a1428',.16,{clearcoat:1,clearcoatRoughness:.05}),noir=phys('#17141a',.16,{clearcoat:1,clearcoatRoughness:.05}),chai=phys('#a4602c',.08,{clearcoat:1}),saf=phys('#d9820f',.06,{clearcoat:1,emissive:'#7a3200',emissiveIntensity:.35});
 tea=new THREE.Group();root.add(tea);A=cup(ivory,gold,chai);B=cup(roy,gold,saf);cardA=card('50','TEA','#f4ecdf','#1d1714','#a5762f');cardB=card('200','ROYAL SAFFRON','#3d0b16','#f6d48a','#d3a04a');tea.add(A,B,cardA,cardB);
 ring=new THREE.Group();root.add(ring);ring.mid=cup(ivory,gold,chai,{bare:1});ring.add(ring.mid);for(let i=0;i<6;i++){const c=cup(noir,gold,phys('#2a1c14',.1,{clearcoat:1}),{bare:1});ring.add(c);big.push(c)}
 pil=new THREE.Group();root.add(pil);you=pillar(phys('#f5eee2',.35,{clearcoat:.6}),.62);past=pillar(phys('#6d675f',.6),.62);pil.add(you,past);for(let i=0;i<7;i++){const g=pillar(phys('#e0a23a',.4,{metalness:.75,emissive:'#6a3d08',emissiveIntensity:.55}),.8);pil.add(g);golds.push(g)}for(let i=0;i<11;i++){const s=pillar(phys(new THREE.Color('#6d675f').lerp(new THREE.Color('#f0c678'),(i+1)/11),.45,{clearcoat:.4}),.2);pil.add(s);steps.push(s)}
 const st=document.createElement('canvas');st.width=st.height=128;const sq=st.getContext('2d'),sg=sq.createRadialGradient(64,64,0,64,64,64);sg.addColorStop(0,'rgba(255,240,220,.55)');sg.addColorStop(.5,'rgba(255,240,220,.17)');sg.addColorStop(1,'rgba(255,240,220,0)');sq.fillStyle=sg;sq.fillRect(0,0,128,128);steamTex=new THREE.CanvasTexture(st);for(let i=0;i<44;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:steamTex,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));sc.add(s);steam.push(s)}
 cv=document.createElement('canvas');cv.width=W;cv.height=H;x=cv.getContext('2d');rc=document.createElement('canvas');rc.width=W/4;rc.height=H/4;rx=rc.getContext('2d');
 grain=document.createElement('canvas');grain.width=grain.height=512;const gq=grain.getContext('2d'),id=gq.createImageData(512,512);let s=7;for(let i=0;i<512*512;i++){s=(s*1103515245+12345)&0x7fffffff;const v=(s>>16)&255;id.data.set([v,v,v,255],i*4)}gq.putImageData(id,0,0);
 // calm captions: short phrases
 C=[];let c=null;for(const w of D.words){const L=c?c.w.map(a=>a[0]).join(' ').length+w[0].length:0;if(!c||c.done||L>21){c={t0:w[1],w:[]};C.push(c)}c.w.push(w);c.t1=w[2];c.done=/[.,!?]$/.test(w[0])}C.forEach((k,i)=>k.t1=Math.min(k.t1+.4,C[i+1]?C[i+1].t0:1e9));
};
const HOT=/^(fifty|expensive|watch|two|hundred|bargain|tea|price|comparison|alone|closest|yourself|small|year|ago|climbed|choose)$/;
window.frame=t=>{const on=i=>t>=T[i]-.12,k=(i,d,o=0)=>ss(T[i]+o,T[i]+o+d,t),seg=(a,b)=>clamp((t-a)/(b-a));
 const s1=!on(8),s2=on(8)&&!on(10),s3=on(10);tea.visible=s1;ring.visible=s2;pil.visible=s3;let warm=1,target=[0,.4,0];
 const shot=(p,l,f=28)=>{cam.fov=f;cam.position.set(...p);cam.updateProjectionMatrix();cam.lookAt(...l)};
 key.intensity=170;key.angle=.62;
 if(s1){const duo=k(3,1.5,-.1);A.position.set(lerp(0,-.6,duo),0,lerp(.4,.55,duo));A.rotation.y=-.5;cardA.position.set(lerp(0,-.6,duo),0,lerp(-.6,-.45,duo));cardA.scale.setScalar(1.12);cardA.rotation.y=lerp(0,.1,duo);
  B.visible=cardB.visible=t>T[3]-.2;const e=out((t-T[3]+.1)/1.5);B.position.set(lerp(4.6,.66,e),0,-.62);B.rotation.y=lerp(2.4,-.5,e);const e2=out((t-T[3]-.35)/1.4);cardB.position.set(lerp(5,.66,e2),0,-1.6);cardB.scale.setScalar(1.25);cardB.rotation.y=-.1;
  const cold=k(1,1.2)*(1-k(2,.9));warm=1-cold*.85;key.intensity=170*(1-cold*.6);
  if(!on(1)){const q=seg(0,T[1]);shot([lerp(-1.5,-.45,ss(0,1,q)),lerp(1.35,1.6,q),lerp(5.2,7.0,ss(0,1,q))],[0,lerp(.82,.7,q),-.1])}
  else if(!on(3)){const q=ss(T[1],T[3],t);shot([lerp(.3,.0,q),lerp(1.7,1.9,q),lerp(8.6,11,q)],[0,.6,-.2])}
  else if(!on(4)){const q=ss(T[3]-.1,T[4],t);shot([lerp(0,.5,q),lerp(1.9,2.1,q),lerp(11,10.2,q)],[0,.55,-.3])}
  else if(!on(5)){const q=seg(T[4],T[5]);shot([lerp(-1.5,-1.1,q),1.6,lerp(7.2,6.7,q)],[-.42,.72,-.1])}
  else if(!on(6)){const q=seg(T[5],T[6]);shot([-.6+.2*q,2.75-.15*q,3.1],[-.6,.5,.45])}
  else if(!on(7)){const q=seg(T[6],T[7]);shot([-1.0+.2*q,1.35,3.5-.15*q],[-.6,1.02,-.45])}
  else{const q=ss(T[7]-.1,T[8],t);shot([lerp(.8,.1,q),lerp(1.7,2.2,q),lerp(9.6,11.2,q)],[0,.55,-.3])}}
 if(s2){const q=k(9,1.5,-.2);ring.mid.scale.setScalar(1.25);ring.mid.rotation.y=-.5;big.forEach((c,i)=>{const a=i*PI/3+.52+t*.05,r=lerp(1.75,1.25,q),s=lerp(1.95,.38,q);c.position.set(Math.cos(a)*r*.98,0,Math.sin(a)*r*1.15);c.scale.setScalar(s);c.rotation.y=-a});const z=seg(T[8],T[10]);shot([lerp(-.3,.3,z),7.6-.5*z,5.3-.35*z],[0,.35,.25]);key.angle=.75}
 if(s3){you.position.set(0,0,0);const grow=out((t-T[10])/1.2),tow=k(11,1.5,.0)*(1-k(12,.9,-.45)),yr=k(12,1,.3),clm=k(13,1.5,0);
  you.scale.y=Math.max(.01,lerp(1.15*grow,3.1,clm));you.position.x=lerp(lerp(0,-.3,tow),.98,yr);past.visible=yr>.01;past.position.x=-1.12;past.scale.y=Math.max(.01,yr*.62);
  golds.forEach((g,i)=>{const h=[5.2,6.4,4.6,7.2,5.6,6.0,4.9][i],p=[[.75,-.5],[-1.35,-1.4],[1.75,-1.7],[.1,-2.2],[-2.2,-2.8],[1.0,-3.2],[-.7,-3.6]][i],d=clamp(tow*1.5-i*.07);g.visible=d>.005;g.position.set(p[0],0,p[1]);g.scale.y=Math.max(.01,h*d)});
  steps.forEach((s,i)=>{const d=out((t-T[13]-i*.085)/.6);s.visible=d>.01&&on(13);const u=(i+1)/12;s.position.set(lerp(-.78,.66,(i)/10)+0,0,0);s.scale.set(.66,Math.max(.01,lerp(.62,3.1,u)*d),2.2)});
  key.angle=lerp(.5,.75,Math.max(tow,yr));key.intensity=lerp(150,210,Math.max(tow,yr));target=[0,1,0];
  if(!on(11)){const q=seg(T[10],T[11]);shot([.5-.4*q,1.7,8.2-.7*q],[0,.4,0])}
  else if(t<T[12]-.3){const q=ss(T[11],T[12],t);shot([lerp(.1,-.7,q),lerp(1.7,1.0,q),lerp(7.5,10.6,q)],[lerp(0,.1,q),lerp(.4,1.75,q),-.3],lerp(28,32,q))}
  else{const q=ss(T[12]-.3,T[12]+1.2,t),q2=ss(T[13],T[13]+1.8,t),q3=seg(T[13]+1,D.total);shot([lerp(-.7,-.9,q)+q3*1.2,lerp(1.0,1.5,q)+q2*.55,lerp(10.6,12.2,q)+q2*.6],[0,lerp(1.75,.3,q)+q2*.62,0],lerp(32,30,q))}}
 key.target.position.set(...target);key.target.updateMatrixWorld();
 // steam
 steam.forEach((s,i)=>{const j=i%2,c=s1?(j?B:A):ring.mid,vis=s1?(!j||B.visible):s2&&!j;s.visible=vis;if(!vis)return;const n=i>>1,u=(t*.16+n/22)%1,ph=n*1.7;s.position.set(c.position.x+Math.sin(u*5+ph+t*.35)*.09*(.4+u*1.6)+Math.sin(ph)*.11*(1-u*.5),.66+u*1.25,c.position.z+Math.cos(ph)*.1);const z=.16+u*.42;s.scale.set(z,z*1.5,1);s.material.opacity=.26*Math.sin(Math.pow(u,.7)*PI)});
 // background with soft lights
 x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';const hz=s2?.3:.42,bg=x.createRadialGradient(W*.5,H*hz,60,W*.5,H*hz,H*.72),wm=s3?0:warm;bg.addColorStop(0,s3?'#3b2c22':`rgb(${lerp(34,74,wm)},${lerp(38,45,wm)},${lerp(48,29,wm)})`);bg.addColorStop(.5,s3?'#1d1613':`rgb(${lerp(16,33,wm)},${lerp(18,21,wm)},${lerp(24,15,wm)})`);bg.addColorStop(1,'#0a0807');x.fillStyle=bg;x.fillRect(0,0,W,H);
 if(s1){x.globalCompositeOperation='lighter';const px=cam.position.x*-38;for(let i=0;i<17;i++){const X=((i*263)%1300)-110+px*(1+(i%3)*.4),Y=130+((i*397)%560),r=38+(i*53)%74,a=(.05+.05*((i*7)%5)/5)*warm*(.85+.15*Math.sin(t*.8+i));const g=x.createRadialGradient(X,Y,r*.1,X,Y,r);const c=['255,176,92','255,206,140','255,140,80'][i%3];g.addColorStop(0,`rgba(${c},${a*.8})`);g.addColorStop(.82,`rgba(${c},${a})`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r)}x.globalCompositeOperation='source-over'}
 // glossy table: soft mirrored pass, then the real one
 const sv=steam.map(s=>s.visible);steam.forEach(s=>s.visible=false);floor.visible=false;root.scale.y=-1;R.shadowMap.autoUpdate=false;key.shadow.intensity=0;R.render(sc,cam);rx.clearRect(0,0,W/4,H/4);rx.filter='blur(1.6px)';rx.drawImage(R.domElement,0,0,W/4,H/4);x.globalAlpha=.95;x.imageSmoothingQuality='high';x.drawImage(rc,0,0,W,H);x.globalAlpha=1;
 root.scale.y=1;floor.visible=true;steam.forEach((s,i)=>s.visible=sv[i]);key.shadow.intensity=1;R.shadowMap.needsUpdate=true;R.render(sc,cam);x.drawImage(R.domElement,0,0);
 // bloom
 rx.clearRect(0,0,W/4,H/4);rx.filter='brightness(.75) contrast(2.2) blur(9px)';rx.drawImage(cv,0,0,W/4,H/4);rx.filter='none';x.globalCompositeOperation='screen';x.globalAlpha=.2;x.drawImage(rc,0,0,W,H);x.globalAlpha=1;x.globalCompositeOperation='source-over';
 const label=(p,s,a,c)=>{if(a<=.01)return;const v=new THREE.Vector3(...p).project(cam);x.globalAlpha=a;x.font='800 32px Man';x.letterSpacing='6px';x.textAlign='center';x.shadowColor='rgba(0,0,0,.8)';x.shadowBlur=14;x.fillStyle=c;x.fillText(s,(v.x+1)*W/2+3,(1-v.y)*H/2);x.letterSpacing='0px';x.shadowBlur=0;x.shadowColor='transparent';x.globalAlpha=1};
 if(s3){label([you.position.x,you.scale.y+.16,0],'YOU',k(10,.6,.5)*(1-k(12,.4,-.3)),'#fff4e0');label([you.position.x,you.scale.y+.16,0],'TODAY',k(12,.5,.8),'#ffd98f');label([past.position.x-.2,past.scale.y+.16,0],'A YEAR AGO',k(12,.5,.8),'#c9c1b6')}
 const vg=x.createRadialGradient(W/2,H*.46,H*.3,W/2,H*.46,H*.68);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.62)');x.fillStyle=vg;x.fillRect(0,0,W,H);
 const f=Math.round(t*30);x.globalCompositeOperation='overlay';x.globalAlpha=.055;for(let a=0;a<4;a++)for(let b=0;b<5;b++)x.drawImage(grain,a*512-((f*197)%512),b*512-((f*131)%512));x.globalAlpha=1;x.globalCompositeOperation='source-over';
 // captions
 const cg=x.createLinearGradient(0,1300,0,1610);cg.addColorStop(0,'rgba(8,5,4,0)');cg.addColorStop(.5,'rgba(8,5,4,.5)');cg.addColorStop(1,'rgba(8,5,4,0)');x.fillStyle=cg;x.fillRect(0,1300,W,310);
 const c=C.find(c=>t>=c.t0&&t<c.t1);if(c){const a=ss(c.t0-.02,c.t0+.16,t);x.globalAlpha=a;x.font='800 70px Man';x.textBaseline='middle';x.textAlign='left';const sp=x.measureText(' ').width,ws=c.w.map(w=>x.measureText(w[0]).width),tot=ws.reduce((p,q)=>p+q,0)+sp*(ws.length-1),kk=Math.min(1,900/tot);x.save();x.translate(W/2,1455+(1-a)*14);x.scale(kk,kk);x.shadowColor='rgba(0,0,0,.85)';x.shadowBlur=26;x.shadowOffsetY=3;let X=-tot/2;c.w.forEach((w,i)=>{x.fillStyle=HOT.test(w[0].toLowerCase().replace(/[.,!?]/g,''))?'#ffcf7a':'#ffffff';x.fillText(w[0],X,0);X+=ws[i]+sp});x.restore();x.globalAlpha=1;x.textBaseline='alphabetic'}
 const fd=ss(D.total-.5,D.total-.03,t);if(fd>0){x.globalAlpha=fd;x.fillStyle='#000';x.fillRect(0,0,W,H);x.globalAlpha=1}
 return cv.toDataURL('image/jpeg',.94)};
