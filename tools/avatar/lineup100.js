// node r.js lineup100 still 0..9   10 avatars a page; t+100 = remix 1, t+200 = remix 2
import {THREE,stage,M,mat,PI} from './lib.js';import {make} from './cast100.js';import {MORE} from './cast100.data.js';
window.load=async()=>{};
window.frame=t=>{const S=stage({sh:7});S.sc.background=new THREE.Color('#e9dcc8');S.sc.add(M(new THREE.PlaneGeometry(90,60),mat('#e9dcc8',1),null,null,[-PI/2,0,0]));const n=Object.keys(MORE),r=Math.floor(t/100),L=n.slice((t%100)*10,(t%100)*10+10);S.rend.setSize(1080,1920);
 const C=L.map((k,i)=>{let c;try{c=make(k,r)}catch(e){throw Error(k+': '+e.message)}const X=(i%3-1)*1.75,row=Math.floor(i/3);c.g.position.set(i==9?0:X,row*4.3,0);c.A[1].pose(.5,.4,1.5,.7);c.A[0].pose(.18,.05,.3);c.sway(.6);S.sc.add(c.g);if(row)S.sc.add(M(new THREE.BoxGeometry(1.6,.06,1.1),mat('#cdb898',1),[i==9?0:X,row*4.3-.03,0]));return c});
 S.shot([0,8.8,40],[0,8.35,0],25.2);return S.out(x=>{x.font='34px Lilita';x.textAlign='center';x.fillStyle='#3a2340';C.forEach((c,i)=>{const p=new THREE.Vector3(c.g.position.x,c.g.position.y-.16,.6).project(S.cam);x.fillText(L[i]+(r?' '+r:''),(p.x+1)*540,(1-p.y)*960+16)})})};
