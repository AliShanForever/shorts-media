// stills: node r.js lineup still 0..   t = page of avatars (6 a page), t+100 = remix 1, t+200 = remix 2, 900 = expressions
import {THREE,stage,M,mat,PI,at} from './lib.js';import {make,CAST,EXPRESSIONS} from './cast.js';
window.load=async()=>{};
window.frame=t=>{const S=stage({sh:5});S.sc.background=new THREE.Color('#e9dcc8');S.sc.add(M(new THREE.PlaneGeometry(60,60),mat('#e9dcc8',1),null,null,[-PI/2,0,0]));
 const n=Object.keys(CAST),x=[];let L;if(t>=900)L=EXPRESSIONS.slice((t-900)*5,(t-900)*5+5).map((e,i)=>{const c=make(['rania','kuku','bilal','laila','zara'][(i+(t-900)*2)%5]);c.ex(e);c.face();return[c,e]});else{const r=Math.floor(t/100);L=n.slice((t%100)*5,(t%100)*5+5).map(k=>[make(k,r),k+(r?' '+r:'')])}
 L.forEach(([c,k],i)=>{const X=i<3?(i-1)*1.55:(i-3.5)*1.8,Z=i<3?0:-.0,Y=i<3?0:3.95;c.g.position.set(X,Y,Z);if(t>=900)c.g.scale.setScalar(1);c.g.rotation.y=-X*.12;c.A[1].pose(.5,.4,1.5,.7);c.A[0].pose(.18,.05,.3);c.sway(0);S.sc.add(c.g);if(Y)S.sc.add(M(new THREE.BoxGeometry(1.4,.06,1),mat('#cdb898',1),[X,Y-.03,0]))});
 S.shot([0,4.0,16.2],[0,3.75,0],31);return S.out(x=>{x.font='34px Lilita';x.textAlign='center';x.fillStyle='#3a2340';L.forEach(([c,k])=>{const p=new THREE.Vector3(c.g.position.x,c.g.position.y-.17,.55).project(S.cam);x.fillText(k,(p.x+1)*540,(1-p.y)*960+14)})})};
