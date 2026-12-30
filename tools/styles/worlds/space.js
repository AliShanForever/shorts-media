// space: the approved 5 s landscape demo (05). load() once, then the exported parts draw on any context; frame(t) draws the whole 1920x1080 demo on the world canvas X.
import{PI,clamp,lerp,ss,back,rng,cv as cv_,spl,fs,blob,curve,poly,ell,rr,limb,hull,lin,rad,at,noiseTex}from'./s2.js';
const W=1920,H=1080,cv=(w=W,h=H)=>cv_(w,h),X=cv();
// realistic space: Saturn-like ringed planet, analytic ray tracing
let gl,pr,c;const load=()=>{c=document.createElement('canvas');c.width=W;c.height=H;gl=c.getContext('webgl2',{preserveDrawingBuffer:true});
const fsrc=`#version 300 es
precision highp float;out vec4 o;uniform float T;
float h1(float n){return fract(sin(n*127.1)*43758.5453);}float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.03+7.;a*=.5;}return s;}
const vec3 L=normalize(vec3(-.86,.26,-.44));
float sph(vec3 r,vec3 d,vec3 c,float R){vec3 q=r-c;float b=dot(q,d),k=b*b-dot(q,q)+R*R;if(k<0.)return -1.;float t=-b-sqrt(k);return t>0.?t:-1.;}
float dens(float r){if(r<1.24||r>2.27)return 0.;float a=.18*smoothstep(1.24,1.5,r)+.72*smoothstep(1.52,1.56,r);a*=1.-.93*smoothstep(1.945,1.955,r)*(1.-smoothstep(2.02,2.03,r));a*=mix(1.,.68,smoothstep(2.02,2.04,r));a*=1.-.9*smoothstep(2.205,2.208,r)*(1.-smoothstep(2.216,2.219,r));a*=.62+.38*n1(r*62.)+.25*(n1(r*230.)-.5)+.16*(n1(r*800.)-.5);return clamp(a*smoothstep(2.27,2.262,r),0.,1.);}
vec3 stars(vec3 d){vec3 c=vec3(0);for(int k=0;k<3;k++){float s=90.+float(k)*85.;vec3 p=d*s,i=floor(p),f=fract(p)-.5;float h=h3(i+float(k)*31.);if(h>.965){vec3 j=vec3(h3(i+3.),h3(i+5.),h3(i+9.))-.5;float q=length(f-j*.6);c+=mix(vec3(1,.82,.65),vec3(.7,.83,1),h3(i+1.))*exp(-q*q*160.)*pow(h3(i+12.),4.)*2.2;}}float m=fb(d*2.6+3.);c+=vec3(.035,.03,.05)*pow(m,3.)*smoothstep(.5,0.,abs(dot(d,normalize(vec3(.35,.8,.2)))))*2.;return c;}
vec3 render(vec2 uv,vec3 ro,mat3 cm){vec3 rd=normalize(cm*vec3(uv,1.9));vec3 col=stars(rd);
 float sd=max(dot(rd,L),0.);col+=vec3(1.,.95,.85)*(smoothstep(.99985,.99995,sd)*6.+pow(sd,2500.)*1.6+pow(sd,260.)*.22);
 vec3 mc=vec3(1.75,.62,-1.9);float tm=sph(rd,rd,vec3(0),0.);tm=sph(ro,rd,mc,.105);float tp=sph(ro,rd,vec3(0),1.),tb=1e9;
 if(tm>0.){vec3 p=ro+rd*tm,n=normalize(p-mc);float f=fb(n*7.),cr=fb(n*22.);n=normalize(n+.35*(vec3(n3(n*18.),n3(n*18.+9.),n3(n*18.+4.))-.5));col=vec3(.78,.74,.68)*(.55+.6*f)*(.75+.4*cr)*max(dot(n,L),0.)*1.25+.004;tb=tm;}
 if(tp>0.&&tp<tb){vec3 p=ro+rd*tp,n=p;float la=p.y+.012*(fb(vec3(atan(p.z,p.x)*3.+T*.03,p.y*14.,1.))-.5);float b=n1(la*9.+3.)*.5+n1(la*26.)*.3+n1(la*70.)*.2;vec3 a=mix(vec3(.70,.55,.36),vec3(.96,.86,.66),b);a=mix(a,vec3(.62,.60,.52),smoothstep(.72,.98,abs(p.y))*.6);float nl=dot(n,L),df=smoothstep(-.07,1.,nl)*max(nl+.05,0.);float t=-p.y/L.y;float sh=1.;if(t>0.)sh=1.-.88*dens(length((p+L*t).xz));col=a*df*sh*1.45;float fr=pow(1.-max(dot(n,-rd),0.),3.);col+=vec3(.95,.78,.5)*fr*smoothstep(-.25,.5,nl)*.35;
  float rs=smoothstep(.0,-.5,nl)*.0;col+=a*max(-p.y*sign(L.y)*-1.,0.)*.02*(1.-abs(p.y));tb=tp;}
 else{float b=dot(ro,rd);float q=length(ro-rd*b);col+=vec3(1.,.8,.5)*exp(-(q-1.)*95.)*.5*smoothstep(-.35,.5,dot(normalize(ro-rd*b),L))*step(1.,q)*(tm>0.?0.:1.);}
 float tr=-ro.y/rd.y;if(tr>0.&&tr<tb){vec3 p=ro+rd*tr;float r=length(p.xz),d=dens(r);if(d>0.){float bb=dot(p,L);float q=length(p-L*bb);float sh=bb<0.?smoothstep(.985,1.02,q):1.;vec3 rc=mix(vec3(.62,.52,.42),vec3(.98,.9,.78),n1(r*21.)*.6+.4*n1(r*110.));float fs=pow(max(dot(rd,L),0.),6.);float lit=(ro.y*L.y>0.?.92:.35)+fs*1.6;float grit=smoothstep(3.,.4,tr);rc*=1.+grit*.5*(n3(p*vec3(260.))-.5);col=mix(col,rc*lit*sh*.95,d*.96);}}
 return col;}
void main(){float k=T/5.;float e=k*k*(3.-2.*k)*.6+k*.4;vec3 ro=mix(vec3(3.3,.24,2.55),vec3(-1.0,.72,3.35),e);vec3 ta=mix(vec3(.45,.02,.1),vec3(-.32,.03,-.1),e);
 vec3 f=normalize(ta-ro),r=normalize(cross(f,vec3(.10,1,.0))),u=cross(r,f);mat3 cm=mat3(r,u,f);vec3 c=vec3(0);
 for(int i=0;i<4;i++){vec2 j=vec2(i%2,i/2)*.5+.25;vec2 uv=(floor(gl_FragCoord.xy)+j-vec2(960,540))/540.;c+=min(render(uv,ro,cm),vec3(4.));}c*=.25;
 vec2 uv=(gl_FragCoord.xy-vec2(960,540))/540.;vec3 ls=L*cm;if(ls.z>0.){vec2 s=ls.xy/ls.z*1.9;float oc=sph(ro,L,vec3(0),1.)>0.?0.:1.;float edge=length(ro-L*dot(ro,L));oc*=smoothstep(1.,1.03,edge);oc*=1.-smoothstep(2.6,3.2,abs(s.x));vec2 d=uv-s;c+=oc*(vec3(.45,.62,1.)*exp(-abs(d.y)*70.)*exp(-abs(d.x)*1.1)*.5+vec3(1.,.85,.65)*exp(-length(d)*3.2)*.38);for(int i=1;i<5;i++){vec2 g=uv+s*(float(i)*.38-.2);c+=oc*vec3(.25,.4,.55)*smoothstep(.07*float(i),.0,length(g))*.05;}}
 c*=1.-.16*dot(uv,uv)*.4;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.05));c+=(h3(vec3(gl_FragCoord.xy,floor(T*30.)))-.5)*.022;o=vec4(c,1);}`;
const mk=(t,s)=>{const q=gl.createShader(t);gl.shaderSource(q,s);gl.compileShader(q);if(!gl.getShaderParameter(q,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(q));gl.attachShader(pr,q)};pr=gl.createProgram();mk(gl.VERTEX_SHADER,`#version 300 es
void main(){vec2 p=vec2(gl_VertexID%2,gl_VertexID/2)*4.-1.;gl_Position=vec4(p,0,1);}`);mk(gl.FRAGMENT_SHADER,fsrc);gl.linkProgram(pr);gl.useProgram(pr)};
const frame=t=>{gl.uniform1f(gl.getUniformLocation(pr,'T'),t);gl.drawArrays(gl.TRIANGLES,0,3);return c};

export{load,frame,X};
