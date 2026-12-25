// Second Look Daily: Closest to the Sun, Coldest Season, style realistic-space (ray-traced planet in code, faceless)
import{X,W,H,PI,ss,lerp,clamp,back,at,ell,curve,rr,poly,blob,lin,rad}from'./s2.js';import{env,capsFrom,drawCap}from'./lib.js';
const SH=`#version 300 es
precision highp float;out vec4 o;uniform float T;uniform vec3 uRo;uniform vec3 uTa;uniform float uTilt;
float h1(float n){return fract(sin(n*127.1)*43758.5453);}float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.03+7.;a*=.5;}return s;}
const vec3 L=normalize(vec3(-.86,.26,-.44));
float sph(vec3 r,vec3 d,vec3 c,float R){vec3 q=r-c;float b=dot(q,d),k=b*b-dot(q,q)+R*R;if(k<0.)return -1.;float t=-b-sqrt(k);return t>0.?t:-1.;}
float dens(float r){return 0.;if(r<1.24||r>2.27)return 0.;float a=.18*smoothstep(1.24,1.5,r)+.72*smoothstep(1.52,1.56,r);a*=1.-.93*smoothstep(1.945,1.955,r)*(1.-smoothstep(2.02,2.03,r));a*=mix(1.,.68,smoothstep(2.02,2.04,r));a*=1.-.9*smoothstep(2.205,2.208,r)*(1.-smoothstep(2.216,2.219,r));a*=.62+.38*n1(r*62.)+.25*(n1(r*230.)-.5)+.16*(n1(r*800.)-.5);return clamp(a*smoothstep(2.27,2.262,r),0.,1.);}
vec3 stars(vec3 d){vec3 c=vec3(0);for(int k=0;k<3;k++){float s=90.+float(k)*85.;vec3 p=d*s,i=floor(p),f=fract(p)-.5;float h=h3(i+float(k)*31.);if(h>.965){vec3 j=vec3(h3(i+3.),h3(i+5.),h3(i+9.))-.5;float q=length(f-j*.6);c+=mix(vec3(1,.82,.65),vec3(.7,.83,1),h3(i+1.))*exp(-q*q*160.)*pow(h3(i+12.),4.)*2.2;}}float m=fb(d*2.6+3.);c+=vec3(.035,.03,.05)*pow(m,3.)*smoothstep(.5,0.,abs(dot(d,normalize(vec3(.35,.8,.2)))))*2.;return c;}
vec3 render(vec2 uv,vec3 ro,mat3 cm){vec3 rd=normalize(cm*vec3(uv,1.9));vec3 col=stars(rd);
 float sd=max(dot(rd,L),0.);col+=vec3(1.,.95,.85)*(smoothstep(.99985,.99995,sd)*6.+pow(sd,2500.)*1.6+pow(sd,260.)*.22);
 vec3 mc=vec3(1.75,.62,-1.9);float tm=sph(rd,rd,vec3(0),0.);tm=-1.;float tp=sph(ro,rd,vec3(0),1.),tb=1e9;
 if(tm>0.){vec3 p=ro+rd*tm,n=normalize(p-mc);float f=fb(n*7.),cr=fb(n*22.);n=normalize(n+.35*(vec3(n3(n*18.),n3(n*18.+9.),n3(n*18.+4.))-.5));col=vec3(.78,.74,.68)*(.55+.6*f)*(.75+.4*cr)*max(dot(n,L),0.)*1.25+.004;tb=tm;}
 if(tp>0.&&tp<tb){vec3 p=ro+rd*tp,n=p;float cs=cos(uTilt),sn=sin(uTilt);vec3 q=vec3(n.x*cs-n.y*sn,n.x*sn+n.y*cs,n.z);float ang=T*.06;q=vec3(q.x*cos(ang)-q.z*sin(ang),q.y,q.x*sin(ang)+q.z*cos(ang));float lf=fb(q*2.6+4.),land=smoothstep(.52,.56,lf);vec3 oc=mix(vec3(.04,.16,.42),vec3(.08,.32,.62),fb(q*9.));vec3 ld=mix(vec3(.2,.5,.2),vec3(.72,.62,.38),smoothstep(.56,.7,lf));vec3 a=mix(oc,ld,land);float cl=smoothstep(.55,.72,fb(q*4.+vec3(T*.03,0,0)));a=mix(a,vec3(.97),cl*.85);a=mix(a,vec3(.95,.97,1.),smoothstep(.84,.93,abs(q.y)));float nl=dot(n,L),df=smoothstep(-.07,1.,nl)*max(nl+.05,0.);col=a*df*1.5;float sp=pow(max(dot(reflect(rd,n),L),0.),60.)*(1.-land)*(1.-cl);col+=vec3(1.,.95,.85)*sp*.5;float fr=pow(1.-max(dot(n,-rd),0.),3.);col+=vec3(.45,.65,1.)*fr*smoothstep(-.25,.5,nl)*.6;tb=tp;}
 else{float b=dot(ro,rd);float q=length(ro-rd*b);col+=vec3(1.,.8,.5)*exp(-(q-1.)*95.)*.5*smoothstep(-.35,.5,dot(normalize(ro-rd*b),L))*step(1.,q)*(tm>0.?0.:1.);}
 float tr=-ro.y/rd.y;if(tr>0.&&tr<tb){vec3 p=ro+rd*tr;float r=length(p.xz),d=dens(r);if(d>0.){float bb=dot(p,L);float q=length(p-L*bb);float sh=bb<0.?smoothstep(.985,1.02,q):1.;vec3 rc=mix(vec3(.62,.52,.42),vec3(.98,.9,.78),n1(r*21.)*.6+.4*n1(r*110.));float fs=pow(max(dot(rd,L),0.),6.);float lit=(ro.y*L.y>0.?.92:.35)+fs*1.6;float grit=smoothstep(3.,.4,tr);rc*=1.+grit*.5*(n3(p*vec3(260.))-.5);col=mix(col,rc*lit*sh*.95,d*.96);}}
 return col;}
void main(){vec3 ro=uRo,ta=uTa;
 vec3 f=normalize(ta-ro),r=normalize(cross(f,vec3(.0,1,.0))),u=cross(r,f);mat3 cm=mat3(r,u,f);vec3 c=vec3(0);
 for(int i=0;i<4;i++){vec2 j=vec2(i%2,i/2)*.5+.25;vec2 uv=(floor(gl_FragCoord.xy)+j-vec2(270,480))/480.;c+=min(render(uv,ro,cm),vec3(4.));}c*=.25;
 vec2 uv=(gl_FragCoord.xy-vec2(270,480))/480.;vec3 ls=L*cm;if(ls.z>0.){vec2 s=ls.xy/ls.z*1.9;float oc=sph(ro,L,vec3(0),1.)>0.?0.:1.;float edge=length(ro-L*dot(ro,L));oc*=smoothstep(1.,1.03,edge);oc*=1.-smoothstep(2.6,3.2,abs(s.x));vec2 d=uv-s;c+=oc*(vec3(.45,.62,1.)*exp(-abs(d.y)*70.)*exp(-abs(d.x)*1.1)*.5+vec3(1.,.85,.65)*exp(-length(d)*3.2)*.38);}
 c*=1.-.16*dot(uv,uv)*.4;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.05));c+=(h3(vec3(gl_FragCoord.xy,floor(T*30.)))-.5)*.022;o=vec4(c,1);}`;
let D,C,T,E,gl,pr,gc,uni={};
window.load=async()=>{D=await fetch('es3.json').then(r=>r.json());C=capsFrom(D);T=D.sents.map(s=>s[1]);E=D.sents.map(s=>s[2]);
 gc=document.createElement('canvas');gc.width=540;gc.height=960;gl=gc.getContext('webgl2',{preserveDrawingBuffer:true});
 const mk=(t,s)=>{const q=gl.createShader(t);gl.shaderSource(q,s);gl.compileShader(q);if(!gl.getShaderParameter(q,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(q));gl.attachShader(pr,q)};pr=gl.createProgram();
 mk(gl.VERTEX_SHADER,`#version 300 es\nvoid main(){vec2 p=vec2(gl_VertexID%2,gl_VertexID/2)*4.-1.;gl_Position=vec4(p,0,1);}`);mk(gl.FRAGMENT_SHADER,SH);gl.linkProgram(pr);gl.useProgram(pr);for(const n of['T','uRo','uTa','uTilt'])uni[n]=gl.getUniformLocation(pr,n)};
const TILT=23.4*PI/180;
function lab(x,s,px,py,c='#ffffff',sz=56){x.save();x.font=`${sz}px Lilita`;x.textAlign='center';x.lineJoin='round';x.strokeStyle='rgba(8,10,30,.9)';x.lineWidth=12;x.strokeText(s,px,py);x.fillStyle=c;x.fillText(s,px,py);x.restore()}
window.frame=t=>{const x=X,sh=T.findLastIndex(q=>t>=q-.1),u=t-T[Math.max(sh,0)];
 const k0=Math.max(sh,0),aa=[-.5,.3,.35,.3,.4,.2,.1][k0]+u*.02,d=[6.0,5.2,5.0,5.0,5.0,7.0,5.6][k0]-u*.06,bb=Math.sqrt(1-aa*aa),Lv=[-.86,.26,-.44],Pv=[-.44,0,.86];
 const ro=[d*(aa*Lv[0]+bb*Pv[0]),.9,d*(aa*Lv[2]+bb*Pv[2])],ta=[0,-.55,0];
 gl.uniform1f(uni.T,t);gl.uniform3f(uni.uRo,...ro);gl.uniform3f(uni.uTa,...ta);gl.uniform1f(uni.uTilt,TILT);gl.viewport(0,0,540,960);gl.drawArrays(gl.TRIANGLES,0,3);
 x.setTransform(1,0,0,1,0,0);x.imageSmoothingQuality='high';x.drawImage(gc,0,0,1080,1920);
 const cx=540,cy=(sh==5?820:800),R=1824*Math.tan(Math.asin(1/d));
 x.save();x.globalCompositeOperation='lighter';const sg=x.createRadialGradient(60,110,0,60,110,520);sg.addColorStop(0,'rgba(255,235,190,.75)');sg.addColorStop(.25,'rgba(255,200,120,.22)');sg.addColorStop(1,'rgba(255,200,120,0)');x.fillStyle=sg;x.fillRect(0,0,1080,900);x.restore();
 if(sh==0){lab(x,'JANUARY',540,330,'#ffd27a',84);lab(x,'closest to the Sun',540,410,'#ffffff',50)}
 else if(sh==1){const k=ss(.3,1.6,u);const y=420;lab(x,'JULY',200,y,'#9fc4ff',48);lab(x,'JANUARY',200,y+110,'#ffd27a',48);rr(x,330,y-34,640,34,17,'#9fc4ff','#0a0c1e',6);rr(x,330,y+76,640*(1-.03*k)-0,34,17,'#ffd27a','#0a0c1e',6);lab(x,'only about 3% closer',540,y+230,'#ffffff',52)}
 else if(sh==2){x.save();x.translate(cx,cy);x.rotate(TILT);x.strokeStyle='#ffd27a';x.lineWidth=10;x.setLineDash([22,16]);x.beginPath();x.moveTo(0,-R*1.45*ss(0,1,u));x.lineTo(0,R*1.45*ss(0,1,u));x.stroke();x.restore();if(u>1){x.save();x.translate(cx,cy-R*1.3);x.strokeStyle='#fff';x.lineWidth=8;x.beginPath();x.arc(0,R*1.3,R*1.3,-PI/2,-PI/2+TILT);x.stroke();x.restore();lab(x,'TILT 23°',cx+R*.9,cy-R*1.25,'#ffd27a',64)}}
 else if(sh==3){const a=back((u-.2)/.35);lab(x,'DISTANCE?',540,380,'#ffffff',72);if(a>0)at(x,540,520,a,0,x=>{ell(x,0,0,70,null,'#f2352f','#0a0c1e',9);for(const q of[-1,1])curve(x,[[-28*q,-28],[28*q,28]],'#fff',16)})}
 else if(sh==4){const a=back((u-.6)/.35);lab(x,'CHECK THE CAUSE',540,380,'#ffffff',66);if(a>0){lab(x,'TILT',540,500,'#8affb0',80*a);}}
 else if(sh==5){lab(x,'FIXING THE WRONG THING?',540,330,'#ffffff',54)}
 x.fillStyle=lin(x,0,1380,0,1920,[0,'rgba(5,6,18,0)'],[1,'rgba(5,6,18,.65)']);x.fillRect(0,1380,1080,540);
 drawCap(x,C,t,{y:1560,size:96,hot:/^(january|sun|closest|tilt|cause|winter|distance|wrong|real)\W*$/i});return x.c.toDataURL('image/jpeg',.94)};
