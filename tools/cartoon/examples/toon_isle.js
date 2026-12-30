// Island pattern (Second Look Daily: people:false; Lantern Tales may show the little people). One world, one clock, the camera moves.
import*as K from'./islekit.js';import{capsFrom,drawCap}from'./lib.js';const{sm,cl,mix}=K;let D,C,Q;const way=K.course(K.HOME);
window.load=async()=>{D=await fetch('toon_isle.json').then(r=>r.json());C=capsFrom(D);Q=D.sents.map(s=>s[1])};
window.frame=t=>{if(t>90)t=Q[3]+1.2;const k=Math.max(0,Q.findLastIndex(q=>t>=q-.2)),u=t-Q[k],E=D.total;
 const night=sm(t,Q[1],Q[2]+.8),on0=Q[2]+1.35,lamp=t<on0?0:t<on0+.1?1:t<on0+.2?.2:sm(t,on0+.2,on0+.5),turn=Q[3]+1.2;
 const b=way(mix(0,.42,cl(t/turn))+.58*(t<turn?0:1-Math.pow(1-cl((t-turn)/(Q[5]-turn+.4)),1.9)));b.lost=1-sm(t,turn-.3,turn+.6);
 const lock=sm(t,Q[3]+.2,Q[3]+1.1),a0=Math.atan2(b.x+1.2,b.z+1),r=Math.hypot(b.x+1.2,b.z+1),a=a0+(1-lock)*(2.4-(t-on0)*1.3),beamAt=[-1.2+Math.sin(a)*r,-1+Math.cos(a)*r];
 const cams=[{ang:.3+t*.02,dist:25.5,h:8.4,look:[.7,3.1,0]},{ang:.12+u*.03,dist:13.5,h:5.2,look:[-1,3.7,-1]},{ang:.5-u*.03,dist:11.5-u*.3,h:5.6,look:[-1.1,4.3,-1]},{ang:.42+u*.03,dist:25-u*.5,h:8.2,look:[.9,2.9,.8]},{ang:.7+u*.02,dist:15-u*.25,h:5.4,look:[2,1.5,2.2]},{ang:.62-u*.02,dist:21.5+u*.7,h:7.4,look:[1.1,3.1,.6]}];
 const x=K.scene(t,{night,lamp,beamAt:lamp>0?beamAt:null,beam:mix(1,.6,sm(t,Q[5],Q[5]+1)),boat:b,windows:[0,1,2].map(i=>sm(t,Q[4]+.5+i*.45,Q[4]+.8+i*.45)),dock:sm(t,Q[4],Q[4]+.3),people:false,cam:cams[k],moon:k==1||k==2||k==4?0:sm(t,Q[2],Q[3]+1)});
 drawCap(x,C,t,{y:1500,size:94,hot:/^(lighthouse|chases|dark|on|lost|save|everyone|light)$/});return x.c.toDataURL('image/jpeg',.94)};
