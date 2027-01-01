#pragma once
// Fight kit (2027-01-01): two or three fighters whose fists and feet stop on the other body. See FIGHT.md.
// A scene includes kit.hpp, NAME.talk.hpp, NAME.fight.hpp, then this.
const V CY=rgb(0x6cf0ff),PK=rgb(0xff3f8f),YE=rgb(0xffd84a);
Fig RANI(){Fig f;f.anime=true;f.iris=rgb(0x12c4e6);f.skin=rgb(0xc98a5e);f.hair=rgb(0x2b2350);f.hs=BRAID;f.top=KURTA;f.topC=rgb(0xff9f1c);f.inC=rgb(0xfff0c2);f.pants=rgb(0x3a2f86);f.shoe=rgb(0xe8354a);f.body=.86f;return f;}
void windows(Stage&d,float z,V c,int seed,float L,float scale=1){for(int i=0;i<15;i++){float x=(i-7)*1.75f+.5f*bipolar(seed+i),h=(3+5.5f*rnd(seed*3+i))*scale,w=.62f+.2f*rnd(seed+i*7);V b={x,0,z-2.5f*rnd(seed*7+i)};d.box(PANE,b+Y*(h*.5f),{w,h*.5f,w},c*(.85f+.3f*rnd(seed*5+i)));
 if(i%3==0){d.solid(PANE,b+Y*h,b+Y*(h+.9f),.03f,c*.8f,-1,6);d.ell(L>.5f?BRIGHT:PANE,b+Y*(h+.9f),gray(.07f),L>.5f?rgb(0xff5a5a):c*.6f,{},8);}
 for(int k=0;k<int(h/.55f);k++)for(int j=-1;j<2;j++){int q=seed+i*91+k*7+j;if(rnd(q)<.4f)continue;bool on=rnd(q*13+5)<L;d.box(on?BRIGHT:PANE,b+V{j*w*.5f,.4f+.55f*k,w+.01f},{w*.13f,.13f,.01f},on?(q%5==0?rgb(0x9fe8ff):rgb(0xffd27a)):c*.55f);}}}
void city(Stage&d,float L){sky(EVENING);W.zen=rgb(0x120f3c);W.mid=rgb(0x3a2a7c);W.hor=mix(rgb(0x3b3a86),rgb(0xd0609a),.25f+.5f*L);W.ground=rgb(0x3b3a6a);W.ground2=rgb(0x343262);V c=rgb(0x2b2c6c);windows(d,-15,mix(W.hor,c,.55f),4,L);windows(d,-9,c,13,L);
 lampPost(d,{-2.2f,0,-2.2f},L>.35f);lampPost(d,{2.5f,0,-3.2f},L>.6f);}
// her three-wheeler: an invented box on wheels
void rick(Stage&d,V p,bool on){V y=rgb(0xffc62e),g=rgb(0x1f9a86);d.box(CLOTH,p+V{0,.55f,0},{.72f,.25f,.5f},g);d.box(CLOTH,p+V{-.05f,1.5f,0},{.72f,.07f,.52f},y);for(int a:{-1,1})for(int b:{-1,1})d.solid(METAL,p+V{a*.62f,.75f,b*.42f},p+V{a*.62f-.05f,1.45f,b*.42f},.035f,rgb(0x2a2440),-1,8);
 d.box(CLOTH,p+V{-.3f,.95f,-.1f},{.35f,.2f,.3f},rgb(0x8a2f5a));for(float x:{-.45f,.55f}){d.solid(INK,p+V{x,.22f,.42f},p+V{x,.22f,.56f},.22f,rgb(0x1b1526),-1,22);d.solid(METAL,p+V{x,.22f,.55f},p+V{x,.22f,.575f},.1f,rgb(0xd8d8e6),-1,16);}
 d.box(PAINT,p+V{0,.56f,.505f},{.5f,.05f,.006f},rgb(0xfff2c8));d.ell(on?BRIGHT:GLAZE,p+V{.74f,.62f,.25f},{.05f,.1f,.1f},rgb(0xfff0a8),{},12);for(int i=0;i<7;i++)d.ell(BRIGHT,p+V{-.66f+.2f*i,1.42f,.54f},gray(.028f),i%2?PK:CY,{},8);}
// jagged lightning
void bolt(Stage&d,V a,V b,float t,float r=.045f,int seed=0,V col=CY){int q=int(t*14)*37+seed;V p=a,n=norm(b-a),sd=norm(cross(n,Z));float L=len(b-a);int N=9;for(int i=1;i<=N;i++){V e=mix(a,b,i/float(N));if(i<N)e+=sd*(bipolar(q+i*3)*.11f*L*.7f)+Z*(.05f*bipolar(q+i));
  d.solid(BRIGHT,p,e,r*1.5f,col,-1,8);d.solid(BRIGHT,p+Z*.05f,e+Z*.05f,r*.7f,V{255,255,255},-1,8);d.ell(BRIGHT,e,gray(r*1.5f),col,{},8);
  if(i%3==1&&i<N){V f=e+(sd*(i%2?1.f:-1.f)+n*.8f)*(.13f*L);d.solid(BRIGHT,e,f,r*.8f,col,.003f,6);}p=e;}}
void sparks(Stage&d,V c,float t,float R,int n=8,V col=CY){for(int i=0;i<n;i++){int q=int(t*10)*11+i*7;float a=tau*rnd(q),l=R*(.6f+.7f*rnd(q+1));V u{cosf(a),sinf(a),.2f};V m=c+u*(l*.7f)+V{-u.y,u.x,0}*(.18f*l);d.solid(BRIGHT,c+u*(l*.45f),m,.011f,col,-1,5);d.solid(BRIGHT,m,c+u*l,.011f,col,.002f,5);}}
void speed(Stage&d,V c,float t,V col,float in=1.5f){int q=int(t*12)*53;for(int i=0;i<44;i++){float a=tau*(i+rnd(q+i))/44;V u{cosf(a),sinf(a),0};d.solid(BRIGHT,c+u*(in+.8f*rnd(q+i*3)),c+u*6.5f,.004f,col,.10f+.1f*rnd(q+i*5),5);}}
void bangle(Stage&d,V c,V ax,int i,bool on,float k=1){V cs[3]={CY,PK,YE};M B=orient(ax);d.ring(on?BRIGHT:GLAZE,c,B,.088f*k,.017f*k,on?cs[i]:cs[i]*.45f,30,9);if(on)d.ring(BRIGHT,c,B,.088f*k,.007f*k,V{262,262,262},30,6);}

Fig VIL(){Fig f;f.moth=true;f.skin=rgb(0x2f9a92);f.top=TEE;f.topC=rgb(0x1a4a52);f.inC=rgb(0xf27a3a);f.pants=rgb(0x3a1f4a);f.shoe=rgb(0x20142c);f.size=1.25f;f.body=1.2f;return f;}
const Fig HF=RANI(),VF=VIL();
Body hero(Stage&d,Act a,int n,float glow,float t,int fist=1){Fig f=HF;if(glow>.5f)f.iris=V{150,250,262};Body b=person(d,f,a);
 for(int i=0;i<3;i++)if(i<n)bangle(d,b.hand[1]-b.arm[1]*(.10f+.05f*i),b.arm[1],i,true);
 V nk=b.chest({0,.52f,0});d.ring(SILK,nk,b.chest.B*rx(pi/2+.18f),.135f,.055f,PK,28,10);
 for(int g:{0,1})d.loft(SILK,20,8,[&](float u){V q=b.chest.B*V{-.06f+(g?.18f:-.1f)*u+.05f*u*sinf(t*7+g),-.02f-.10f*u+.10f*u*sinf(t*9-u*6+g*1.7f),-.14f-.80f*u};float w=.03f+.11f*powf(max(.0001f,sinf(pi*(.08f+.84f*u))),.7f);return Vertex{nk+q,u>.86f?YE:PK*(g?.86f:1.f),{w,w*.2f,0}};},Y);
 if(glow>0)sparks(d,b.hand[fist],t,.24f*glow+.05f,9);return b;}
float MOTHBROW=.35f;   // .35 angry, -.2 friendly
Body vill(Stage&d,Act a,float t,float spread,float open,bool hurt=false){Body b=person(d,VF,a);float S=VF.size;V c=rgb(0x2f9a92),wc=rgb(0x1c565c),fur=rgb(0xe6d3ab);
 Space h{b.head.p,b.head.B},ch{b.chest.p,b.chest.B};auto P=[&](V q){return h(q*S);};
 d.solid(SKIN,ch(V{0,.5f,0}*S),h(V{0,-.1f,0}*S),.1f*S,c,-1,14);
 d.ell(SKIN,P({0,.02f,0}),V{.275f,.31f,.265f}*S,c,h.B,34);
 for(int i=0;i<18;i++){float q=tau*i/18;V p0=ch(V{.13f*sinf(q),.53f,.12f*cosf(q)}*S),p1=ch(V{.33f*sinf(q),.43f-.04f*(i%2),.27f*cosf(q)}*S);d.loft(HAIR,6,8,[&](float u){float z=.075f*S*powf(max(.0002f,1-u),.6f);return Vertex{mix(p0,p1,u),i%2?fur:fur*.88f,{z,z*.7f,0}};},Y);}
 for(int g:{-1,1}){V e=P({g*.12f,.05f,.215f});M B=h.B*ry(g*.45f);float eh=hurt?.035f:.085f;d.ell(INK,e-B.z*.01f,V{.098f,eh+.014f,.04f}*S,rgb(0x0c2226),B,20);d.ell(BRIGHT,e,V{.085f,eh,.045f}*S,rgb(0xffa02e),B,20);if(!hurt)d.ell(INK,e+B*V{0,-.01f,.045f}*S,V{.024f,.045f,.012f}*S,rgb(0x1a0d30),B,12);
  d.ell(SKIN,e+h.B*V{0,.095f,.01f}*S,V{.115f,.045f,.06f}*S,c*.72f,B*rz(g*MOTHBROW),16);
  auto A=[&](float u){return P(bez(V{g*.09f,.28f,.03f},V{g*.12f,.52f,.02f},V{g*.36f,.60f,-.10f},u));};d.tube(MATTE,12,8,A,c*.5f,.016f*S,.010f*S);for(int i=3;i<12;i++){V q=A(i/11.f);float l=.10f*sinf(pi*(.15f+.8f*i/11));for(int z:{-1,1})d.solid(MATTE,q,q+h.B*V{g*.03f*z,z*l*.75f,0}*S,.010f*S,fur,.003f*S,5);}}
 V m=P({0,-.13f,.235f});if(open>.08f){d.ell(INK,m,V{.085f,.03f+.06f*open,.035f}*S,rgb(0x0c2226),h.B,20);d.ell(BRIGHT,m+h.B.z*(.014f*S),V{.06f,.015f+.045f*open,.03f}*S,rgb(0xffd24a),h.B,18);}else d.tube(INK,12,6,[&](float u){float x=u*2-1;return m+h.B*V{x*.07f,-.03f*(x*x-.4f),.018f-.03f*x*x}*S;},rgb(0x0c2226),.010f*S);
 float fl=spread>1?.02f:.12f*sinf(t*7)+1.15f*(1-spread)+.15f;
 for(int g:{-1,1})for(int w:{0,1}){V hg=ch(V{g*.09f,w?.16f:.36f,-.20f}*S);M B=ch.B*ry(g*fl);float a0=w?-1.0f:-.15f,a1=w?.0f:1.0f,Rr=w?.70f:1.0f;V sp{cosf((a0+a1)*.5f)*Rr*.68f,sinf((a0+a1)*.5f)*Rr*.68f,0};
  d.grid(SILK,36,24,[&](float u,float v){float q=mix(a0,a1,u),r=Rr*v*(.80f+.20f*sinf(pi*u))*(1+.035f*cosf(u*pi*8)*v);V p{g*cosf(q)*r,sinf(q)*r,-.10f*v*v};float l=len(V{abs(p.x)-sp.x,p.y-sp.y,0})/Rr;V cc=v>.90f?wc*.55f:frac(u*6)<.07f?wc*.7f:wc*(1+.25f*v);if(l<.20f)cc=rgb(0xf27a3a);if(l<.14f)cc=rgb(0x2b1238);if(l<.06f)cc=rgb(0xffe27a);return Vertex{hg+B*(p*S),cc,V{u,v,0}};},true);}
 return b;}
// ---------- body geometry, used to aim every hit at the real surface ----------
struct K2{float f,v;};float tk(float f,initializer_list<K2> k){const K2*p=k.begin();if(f<=p->f)return p->v;for(auto q=p+1;q!=k.end();p=q++)if(f<q->f)return mix(p->v,q->v,s(p->f,q->f,f));return p->v;}
Space rootOf(const Act&a){return{a.at+Y*a.hop,ry(a.turn)*rx(a.fall)*rz(a.froll)};}
Space chestOf(const Act&a,const Fig&f){Space o=rootOf(a);return{o(V{0,.70f-a.crouch*.3f,0}*f.size),o.B*(ry(a.twist)*rx(a.lean))};}
V onChest(const Act&a,const Fig&f,float x,float y,float z){Space c=chestOf(a,f);return c(V{x,y,z}*f.size);}
Space headOf(const Act&a,const Fig&f){Space c=chestOf(a,f);return{c(V{0,f.anime?.80f:.86f,.02f}*f.size),c.B*ry(a.yaw)*rx(a.nod)*rz(a.tilt)};}
V onHead(const Act&a,const Fig&f,float x,float y,float z){return headOf(a,f)(V{x,y,z}*f.size);}
V shoulder(const Act&a,const Fig&f,int i){return chestOf(a,f)(V{(i?1:-1)*.235f*f.body,.43f,0}*f.size);}
V handAt(const Act&a,const Fig&f,int i){return rootOf(a)((a.hand[i]+V{(i?1:-1)*.02f*f.body,-a.crouch*.3f,0})*f.size);}
float MISS=0,RT=0;float*SOLVE=nullptr;V LASTP;
// put fist i on surface point p. w 0 guard .. 1 touching. The knuckles end exactly at p.
void fistTo(Act&a,const Fig&f,int i,V p,float w,V dir){V tip=p-norm(dir)*(.135f*f.size);V sh=shoulder(a,f,i);if(w>.999f){LASTP=p;MISS=max(MISS,len(tip-sh)-.60f*f.size);if(SOLVE){V q=tip-sh;float L=.588f*f.size;*SOLVE+=q.x-(q.x<0?-1:1)*sqrtf(max(.01f,L*L-q.y*q.y-q.z*q.z));}}a.wp[i]=mix(a.wh[i]?a.wp[i]:handAt(a,f,i),tip,w);a.wh[i]=true;}
void footTo(Act&a,const Fig&f,int i,V p,float w,V dir){V an=p-norm(dir)*(.128f*f.size);Space o=rootOf(a);V q=an-o.p;V l=V{dot(q,o.B.x),dot(q,o.B.y),dot(q,o.B.z)}/f.size;V hp{(i?1:-1)*.125f*f.body,.70f-a.crouch*.3f,0};if(w>.999f){LASTP=p;V q=l-hp;MISS=max(MISS,(len(q)-.615f)*f.size);if(SOLVE)*SOLVE+=(q.z-sqrtf(max(.01f,.364f-q.x*q.x-q.y*q.y)))*f.size*(o.B.z.x<0?-1:1);}a.foot[i]=mix(a.foot[i],l,w);a.ft[i]=true;a.fp[i]=1.35f*w;}
float acc(float a,float b,float f){return sq(sat((f-a)/(b-a)));}
float stk(float f,float T,float pre=.15f,float hold=.07f,float post=.22f){return f<T?acc(T-pre,T,f):1-s(T+hold,T+hold+post,f);}
float rec(float f,float T,float up=.07f,float dn=.45f){return f<T?0:s(T-.02f,T+up,f)*(1-s(T+up,T+up+dn,f));}
void guard(Act&a,float t,float k=1){a.hand[0]={-.17f,1.16f+.015f*sinf(t*7),.40f};a.hand[1]={.19f,1.08f+.015f*sinf(t*7+1),.36f};a.crouch=.35f+.05f*sinf(t*7);for(int i:{0,1})a.ft[i]=true;a.foot[0]={-.17f,.12f,.24f};a.foot[1]={.19f,.12f,-.22f};a.lean=.10f;}
void sitfeet(Act&a,float lift){a.foot[0]={-.17f,.12f+lift,.50f};a.foot[1]={.17f,.12f+lift,.42f};a.ft[0]=a.ft[1]=true;}
void star(Stage&d,V c,float u,V col,float k){if(u<0||u>.22f)return;V e=norm(C.eye-c);c+=e*.45f;M B=orient(e);float g=.65f+.35f*s(0,.06f,u),th=1-s(.10f,.22f,u);for(int i=0;i<14;i++){float a=tau*i/14+.2f,l=(i%2?.98f:.72f)*k*g;V q=B*V{cosf(a),sinf(a),0};d.solid(BRIGHT,c+q*(.34f*k+.5f*k*s(.05f,.22f,u)),c+q*(l+.5f*k*s(.05f,.22f,u)),.035f*k*th,i%2?col:V{262,262,250},.002f,6);}}
bool says(const char*w,float t){for(int i=0;i<NQ;i++)if(!strcmp(WHO[i],w)&&t>=Q[i]-.05f&&t<=QE[i]+.08f)return true;return false;}
V kneeOf(const Act&a,const Fig&f,int i){int g=i?1:-1;float S=f.size;Space o=rootOf(a),c=chestOf(a,f);V hip=c(V{g*.125f*f.body,0,0}*S),an=o(a.foot[i]*S);V q=an-hip;if(len(q)>.615f*S)an=hip+norm(q)*(.615f*S);return knuckle(hip,an,.31f*S,.31f*S,o.B*V{g*.15f,0,1});}
// a full punch: wind up, hit, hold, pull back
void strike(Act&a,const Fig&F,int i,float f,float T,V p,V dir,float hold=.07f,float tw=.45f){float g=i?1:-1,w=stk(f,T,.14f,hold,.2f),wd=s(T-.34f,T-.15f,f)*(f<T?1:0);if(f<T-.36f||f>T+hold+.25f)return;a.twist+=g*(tw*w-.40f*wd*(1-w));a.hand[i]=mix(a.hand[i],V{g*.30f,.86f,-.12f},wd);a.lean+=.14f*w;fistTo(a,F,i,p,w,dir);a.talk=max(a.talk,w*.9f);}
#ifdef CHECK
float segd(Cap a,Cap b){float m=1e9;for(int i=0;i<=12;i++)for(int j=0;j<=12;j++)m=min(m,len(mix(a.a,a.b,i/12.f)-mix(b.a,b.b,j/12.f)));return m-a.r-b.r;}
#endif
