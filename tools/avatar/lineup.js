import {THREE,stage,G,M,mat,at,PI} from './lib.js';import * as A from './avatars.js';
window.load=async()=>{};
window.frame=t=>{const S=stage({sh:6});S.sc.background=new THREE.Color('#d9c7b0');const f=M(new THREE.PlaneGeometry(60,60),mat('#d9c7b0',1),null,null,[-PI/2,0,0]);S.sc.add(f);
let c;if(t==0||t==4){c=A.sheru();const k=A.chick();at(k.g,1.1,0,.8);const h=A.hen();at(h.g,-1.5,0,.3);S.sc.add(k.g,h.g);c.shades(t?.0:0)}else if(t==1){c=A.yeti();c.mouth(.7)}else if(t==2){c=A.girl();c.cloth(1);c.mouth(0)}else{c=A.girl();c.cloth(1);c.mouth(0);c.E.forEach(e=>e.set(.86));c.g.rotation.y=-.35}
S.sc.add(c.g);if(t==2)(c.g.rotation.y=.4,c.E.forEach(e=>e.set(.86)));c.A[1].pose(.5,.3,1.2,.5);
t==0?S.shot([0,1.9,9.6],[0,1.75,0]):t==4?S.shot([.6,3,3.6],[0,2.9,0]):t==1?S.shot([.6,1.6,6.6],[0,1.25,0]):t==2?S.shot([0,1.7,7.4],[0,1.45,0]):S.shot([.35,2.62,2.5],[0,2.52,0]);return S.out()};
