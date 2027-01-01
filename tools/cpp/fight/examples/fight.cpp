#include "kit.hpp"
#include "fight.talk.hpp"
#include "fight.fight.hpp"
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
Body vill(Stage&d,Act a,float t,float spread,float open,bool hurt=false){Body b=person(d,VF,a);float S=VF.size;V c=rgb(0x2f9a92),wc=rgb(0x1c565c),fur=rgb(0xe6d3ab);
 Space h{b.head.p,b.head.B},ch{b.chest.p,b.chest.B};auto P=[&](V q){return h(q*S);};
 d.solid(SKIN,ch(V{0,.5f,0}*S),h(V{0,-.1f,0}*S),.1f*S,c,-1,14);
 d.ell(SKIN,P({0,.02f,0}),V{.275f,.31f,.265f}*S,c,h.B,34);
 for(int i=0;i<18;i++){float q=tau*i/18;V p0=ch(V{.13f*sinf(q),.53f,.12f*cosf(q)}*S),p1=ch(V{.33f*sinf(q),.43f-.04f*(i%2),.27f*cosf(q)}*S);d.loft(HAIR,6,8,[&](float u){float z=.075f*S*powf(max(.0002f,1-u),.6f);return Vertex{mix(p0,p1,u),i%2?fur:fur*.88f,{z,z*.7f,0}};},Y);}
 for(int g:{-1,1}){V e=P({g*.12f,.05f,.215f});M B=h.B*ry(g*.45f);float eh=hurt?.035f:.085f;d.ell(INK,e-B.z*.01f,V{.098f,eh+.014f,.04f}*S,rgb(0x0c2226),B,20);d.ell(BRIGHT,e,V{.085f,eh,.045f}*S,rgb(0xffa02e),B,20);if(!hurt)d.ell(INK,e+B*V{0,-.01f,.045f}*S,V{.024f,.045f,.012f}*S,rgb(0x1a0d30),B,12);
  d.ell(SKIN,e+h.B*V{0,.095f,.01f}*S,V{.115f,.045f,.06f}*S,c*.72f,B*rz(g*.35f),16);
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
float MISS=0,RT=0;
// put fist i on surface point p. w 0 guard .. 1 touching. The knuckles end exactly at p.
void fistTo(Act&a,const Fig&f,int i,V p,float w,V dir){V tip=p-norm(dir)*(.135f*f.size);V sh=shoulder(a,f,i);if(w>.999f)MISS=max(MISS,len(tip-sh)-.60f*f.size);a.wp[i]=mix(a.wh[i]?a.wp[i]:handAt(a,f,i),tip,w);a.wh[i]=true;}
void footTo(Act&a,const Fig&f,int i,V p,float w,V dir){V an=p-norm(dir)*(.128f*f.size);Space o=rootOf(a);V q=an-o.p;V l=V{dot(q,o.B.x),dot(q,o.B.y),dot(q,o.B.z)}/f.size;V hp{(i?1:-1)*.125f*f.body,.70f-a.crouch*.3f,0};if(w>.999f)MISS=max(MISS,(len(l-hp)-.615f)*f.size);a.foot[i]=mix(a.foot[i],l,w);a.ft[i]=true;a.fp[i]=1.35f*w;}
float acc(float a,float b,float f){return sq(sat((f-a)/(b-a)));}
float stk(float f,float T,float pre=.15f,float hold=.07f,float post=.22f){return f<T?acc(T-pre,T,f):1-s(T+hold,T+hold+post,f);}
float rec(float f,float T,float up=.07f,float dn=.45f){return f<T?0:s(T-.02f,T+up,f)*(1-s(T+up,T+up+dn,f));}
void guard(Act&a,float t,float k=1){a.hand[0]={-.17f,1.16f+.015f*sinf(t*7),.40f};a.hand[1]={.19f,1.08f+.015f*sinf(t*7+1),.36f};a.crouch=.35f+.05f*sinf(t*7);for(int i:{0,1})a.ft[i]=true;a.foot[0]={-.17f,.12f,.24f};a.foot[1]={.19f,.12f,-.22f};a.lean=.10f;}
void sitfeet(Act&a,float lift){a.foot[0]={-.17f,.12f+lift,.50f};a.foot[1]={.17f,.12f+lift,.42f};a.ft[0]=a.ft[1]=true;}
struct Duo{Act h,v;int n=3;float glow=0,spread=.15f,open=0;bool hurt=false;};
Duo pose(float f){Duo D;Act&h=D.h,&v=D.v;h.turn=pi/2-.12f;v.turn=-pi/2+.12f;h.brow=-.8f;h.mood=-.2f;
 const float B0=F_("block"),G1=F_("gut1"),G2=F_("gut2"),CH=F_("chin"),BK=F_("back"),RK=F_("rick"),CA=F_("catch"),KK=F_("kick"),FC=F_("face"),CR=F_("crate")+.22f,CL=F_("clash"),JW=F_("jaw"),G3=F_("gut3"),FI=F_("final"),GR=F_("ground");
 guard(h,RT);guard(v,RT*.8f+2);
 h.at.x=tk(f,{{0,-1.5f},{B0,-.45f-1.05f},{B0+.001f,-.45f}});   // replaced below
 h.at.x=tk(f,{{0,-.45f},{B0,-.45f},{B0+.35f,-.72f},{G1-.35f,-.72f},{G1,-.15f},{G2-.12f,-.13f},{G2,-.06f},{CH-.1f,.0f},{CH,.10f},{BK-.4f,-.02f},{BK,-.02f},{RK,-2.28f},{11.9f,-2.28f},{12.6f,-2.05f},{CA,-2.05f},{14.9f,-2.28f},{KK,-1.93f},{KK+.3f,-1.93f},{FC,-1.40f},{FC+.45f,-1.15f},{18.5f,-1.15f},{18.51f,-2.1f},{19.7f,-2.1f},{CL,-.58f},{CL+.45f,-.78f},{CL+.95f,-.36f},{JW,.12f},{G3,.235f},{FI-.35f,.0f},{FI,.285f},{FI+.5f,.45f}});
 v.at.x=tk(f,{{0,1.5f},{5.1f,1.5f},{B0-.08f,.81f},{B0+.35f,.58f},{G1-.3f,.80f},{G1,.80f},{G1+.15f,.87f},{G2,.87f},{G2+.15f,.95f},{CH,.95f},{CH+.5f,1.60f},{BK-.55f,1.55f},{BK,.765f},{12.5f,.765f},{CA,-.845f},{14.9f,-1.09f},{KK,-.95f},{KK+.35f,-.50f},{FC,-.50f},{CR,1.85f},{18.5f,1.85f},{19.7f,2.25f},{CL,.76f},{CL+.45f,.56f},{CL+.95f,1.0f},{JW,1.12f},{JW+.15f,1.2f},{G3,1.2f},{G3+.15f,1.28f},{FI,1.28f},{GR,3.5f},{GR+.6f,4.0f}});
 if(f<4.4f){v.at={.0f,0,0};v.turn=-.15f;float q=sat((f-.8f)/(1.6f-.8f));v.hop=5.5f*(1-q*q);v.crouch=f<1.6f?.2f:1.f*(1-s(1.9f,2.5f,f));v.lean=f<1.6f?0:.35f*(1-s(1.9f,2.5f,f));v.hand[0]={-.5f,mix(1.3f,.7f,s(1.6f,2.5f,f)),.2f};v.hand[1]={.5f,mix(1.3f,.7f,s(1.6f,2.5f,f)),.2f};v.foot[0]={-.25f,.12f,.05f};v.foot[1]={.25f,.12f,.0f};D.spread=f<1.6f?.9f:mix(.9f,1.f,s(2,2.5f,f));D.open=s(2.1f,2.3f,f);}
 // villain runs in and swings; she takes it on crossed forearms
 if(f>5.1f&&f<B0-.1f){v.ft[0]=v.ft[1]=false;v.walk=frac((f-5.1f)*2.2f);v.lean=.25f;}
 {float w=s(B0-.55f,B0-.2f,f)*(1-s(B0+.45f,B0+.7f,f));V L{-.02f,1.34f,.36f},Rr{.02f,1.22f,.34f};h.hand[0]=mix(h.hand[0],V{.10f,1.36f,.36f},w);h.hand[1]=mix(h.hand[1],V{-.10f,1.36f,.42f},w);h.crouch+=.2f*w+.35f*rec(f,B0);h.lean+=.08f*w;
  float wd=s(B0-.5f,B0-.18f,f)*(f<B0?1:0);v.twist=-.45f*wd*(1-stk(f,B0))+.45f*stk(f,B0,.16f,.25f,.3f);v.hand[1]=mix(v.hand[1],V{.42f,1.25f,-.18f},wd);v.lean+=.12f*stk(f,B0,.16f,.25f);
  if(f>B0-.2f&&f<B0+.7f){V a0=handAt(h,HF,0),a1=handAt(h,HF,1);V p=mix(a0,a1,.5f)+V{.125f,-.10f,0};fistTo(v,VF,1,p,stk(f,B0,.16f,.28f,.25f),{-1,-.1f,0});}}
 // her combination: gut, gut, chin
 {float op=max(pulse(G1-.3f,G1-.1f,CH+.2f,CH+.5f,f),max(pulse(KK+.15f,KK+.5f,FC+.1f,FC+.3f,f),pulse(CL+1.0f,CL+1.2f,FI+.1f,FI+.3f,f)));v.hand[0]=mix(v.hand[0],V{-.50f,.92f,.10f},op);v.hand[1]=mix(v.hand[1],V{.50f,.92f,.10f},op);}
 {float dk=max(pulse(G1-.3f,G1-.08f,G2+.1f,G2+.3f,f),pulse(JW+.14f,G3-.06f,G3+.15f,G3+.3f,f));h.crouch+=.55f*dk;h.lean-=.12f*dk;h.nod-=.1f*dk;}
 v.lean+=.24f*rec(f,G1,.06f,.3f)+.28f*rec(f,G2,.06f,.45f);v.crouch+=.25f*rec(f,G1)+.3f*rec(f,G2);v.nod=.25f*rec(f,G1)+.3f*rec(f,G2);
 {float r=rec(f,CH,.10f,.75f);v.lean-=.75f*r;v.nod-=.55f*r;v.hop+=.18f*pulse(CH,CH+.12f,CH+.16f,CH+.34f,f);v.hand[0]=mix(v.hand[0],V{-.62f,1.2f,.25f},r);v.hand[1]=mix(v.hand[1],V{.62f,1.3f,.2f},r);}
 auto punch=[&](int i,float T,V p,V dir,float hold=.07f){float g=i?1:-1,w=stk(f,T,.14f,hold,.2f),wd=s(T-.34f,T-.15f,f)*(f<T?1:0);if(f<T-.36f||f>T+hold+.25f)return;h.twist+=g*(.45f*w-.40f*wd*(1-w))*-1.f*-1.f*(-1.f)*-1.f;h.hand[i]=mix(h.hand[i],V{g*.30f,.86f,-.12f},wd);h.lean+=.14f*w;fistTo(h,HF,i,p,w,dir);h.talk=max(h.talk,w*.9f);};
 h.crouch+=.55f*pulse(CH-.38f,CH-.2f,CH-.14f,CH-.02f,f);h.hop+=.16f*pulse(CH-.12f,CH,CH+.1f,CH+.35f,f);if(f>CH-.15f&&f<CH+.4f)h.nod-=.25f;
 // jaw / gut / final geometry: she rises for the high ones
 h.hop+=.34f*pulse(JW-.2f,JW,JW+.06f,JW+.22f,f)+.26f*pulse(FI-.22f,FI,FI+.1f,FI+.4f,f);h.crouch+=.6f*pulse(G3+.15f,FI-.45f,FI-.28f,FI-.04f,f);
 {float r=rec(f,JW,.06f,.28f);v.yaw+=.75f*r;v.tilt+=.3f*r;v.lean-=.15f*r;v.lean+=.25f*rec(f,G3,.06f,.45f);v.crouch+=.25f*rec(f,G3);v.nod+=.25f*rec(f,G3);}
 auto safe=[&](V p){return p;};
 punch(1,G1,onChest(v,VF,.0f,.20f,.222f),{1,-.02f,0});punch(0,G2,onChest(v,VF,.0f,.21f,.222f),{1,.0f,0});
 punch(1,CH,onHead(v,VF,0,-.20f,.20f),{.45f,.9f,0},.08f);
 {float op=pulse(BK-.3f,BK-.05f,BK+.1f,BK+.3f,f);h.hand[0]=mix(h.hand[0],V{-.46f,1.0f,.05f},op);h.hand[1]=mix(h.hand[1],V{.46f,1.0f,.05f},op);h.lean-=.38f*op;h.nod-=.1f*op;}
 // he swings back and sends her into the three-wheeler
 if(f>BK-.6f&&f<BK+.5f){float w=stk(f,BK,.16f,.10f,.3f),wd=s(BK-.55f,BK-.18f,f)*(f<BK?1:0);v.twist+=-.5f*wd*(1-w)+.45f*w;v.hand[1]=mix(v.hand[1],V{.45f,1.1f,-.2f},wd);v.lean+=.16f*w;Act hh=h;if(f>BK)hh.at.x=h.at.x;fistTo(v,VF,1,f<=BK+.001f?onChest(h,HF,0,.29f,.168f):V{min(onChest(h,HF,0,.29f,.168f).x,.14f),onChest(h,HF,0,.29f,.168f).y,0},f>BK+.03f?w*(1-s(BK+.02f,BK+.09f,f)):w,{-1,-.1f,0});D.open=w;}
 if(f>BK&&f<12.7f){float q=sat((f-BK)/(RK-BK)),up=s(11.7f,12.6f,f),sit=s(RK,RK+.4f,f)*(1-up),air=f<RK?s(.15f,.6f,q):1-s(RK,RK+.25f,f);h.mood=-.8f;h.brow=.4f-1.2f*up;h.hop=f<RK?.42f*sinf(pi*min(1.f,q*.86f))+.0f:mix(.42f*sinf(pi*.86f),-.22f*sit,s(RK,RK+.35f,f));h.lean=mix(h.lean,f<RK?.55f*air:-.12f*sit,max(air,sit));h.crouch=mix(h.crouch,.9f,sit);
   h.hand[0]=mix(h.hand[0],V{-.25f,1.05f,.55f},air);h.hand[1]=mix(h.hand[1],V{.25f,1.05f,.55f},air);h.hand[0]=mix(h.hand[0],V{-.42f,.58f,.05f},sit);h.hand[1]=mix(h.hand[1],V{.30f,.75f,.42f},sit);V f0=h.foot[0],f1=h.foot[1];h.foot[0]=mix(f0,V{-.17f,.35f,.50f},air);h.foot[1]=mix(f1,V{.17f,.28f,.45f},air);if(sit>0){V a0=h.foot[0],a1=h.foot[1];sitfeet(h,.22f*sit);h.foot[0]=mix(a0,h.foot[0],sit);h.foot[1]=mix(a1,h.foot[1],sit);}h.nod=.35f*sit*(1-s(10.9f,11.5f,f));}
 if(f>12.5f&&f<CA-.1f){v.ft[0]=v.ft[1]=false;v.walk=frac((f-12.5f)*1.9f);v.lean=.2f;}
 {float op=pulse(14.8f,15.0f,KK+.2f,KK+.5f,f);h.hand[0]=mix(h.hand[0],V{-.46f,.95f,-.05f},op);h.hand[1]=mix(h.hand[1],V{.46f,.95f,-.05f},op);}
 // she catches his fist in both hands and holds it
 if(f>CA-.6f&&f<15.3f){float let=s(14.85f,15.05f,f),w=(f<CA?stk(f,CA,.17f):1-let),wd=s(CA-.55f,CA-.2f,f)*(f<CA?1:0);v.twist+=-.5f*wd*(1-w)+.45f*w;v.hand[1]=mix(v.hand[1],V{.45f,1.3f,-.2f},wd);v.lean+=.14f*w;V p{h.at.x+.47f,1.30f+.012f*sinf(RT*50)*s(CA,CA+.1f,f),0};p.x+=.01f*sinf(RT*43);fistTo(v,VF,1,p,w,{-1,-.12f,0});
  float hw=s(CA-.3f,CA-.08f,f)*(1-let);for(int i:{0,1}){V q=p+V{-.02f,i?.03f:-.03f,i?-.085f:.085f};h.wp[i]=mix(handAt(h,HF,i),q-V{.125f,0,0},hw);h.wh[i]=true;}h.lean+=.2f*hw;h.crouch+=.3f*hw;h.talk=.6f*hw*s(CA,CA+.2f,f);D.open=w;}
 // front kick
 {float r=rec(f,KK,.07f,.5f);v.lean+=.55f*r;v.crouch+=.2f*r;v.nod+=.2f*r;if(r>0){v.hand[0]=mix(v.hand[0],V{-.3f,.95f,.55f},r);v.hand[1]=mix(v.hand[1],V{.3f,.95f,.55f},r);}
  if(f>KK-.25f&&f<KK+.4f){float w=stk(f,KK,.17f,.08f,.25f);h.lean-=.42f*w;h.crouch*=1-w*.8f;h.foot[0]=mix(h.foot[0],V{-.14f,.12f,-.02f},w);V cm=mix(V{.14f,.50f,.28f},h.foot[1],w);if(f<KK)h.foot[1]=mix(h.foot[1],cm,s(KK-.25f,KK-.12f,f));footTo(h,HF,1,onChest(v,VF,0,.16f,.275f),w,{1,.05f,0});h.talk=w;}}
 // flying kick to the head, and he goes through the crates
 h.hop+=.72f*pulse(FC-.34f,FC-.02f,FC+.06f,FC+.42f,f);
 if(f>FC-.36f&&f<FC+.45f){float w=stk(f,FC,.17f,.05f,.25f),q=s(FC-.34f,FC-.1f,f)*(1-s(FC+.15f,FC+.4f,f));h.lean-=.55f*q;h.crouch*=1-q;h.hand[0]=mix(h.hand[0],V{-.5f,1.0f,-.1f},q);h.hand[1]=mix(h.hand[1],V{.45f,.95f,.0f},q);h.foot[0]=mix(h.foot[0],V{-.14f,.42f,.05f},q);h.foot[1]=mix(h.foot[1],V{.13f,.62f,.34f},q*(1-w));footTo(h,HF,1,onHead(v,VF,0,-.04f,.30f),w,{1,.25f,0});h.talk=w;}
 if(f>FC&&f<19.7f){float q=sat((f-FC)/(CR-FC)),lie=s(FC,CR,f)*(1-s(18.3f,19.0f,f));v.fall=-1.32f*lie;v.nod=-.5f*s(FC,FC+.08f,f)*(1-s(CR,CR+.3f,f));v.hop=f<CR?.55f*sinf(pi*q)+.25f*q:.25f*(1-s(CR,CR+.2f,f))+.24f*lie;v.crouch*=1-lie;v.lean*=1-lie;v.hand[0]=mix(v.hand[0],V{-.62f,1.3f,.2f},lie);v.hand[1]=mix(v.hand[1],V{.62f,1.35f,.2f},lie);v.foot[0]=mix(v.foot[0],V{-.2f,.14f,.18f},lie);v.foot[1]=mix(v.foot[1],V{.2f,.14f,.02f},lie);}
 if(f>18.3f&&f<19.7f){D.spread=s(18.8f,19.2f,f);D.open=s(18.9f,19.1f,f);v.hand[0]=mix(v.hand[0],V{-.6f,.95f,.15f},D.spread);v.hand[1]=mix(v.hand[1],V{.6f,.95f,.15f},D.spread);v.turn=mix(v.turn,-.5f,D.spread);v.lean=-.1f*D.spread;}
 // both run, fist meets fist
 if(f>19.7f&&f<CL-.1f){for(Act*a:{&h,&v}){a->ft[0]=a->ft[1]=false;a->walk=frac((f-19.7f)*2.5f);a->lean=.35f;a->crouch=.25f;}D.spread=.5f;}
 if(f>CL-.45f&&f<CL+1.15f){float let=s(CL+.95f,CL+1.1f,f),w=(f<CL?stk(f,CL,.18f):1-let),wd=s(CL-.45f,CL-.18f,f)*(f<CL?1:0);V C{.5f*(h.at.x+v.at.x)-.055f,1.36f,0};C.y+=.01f*sinf(RT*47);
  h.twist+=.45f*w-.45f*wd*(1-w);v.twist+=.45f*w-.45f*wd*(1-w);h.lean=mix(h.lean,.30f,w);v.lean=mix(v.lean,.16f,w);h.hand[1]=mix(h.hand[1],V{.34f,1.0f,-.2f},wd);v.hand[1]=mix(v.hand[1],V{.34f,1.1f,-.2f},wd);fistTo(h,HF,1,C,w,{1,.12f,0});fistTo(v,VF,1,C,w,{-1,-.05f,0});h.talk=w;D.open=w;}
 if(f>CL+.95f&&f<JW){float q=s(CL+.95f,CL+1.1f,f);v.hand[1]=mix(v.hand[1],V{.6f,1.5f,.0f},q);v.lean-=.2f*q;}
 punch(0,JW,onHead(v,VF,-.02f,-.13f,.225f),{1,.45f,0},.06f);punch(1,G3,onChest(v,VF,0,.20f,.222f),{1,0,0});
 punch(1,FI,onChest(v,VF,0,.36f,.212f),{1,.12f,0},.16f);
 if(f>FI){float q=sat((f-FI)/(GR-FI)),lie=s(FI,GR,f);v.fall=-1.42f*lie;v.hop=f<GR?.9f*sinf(pi*q)*(1-.2f*q)+.24f*q:.24f+.10f*abs(sinf((f-GR)*9))*expf(-(f-GR)*6);v.crouch*=1-lie;v.lean*=1-lie;v.hand[0]=mix(v.hand[0],V{-.62f,1.3f,.25f},lie);v.hand[1]=mix(v.hand[1],V{.62f,1.35f,.25f},lie);v.foot[0]=mix(v.foot[0],V{-.2f,.14f,.18f},lie);v.foot[1]=mix(v.foot[1],V{.2f,.14f,.02f},lie);}
 if(f>FI+.5f){float q=s(FI+.7f,FI+1.3f,f);h.crouch=mix(h.crouch,.0f,q);h.lean=mix(h.lean,0.f,q);h.hand[0]=mix(h.hand[0],V{-.27f,.74f,.17f},q);h.hand[1]=mix(h.hand[1],V{.27f,.74f,.17f},q);h.foot[0]=mix(h.foot[0],V{-.18f,.12f,.03f},q);h.foot[1]=mix(h.foot[1],V{.18f,.12f,-.03f},q);h.turn=mix(h.turn,.35f,q);h.mood=mix(h.mood,.7f,q);}
 if((f>FC+.35f&&f<18.5f)||f>FI+.4f){D.spread=1.01f;}
 D.n=f<CL?3:f<FI?2:0;D.glow=f<2.6f?0:max(pulse(3.0f,3.6f,4.4f,4.6f,f),max(pulse(11.6f,12.0f,CA,CA+1.2f,f),max(pulse(CL-.9f,CL-.2f,CL+.9f,CL+1.1f,f),pulse(FI-.6f,FI-.25f,FI+.1f,FI+.3f,f)*1.6f)));
 for(const char*n:{"gut1","gut2","chin","kick","face","jaw","gut3","final"}){float T=F_(n);if(f>=T&&f<T+.3f)D.hurt=true,D.open=.8f;}if((f>FC&&f<18.4f)||f>FI)D.hurt=true;
 for(const char*n:{"back","rick"}){float T=F_(n);if(f>=T&&f<T+.5f)h.open=0,h.talk=.7f;}
 return D;}
V contact(const char*n){float T=F_(n);Duo D=pose(T+.0004f);auto is=[&](const char*q){return !strcmp(n,q);};if(is("block")||is("back")||is("catch"))return D.v.wp[1]+V{-.17f,0,0};if(is("gut2")||is("jaw"))return D.h.wp[0]+V{.135f,.03f,0};if(is("kick")||is("face")){return is("kick")?onChest(D.v,VF,0,.16f,.235f):onHead(D.v,VF,0,-.04f,.27f);}if(is("rick"))return{-2.45f,1.0f,0};if(is("crate"))return{2.5f,.7f,0};if(is("land"))return{0,.05f,0};if(is("ground"))return{4.5f,.1f,0};return D.h.wp[1]+V{.135f,.02f,0};}
void star(Stage&d,V c,float u,V col,float k){if(u<0||u>.22f)return;V e=norm(C.eye-c);c+=e*.45f;M B=orient(e);float g=.65f+.35f*s(0,.06f,u),th=1-s(.10f,.22f,u);for(int i=0;i<14;i++){float a=tau*i/14+.2f,l=(i%2?.98f:.72f)*k*g;V q=B*V{cosf(a),sinf(a),0};d.solid(BRIGHT,c+q*(.34f*k+.5f*k*s(.05f,.22f,u)),c+q*(l+.5f*k*s(.05f,.22f,u)),.035f*k*th,i%2?col:V{262,262,250},.002f,6);}}
void crate(Stage&d,V p,float k,M B={}){V w=rgb(0xb9783f);d.box(WOOD,p,gray(.27f*k),w*.8f,B);for(int z:{-1,1})for(int i=-1;i<2;i++)d.box(WOOD,p+B*V{0,i*.18f,z*.275f}*k,V{.28f,.07f,.015f}*k,w*(1+.08f*i),B);for(int z:{-1,1})for(int x:{-1,1})d.box(WOOD,p+B*V{x*.245f,0,z*.29f}*k,V{.035f,.29f,.015f}*k,w*.7f,B);}
const V CP[5]={{2.55f,.29f,.15f},{3.15f,.29f,-.1f},{2.6f,.85f,.1f},{3.2f,.85f,-.1f},{2.85f,1.38f,.0f}};
void street(Stage&d,float L,float f,float t){city(d,L);float cr=f-F_("crate");if(f>4.4f||f<2.6f)rick(d,{-3.2f+.03f*sinf(t*60)*rec(f,F_("rick"),.02f,.3f),.05f*rec(f,F_("rick"),.05f,.25f),-.05f},true);
 if(cr<0)for(int i=0;i<5;i++)crate(d,CP[i],i==4?.9f:1,ry(i*.2f));
 else for(int i=0;i<34;i++){V p=CP[i%5]+V{bipolar(i*3),bipolar(i*5),bipolar(i*7)}*.24f,vl{1.2f+2.6f*rnd(i*9),1.5f+3.2f*rnd(i*11),1.7f*bipolar(i*13)};float fl=(vl.y+sqrtf(vl.y*vl.y+19.6f*p.y))/9.8f,q=min(cr,fl);V x=p+vl*q-Y*(4.9f*q*q);x.y=max(.03f,x.y);M B=ry(i+q*5*bipolar(i*17))*rx(q<fl?q*9:0)*rz(q<fl?q*6*bipolar(i):0);d.box(WOOD,x,V{.26f-.1f*rnd(i*19),.022f,.055f},rgb(0xb9783f)*(.75f+.4f*rnd(i*21)),B);}}
bool says(const char*w,float t){for(int i=0;i<NQ;i++)if(!strcmp(WHO[i],w)&&t>=Q[i]-.05f&&t<=QE[i]+.08f)return true;return false;}
void film(Stage&d,float t){RT=t>90?1:t;float f=toF(t),u;CAPS[0].clear();CAPS[1].clear();capId=-1;
 if(t>90){setPlain(rgb(0xff5a1f));Duo D=pose(F_("face")+.0004f);speed(d,{-.85f,1.6f,-2.2f},2,rgb(0xffb13a),1.0f);Body hb=hero(d,D.h,3,1.2f,1.1f,1);vill(d,D.v,1,.5f,.9f,true);cam({-1.4f,1.0f,5.6f},{-.95f,1.5f,0},2.45f,.0f);star(d,contact("face"),.03f,YE,.8f);return;}
 Duo D=pose(f);const float CLt=F_("clash"),FI=F_("final");
 int k=shot(f,{0,2.6f,4.4f,5.55f,6.95f,8.0f,9.0f,10.05f,11.1f,12.6f,13.72f,14.95f,15.85f,16.48f,18.3f,19.7f,20.75f,21.95f,23.0f,23.6f+.12f,25.2f,27.2f},u);
 float L=f<1.2f?1-s(.2f,1.1f,f):f>25.2f?s(25.4f,26.8f,f):.04f;
 float ex=0;V eye{0,1.2f,6},to{0,1.2f,0};float w=3,roll=0;V mid{(D.h.at.x+D.v.at.x)*.5f,1.2f,0};bool showH=true,showV=true;
 switch(k){
 case 0:showH=false;eye={.3f,.7f,6.5f};to={0,1.55f,0};w=3.9f-.25f*u;break;
 case 1:{showV=false;D.h=Act{};D.h.turn=.25f;guard(D.h,t);D.h.brow=-.9f;D.h.mood=-.2f;D.h.hand[1]=V{.34f,1.34f+.0f*u,.42f};D.h.at={-1.5f,0,0};D.n=u>.4f?u>.7f?u>1.0f?3:2:1:0;eye={-1.2f,1.3f,3.6f};to={-1.42f,1.24f,0};w=1.35f-.12f*u;break;}
 case 2:D.h.at.x=-1.15f;D.v.at.x=1.15f+min(0.f,0.f);D.v.walk=-1;D.v.ft[0]=D.v.ft[1]=true;D.spread=.8f;eye={0,.8f,6.5f};to={0,1.3f,0};w=3.9f-.15f*u;break;
 case 3:eye={2.4f,1.25f,5.2f};to={mid.x+.1f,1.25f,0};w=f<6.0f?3.1f:2.7f;break;
 case 4:eye={-2.3f,1.3f,5.2f};to={mid.x+.05f,1.2f,0};w=2.45f;break;
 case 5:eye={-.6f,.75f,5.6f};to={mid.x,1.45f,0};w=2.75f;roll=.05f;break;
 case 6:eye={1.9f,1.3f,5.4f};to={min(mid.x,.55f),1.25f,0};w=2.8f;break;
 case 7:eye={-.8f,1.2f,6};to={-2.35f,1.1f,0};w=3.2f;break;
 case 8:showV=false;eye={-.6f,1.0f,4.2f};to={-2.2f,mix(.75f,1.12f,s(11.7f,12.5f,f)),0};w=1.75f;break;
 case 9:eye={.3f,1.1f,6};to={mix(-1.1f,-1.45f,s(0,1,u)),1.25f,0};w=3.3f;break;
 case 10:eye={-.2f,1.35f,5};to={mid.x-.05f,1.35f,0};w=2.15f-.25f*min(u,1.f);roll=.03f*sinf(u*6);break;
 case 11:eye={-2.9f,1.1f,5.6f};to={mid.x,1.15f,0};w=2.7f;break;
 case 12:eye={-1.5f,.8f,6};to={mix(-1.1f,-.75f,u),1.55f,0};w=2.9f;roll=-.05f;break;
 case 13:eye={1.2f,1.0f,6.4f};to={2.65f,1.05f,0};w=3.7f;showH=f<16.6f;break;
 case 14:eye={1.2f,.7f,5.2f};to={1.95f,1.35f,0};w=2.9f-.25f*u;showH=false;break;
 case 15:eye={0,1.0f,7};to={0,1.25f,0};w=mix(4.9f,3.4f,s(0,1.0f,u));break;
 case 16:eye={.2f-.5f*u,1.2f,5.6f};to={mid.x,1.35f,0};w=2.75f-.25f*min(1.f,u);break;
 case 17:eye={-1.9f,1.1f,5.4f};to={mid.x+.05f,1.4f,0};w=2.6f;break;
 case 18:eye={2.3f,1.2f,5.2f};to={mid.x,1.3f,0};w=2.35f-.2f*u;break;
 case 19:eye={2.4f,1.0f,6.6f};to={tk(f,{{FI,.8f},{FI+.7f,3.7f},{FI+1.4f,4.5f}}),1.1f,0};w=3.7f;break;
 case 20:{eye={-.3f,.9f,6.4f};to={1.15f,1.35f,0};w=3.7f+.15f*u;D.v.at={.95f,0,-1.5f};break;}
 }
 if(k==21){Act a=D.h;u=u;city(d,1);W.discR=0;float op=s(1.0f,1.5f,u);V c{.2f,7.6f,-8};float R=1.45f+.05f*talk("M",t);if(says("M",t))op*=1-.18f*talk("M",t);d.ell(BRIGHT,c-Z*.3f,gray(R*1.02f),V{262,246,196},{},60);d.ell(BRIGHT,c,gray(R),rgb(0xf6e2a0),{},60);
  if(op>.03f){d.ell(INK,c+Z*(R*.86f),{1.12f,.74f*op,.50f},rgb(0x2a0b3a),{},40);d.ell(BRIGHT,c+Z*(R*.93f),{1.02f,.65f*op,.50f},rgb(0xff5a3c),{},40);float lx=.25f*s(1.9f,2.05f,u)-.1f;d.ell(INK,c+V{lx,-.1f*op,R+.44f},{.16f,.56f*op,.06f},rgb(0x1a0620),{},24);d.ell(BRIGHT,c+V{lx-.17f,.25f*op,R+.49f},gray(.07f),V{262,262,262},{},10);}
  a.at={0,0,.2f};a.turn=pi;a.nod=-.35f;hero(d,a,0,0,t);float z=s(.15f,1.0f,u);cam({0,1.3f,8},mix(V{0,1.9f,0},V{.15f,5.6f,-4},z),mix(3.0f,3.9f-.15f*max(0.f,u-1),z));return;}
 float push=0;for(auto&h:HT)if(h.n[0]=='#'){float q=since(h.n,t);if(q>=0&&q<h.h)push=q/h.h;if(q>=h.h&&f<h.f+.001f)push=1;}
 {float q=0;for(auto&h:HT)if(h.n[0]=='#'){float z=since(h.n,t);if(z>=0&&z<h.h)q=sinf(pi*sat(z/h.h));}w*=1-.03f*q;}
 int ln=-1;float lu=0;{int i=0;for(auto&h:HT)if(h.n[0]=='#'){float z=since(h.n,t);if(z>=0&&z<h.h){ln=atoi(h.n+1);lu=z/h.h;}i++;}}
 bool fightHold=ln==6||ln==7||ln==9;
 if(says("H",t)){float m=talk("H",t);D.h.talk=m;D.h.nod+=.07f*sinf(t*6.5f)*(.4f+m)-.03f;D.h.tilt+=.05f*sinf(t*3.7f);if(D.h.open<.5f)D.h.open=1;if(k==20)D.h.mood=.8f;}
 if(says("V",t)){float m=talk("V",t);D.open=m;D.v.nod+=.09f*sinf(t*6)*(.4f+m);D.v.tilt+=.06f*sinf(t*4.1f);if(k==0){D.v.hand[0].y+=.35f+.05f*sinf(t*7);D.v.hand[1].y+=.35f+.05f*sinf(t*7+1);D.v.hand[0].x-=.05f;D.v.hand[1].x+=.05f;}if(k==2){float q=s(0,.25f,since("#2",t));D.v.hand[1]=mix(D.v.hand[1],V{.25f,1.22f+.03f*sinf(t*8),.60f},q);}if(k==14)D.v.hand[1]=V{.48f,1.02f+.05f*sinf(t*8),.42f};}
 // the speaker gets the picture: a close-up on the face for the length of the line
 if(ln>=0&&ln<12&&ln!=1){bool H=!strcmp(WHO[ln],"H");Act&a=H?D.h:D.v;const Fig&fg=H?HF:VF;float tr=a.turn;
  if(!fightHold&&ln!=0&&ln!=8&&ln!=11){a.hand[0]=V{-.30f,.92f+.03f*sinf(t*5),.34f};a.hand[1]=V{.32f,.95f+.05f*sinf(t*6),.38f};if(ln==2||ln==4)a.hand[1]=V{.34f,1.04f+.04f*sinf(t*7),.52f};if(ln==4){showH=false;showV=true;}}
  if(ln==9)a.hand[0]=V{-.34f,.86f,.22f};
  if(abs(tr)>.9f){a.yaw+=H?-.62f:.62f;}
  Space hh=headOf(a,fg);float side=abs(tr)>.9f?(H?1.5f:-1.5f):.25f;to=hh.p-Y*(H?.17f:.24f);to.x+=abs(tr)>.9f?(H?.10f:-.12f):0;eye=to+V{side,-.10f,3.8f};w=(H?1.30f:1.75f)-.09f*lu;roll=(H?.02f:-.03f);if(ln==0)w=2.1f-.2f*lu;if(ln==11)w=1.6f-.1f*lu;}
 // camera shake on every hit
 for(auto&h:HT){if(h.n[0]=='#')continue;float q=since(h.n,t);if(q>=0&&q<.5f){float a=(!strcmp(h.n,"final")?.11f:!strcmp(h.n,"face")||!strcmp(h.n,"clash")?.075f:.045f)*expf(-q*8)*w/3;ex=a;to+=V{a*sinf(q*75),a*.8f*cosf(q*91),0};}}
 cam(eye,to,w,roll);
 float fq=since("final",t);bool flash=(fq>=0&&fq<.05f)||(since("clash",t)>=0&&since("clash",t)<.045f);
 if(fq>=0&&fq<.46f){setPlain(rgb(0x1a0f5a));speed(d,{.8f,1.35f,-2.5f},t,CY*.9f,1.0f);}else street(d,L,f,t);
 if(k==20){for(int i=0;i<30;i++){float q=frac(u*.5f+rnd(i));d.ell(BRIGHT,V{1.9f+bipolar(i*7)*.9f*(1+2*q),.3f+4*q,-.9f-2*q},gray(.05f*(1-q)+.012f),i%3?YE:CY,{},8);}}
 if(showH){capId=0;hero(d,D.h,D.n,D.glow,t);}if(showV){capId=1;vill(d,D.v,t,D.spread,D.open,D.hurt);}capId=-1;
 for(auto&h:HT){if(h.n[0]=='#')continue;float q=since(h.n,t);if(q<0||q>1)continue;V c=contact(h.n);bool big=!strcmp(h.n,"final")||!strcmp(h.n,"face")||!strcmp(h.n,"clash")||!strcmp(h.n,"chin");bool gnd=!strcmp(h.n,"land")||!strcmp(h.n,"ground")||!strcmp(h.n,"crate")||!strcmp(h.n,"rick");if(!gnd)star(d,c,q,big?CY:YE,big?.78f:.58f);else{dust(d,V{c.x,0,.2f},q,1.5f);}}
 if(f>6.3f&&f<6.7f)dust(d,{D.h.at.x-.1f,0,.1f},f-6.3f,.7f);
 if(f>CLt&&f<CLt+.95f){V c=D.h.wp[1]+V{.135f,.02f,0};sparks(d,c+Z*.2f,t,.8f,10);for(int i=0;i<2;i++)bolt(d,c+V{i?.12f:-.12f,.16f,-.1f},c+V{i?.9f:-.9f,1.5f,-.4f},t,.018f,i*50);}
 if(fq>=0&&fq<.6f){V c=contact("final");sparks(d,c+Z*.1f,t,1.0f,10);bolt(d,c+V{0,3.2f,-1.3f},c+V{0,-1.3f,-1.3f},t,.045f,7);}
 if(f>FI+.05f&&f<FI+.7f)sparks(d,D.v.at+V{.3f,1.0f+D.v.hop,.3f},t,.9f,14);
 if(D.glow>.3f&&f>11&&f<13.5f)bolt(d,{D.h.at.x-.55f,2.6f,-.4f},{D.h.at.x-.4f,.1f,-.4f},t,.025f,3);
}
#ifdef CHECK
float segd(Cap a,Cap b){float m=1e9;for(int i=0;i<=12;i++)for(int j=0;j<=12;j++)m=min(m,len(mix(a.a,a.b,i/12.f)-mix(b.a,b.b,j/12.f)));return m-a.r-b.r;}
int check(){Stage d('c',54,96);look=NIGHT;for(int i=0;i<int(TOTAL*24);i++){float t=i/24.f;d.frame=t;MISS=0;d.verts.clear();d.faces.clear();film(d,t);float w=9;const char*p="",*q="";for(auto&a:CAPS[0])for(auto&b:CAPS[1]){float x=segd(a,b);if(x<w)w=x,p=a.n,q=b.n;}if(toF(t)>5.5f&&toF(t)<25&&(w<-.03f||MISS>.02f))printf("f%.2f pen %.3f %s/%s miss %.3f\n",toF(t),w,p,q,MISS);}
 for(auto&h:HT){if(h.n[0]=='#')continue;Duo D=pose(h.f+.0004f);MISS=0;pose(h.f+.0004f);d.verts.clear();d.faces.clear();CAPS[0].clear();CAPS[1].clear();capId=0;hero(d,D.h,0,0,1);capId=1;vill(d,D.v,1,0,0);float w=9;const char*p="",*q="";for(auto&a:CAPS[0])for(auto&b:CAPS[1]){float x=segd(a,b);if(x<w)w=x,p=a.n,q=b.n;}printf("HIT %s gap %.3f %s/%s short %.3f\n",h.n,w,p,q,MISS);}return 0;}
#endif
