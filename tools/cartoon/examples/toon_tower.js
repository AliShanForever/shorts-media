// Tumble pattern (Jungle Ka Boss): tower drops in, sways, falls with real physics. Sheru is 'lion' (white suit, black shirt, gold chain, shades).
import*as K from'./tumblekit.js';import{env,capsFrom,drawCap,ss,lerp}from'./lib.js';const{x,GY,cl,sm}=K;let D,C,Q,E,S,bg,land,wob,rel,back;
const WHO=[{k:'elephant'},{k:'hippo'},{k:'lion'},{k:'monkey'},{k:'fox'},{k:'frog'}];
window.load=async()=>{D=await fetch('toon_tower.json').then(r=>r.json());C=capsFrom(D);Q=D.sents.map(s=>s[1]);E=D.sents.map(s=>s[2]);land=Q[3]+1.5;if(land<E[3]+.1)land=E[3]+.1;wob=land+.2;rel=E[4]+.1;back=Q[5]-.3;
 S=K.tower(WHO.map((a,i)=>({...a,t:.05+[0,.35,.7,1.05,1.4,1.75][i]})),{wobble:wob,release:rel,dur:D.total});S.A[2].calm=back-.9;S.A[2].calmX=690;bg=K.jungle()};
// Chotu: flies in, lands on top, flutters up when it falls, comes back to the lion
function chotu(t){const top=S.at(t)[5],a=Q[3]-.5;if(t<a)return null;if(t<land){const u=sm((t-a)/(land-a));return{x:lerp(1180,545,u),y:lerp(300,S.top-18,Math.pow(u,2.2))+Math.sin(t*9)*14*(1-u),air:1,mood:env(D,t,'C')>.2?'open':''}}if(t<rel)return{x:top[0]+4,y:top[1]-74,air:t>wob+.6,mood:t<wob+.4?'happy':''};
 const l=S.at(t)[2],u=sm((t-rel-1)/(back-rel-1)),sx=S.at(rel)[5][0];return{x:lerp(sx,l[0],u)+Math.sin(t*5)*12*(1-u),y:lerp(S.top-90*sm((t-rel)*2),l[3]+4,u),air:u<1,mood:env(D,t,'C')>.2?'open':'happy'}}
window.frame=t=>{if(t>90)t=rel+.45;const l=S.at(t)[2],c=chotu(t),sp=(a,b)=>t>=Q[a]-.1&&t<(b??E[a]+.3);
 let z=1,at=[540,GY],fol=false;if(sp(1,Q[2]-.1)){z=1.75;at=[560,S.A[3].ry-40]}else if(sp(2)){z=1.7;at=[530,S.A[2].ry]}else if(t>rel-.1&&t<back)z=.88;else if(t>=back){fol=true;at=[l[0]-(t<Q[6]-.2?40:0),GY];z=t<Q[6]-.2?1.55:1.85+.04*(t-Q[6])}else if(t>Q[3]-.6)z=.9;else z=1.02+.012*t;
 K.camera(t,z,K.shake(S,t),bg,at,fol);
 K.drawTower(S,t,{mood:(i)=>t<Q[1]-.1?'ok':t<wob?(i==3&&t<E[1]?'worry':'ok'):t<rel-.2?'worry':t<rel+1.4?'shock':i==2&&t>back-.9?(t<Q[6]-.2?'worry':'ok'):'dizzy',look:i=>c&&t<rel?[cl((c.x-540)/400,-.8,.8),-.9]:sp(1)&&i==2?[0,-.8]:[Math.sin(t*1.3+i)*.4,0],talk:i=>i==2?env(D,t,'S'):i==3?env(D,t,'M'):0});
 if(c)K.chick(c.x,c.y,t,c.air,c.mood);K.uncam();if(z<1.3)K.leaves(t);
 drawCap(x,C,t,{y:1560,size:98,hot:/^(tower|uncha|hil|kabhi|girta|nahi|ruko|sorry|halka|bojh|utna)$/i});return x.c.toDataURL('image/jpeg',.94)};
window.sim=()=>({drops:S.lands,hits:S.hits,land,wob,rel,back});
