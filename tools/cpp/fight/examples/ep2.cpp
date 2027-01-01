#include "kit.hpp"
#include "ep2.talk.hpp"
#include "ep2.fight.hpp"
#include "fightkit.hpp"
// Bijli Rani, episode 2: the moon sends a stone giant.
Fig STONE(){Fig f;f.moth=true;f.skin=rgb(0xbab4d2);f.top=TEE;f.topC=rgb(0xa09ac0);f.inC=rgb(0x7d76a0);f.pants=rgb(0x8a83ab);f.shoe=rgb(0x67608a);f.size=1.45f;f.body=1.35f;return f;}
const Fig GF=STONE();
Body golem(Stage&d,Act a,float t,float open,float eo,float crack){Body b=person(d,GF,a);float S=GF.size;V c=rgb(0xbab4d2),dk=rgb(0x746d96);Space h{b.head.p,b.head.B},ch{b.chest.p,b.chest.B};auto P=[&](V q){return h(q*S);};
 d.solid(CLOTH,ch(V{0,.48f,0}*S),h(V{0,-.15f,0}*S),.13f*S,dk,-1,10);
 d.ell(MATTE,P({0,.03f,-.01f}),V{.30f,.30f,.26f}*S,c,h.B,14,.16f);d.ell(MATTE,P({0,-.19f,.03f}),V{.24f,.13f,.21f}*S,c*.94f,h.B,12,.14f);
 for(int g:{-1,1}){d.ell(MATTE,ch(V{g*.34f,.47f,-.01f}*S),V{.17f,.15f,.16f}*S,c,ch.B*rz(g*.4f),10,.25f);d.ell(MATTE,ch(V{g*.20f,.50f,-.17f}*S),V{.14f,.12f,.11f}*S,c*.85f,ch.B*ry(g),9,.25f);int i=g>0;d.ell(MATTE,b.hand[i]-b.arm[i]*(.19f*S),gray(.115f*S),c*.96f,orient(b.arm[i]),10,.22f);
  if(g>0)d.ell(MATTE,P({.13f,.27f,-.06f}),V{.17f,.09f,.15f}*S,c*.88f,h.B*rz(-.4f),9,.28f);else d.ell(MATTE,P({-.25f,.10f,-.08f}),V{.10f,.15f,.13f}*S,c*.9f,h.B,9,.25f);}
 for(int i=0;i<5;i++)d.ell(INK,ch(V{(i%2?.14f:-.13f)+.07f*bipolar(i*3+1),.08f+.085f*i,(.232f-.07f*s(.36f,.5f,.08f+.085f*i))}*S),V{.030f+.012f*(i%3),.026f+.01f*(i%2),.012f}*S,dk*.8f,ch.B*ry(i%2?.5f:-.5f),12);
 // one eye
 float e=max(.10f,eo);V ec=P({0,.045f,.20f});d.ell(INK,ec,V{.165f,.135f*e+.012f,.085f}*S,rgb(0x2a0b3a),h.B,26);d.ell(BRIGHT,ec+h.B.z*(.016f*S),V{.142f,.113f*e,.080f}*S,rgb(0xff5a3c),h.B,26);if(e>.3f){d.ell(INK,ec+h.B*V{a.look.x*.03f,a.look.y*.02f,.088f}*S,V{.026f,.088f*e,.018f}*S,rgb(0x1a0620),h.B,16);d.ell(BRIGHT,ec+h.B*V{-.045f,.045f*e,.088f}*S,gray(.016f*S),V{262,262,262},{},8);}
 d.ell(MATTE,P({0,.185f-.05f*(a.brow<0),.20f}),V{.20f,.055f,.085f}*S,c*.8f,h.B,10,.2f);
 float o=.018f+.06f*sat(open);V m=P({0,-.185f,.205f});d.ell(INK,m,V{.125f,o+.012f,.055f}*S,rgb(0x1a0620),h.B,16);if(open>.08f)d.ell(BRIGHT,m+h.B.z*(.014f*S),V{.095f,o*.75f,.05f}*S,rgb(0xff9a3c),h.B,14);
 if(crack>0)for(int k=0;k<5;k++){float an=.5f+k*1.26f;V p=ec+h.B*V{.15f*cosf(an),.12f*sinf(an),.06f}*S;for(int j=0;j<3;j++){V q=p+h.B*V{cosf(an)*.055f+.03f*bipolar(k*7+j),sinf(an)*.055f+.03f*bipolar(k*9+j),-.03f}*(S*crack);d.solid(BRIGHT,p,q,.011f*S,rgb(0xff7a3c),.007f*S,6);p=q;}}
 return b;}
struct Trio{Act h,g,m;int n=0;float glow=0,sp=.15f,mo=0,go=0,eye=1,crack=0;bool mh=true;};
float AX[12];enum{xG1,xBL,xK1,xE1,xH2,xCA,xM1,xG5,xK2,xFN};
const float LA=F_("land"),G1=F_("g1"),G2=F_("g2"),G3=F_("g3"),SW=F_("swat"),FA=F_("fall"),BL=F_("block"),KN=F_("knee"),E1=F_("eye1"),H2=F_("hit2"),CA=F_("catch"),M1=F_("m1"),G5=F_("g5"),S2=F_("sw2"),K2=F_("kick"),FN=F_("final"),BU=F_("bump");
void brute(Act&a,float t){guard(a,t);a.hand[0]={-.50f,.90f+.012f*sinf(t*3),.20f};a.hand[1]={.50f,.90f+.012f*sinf(t*3+1),.20f};a.crouch=.16f+.03f*sinf(t*3);a.lean=.06f;a.foot[0]={-.20f,.12f,.16f};a.foot[1]={.22f,.12f,-.16f};}
void lying(Act&a,float q){a.fall=-1.40f*q;a.crouch*=1-q;a.lean*=1-q;a.hand[0]=mix(a.hand[0],V{-.60f,1.25f,.2f},q);a.hand[1]=mix(a.hand[1],V{.60f,1.3f,.2f},q);a.foot[0]=mix(a.foot[0],V{-.18f,.14f,.14f},q);a.foot[1]=mix(a.foot[1],V{.18f,.14f,.02f},q);}
Trio pose(float f){Trio D;Act&h=D.h,&g=D.g,&m=D.m;h.turn=pi/2-.12f;g.turn=-pi/2+.12f;m.turn=pi/2-.12f;h.brow=-.7f;h.mood=-.2f;g.brow=-1;guard(h,RT);brute(g,RT);guard(m,RT*.8f+2);
 h.at.x=tk(f,{{0,-1.2f},{4.7f,-1.2f},{G1,AX[xG1]},{SW,AX[xG1]},{FA,-1.95f},{FA+.5f,-2.3f},{BL,-2.3f},{BL+.4f,-2.5f},{11.15f,-2.5f},{KN,AX[xK1]},{KN+.22f,AX[xK1]},{E1,AX[xE1]},{E1+.25f,AX[xE1]},{13.4f,-2.1f},{H2,-2.1f},{H2+.55f,-3.0f},{17.0f,-3.0f},{17.55f,-2.55f},{18.75f,-2.55f},{G5,AX[xG5]},{G5+.25f,AX[xG5]},{20.35f,-.80f},{20.5f,-.80f},{K2,AX[xK2]},{K2+.5f,AX[xK2]+.05f},{21.7f,AX[xK2]+.05f},{21.71f,-1.2f},{22.5f,-1.2f},{FN,AX[xFN]},{FN+.75f,AX[xFN]+.35f},{25.1f,AX[xFN]+.35f},{25.11f,-.60f}});
 g.at.x=tk(f,{{0,1.4f},{6.6f,1.4f},{SW,1.05f},{9.4f,1.05f},{BL-.1f,AX[xBL]},{E1,AX[xBL]},{E1+.6f,AX[xBL]+.8f},{13.5f,AX[xBL]+.8f},{H2-.05f,AX[xH2]},{14.9f,AX[xH2]},{CA-.06f,AX[xCA]},{16.95f,AX[xCA]},{17.5f,.95f},{K2,.95f},{K2+.5f,1.55f},{22.4f,1.55f},{FN,1.45f}});
 m.at.x=tk(f,{{15.35f,-4.1f},{15.84f,-2.05f},{17.0f,-2.05f},{17.2f,-1.55f},{18.5f,-1.50f},{M1,AX[xM1]},{M1+.35f,AX[xM1]},{S2-.1f,AX[xM1]+.08f},{S2,AX[xM1]+.08f},{S2+.5f,-1.9f},{25.1f,-1.9f},{25.11f,.62f}});
 // ---- arrival
 {float q=sat((f-.9f)/(LA-.9f));if(f<2.6f){g.hop=f<LA?7*(1-q*q):0;float c=f<LA?0:1-s(LA+.25f,LA+.7f,f);g.crouch=mix(g.crouch,1.f,c);g.lean=.4f*c+.06f;g.nod=.4f*c;D.eye=f<LA?0:s(LA+.3f,LA+.6f,f);}}
 if(f<2.4f){h.nod=-.3f*(1-s(1.5f,LA,f));}
 // ---- her fists do nothing to stone
 if(f>4.7f&&f<G1-.2f){h.ft[0]=h.ft[1]=false;h.walk=frac((f-4.7f)*2.6f);h.lean=.3f;}
 h.crouch+=.12f*pulse(G1-.2f,G1-.05f,G3+.1f,G3+.3f,f);V gut{0,0,0};auto GC=[&](float x,float y){return onChest(g,GF,x,y,.252f);};
 strike(h,HF,1,f,G1,GC(0,.16f),{1,0,0},.05f);strike(h,HF,0,f,G2,GC(.0f,.18f),{1,0,0},.05f);strike(h,HF,1,f,G3,GC(0,.15f),{1,0,0},.05f);
 {float q=pulse(G3+.2f,G3+.35f,SW-.25f,SW-.1f,f);h.hand[1]=mix(h.hand[1],V{.22f,1.12f+.03f*sinf(RT*26),.42f},q);h.hand[0]=mix(h.hand[0],V{-.02f,1.06f,.44f},q);h.mood=mix(h.mood,-.9f,q);h.brow=mix(h.brow,.8f,q);g.nod=.35f*pulse(G1,G1+.3f,SW-.4f,SW-.2f,f);}
 // ---- swat
 auto big=[&](int i,float T,V p,V dir,float hold){float gg=i?1:-1,w=stk(f,T,.17f,hold,.35f),wd=s(T-.6f,T-.2f,f)*(f<T?1:0);if(f<T-.62f||f>T+hold+.4f)return;g.twist+=gg*(.42f*w-.5f*wd*(1-w));g.hand[i]=mix(g.hand[i],V{gg*.48f,1.25f,-.2f},wd);g.lean+=.16f*w;fistTo(g,GF,i,p,w,dir);D.go=max(D.go,w);};
 {float op=pulse(SW-.25f,SW-.05f,SW+.1f,SW+.3f,f);h.hand[0]=mix(h.hand[0],V{-.46f,1.0f,.05f},op);h.hand[1]=mix(h.hand[1],V{.46f,1.0f,.05f},op);h.lean-=.38f*op;h.nod-=.1f*op;
  V p=onChest(h,HF,0,.30f,.168f);if(f>SW){p.x=min(p.x,AX[xG1]+.2f);}big(1,SW,p,{-1,-.35f,0},.03f);}
 if(f>SW&&f<9.4f){float q=sat((f-SW)/(FA-SW)),lie=s(SW+.15f,FA,f)*(1-s(8.55f,9.0f,f));lying(h,lie);h.hop=(f<FA?.75f*sinf(pi*min(1.f,q))+.20f*q:.20f*(1-s(8.55f,9.0f,f))+.07f*abs(sinf((f-FA)*11))*expf(-(f-FA)*7));h.mood=-.8f;h.brow=.5f;if(f<8.5f)h.open=0;}
 // ---- the heavy punch on her guard
 if(f>9.4f&&f<BL-.2f){g.ft[0]=g.ft[1]=false;g.walk=frac((f-9.4f)*1.7f);}
 auto shield=[&](float T,float hold){float w=s(T-.5f,T-.15f,f)*(1-s(T+hold,T+hold+.25f,f));h.hand[0]=mix(h.hand[0],V{.10f,1.36f,.36f},w);h.hand[1]=mix(h.hand[1],V{-.10f,1.36f,.42f},w);h.lean+=.06f*w;return mix(handAt(h,HF,0),handAt(h,HF,1),.5f)+V{.125f,-.10f,0};};
 {h.crouch+=.55f*s(BL-.02f,BL+.15f,f)*(1-s(11.0f,11.2f,f));V p=shield(BL,.55f);if(f>BL-.65f&&f<11.4f){p.y+=.008f*sinf(RT*47)*(f>BL);big(1,BL,p,{-1,-.45f,0},.50f);}}
 // ---- kick to the knee, he drops, fist to the eye
 float kneel=s(KN+.02f,KN+.35f,f)*(1-s(E1+.25f,E1+.8f,f));
 {float w=stk(f,KN,.17f,.06f,.22f);if(f>KN-.25f&&f<KN+.3f){h.lean-=.40f*w;h.crouch=mix(h.crouch,.2f,w);h.hand[0]=mix(h.hand[0],V{-.46f,.95f,-.05f},w);h.hand[1]=mix(h.hand[1],V{.46f,.95f,-.05f},w);if(f<KN)h.foot[1]=mix(h.foot[1],V{.14f,.45f,.25f},s(KN-.25f,KN-.12f,f));Act g0=g;g0.crouch=min(g0.crouch,.2f);V k=kneeOf(g0,GF,0)+V{-.19f,.02f,0};h.foot[1].x=.13f;footTo(h,HF,1,k,w,{1,-.12f,0});h.talk=w;}}
 g.crouch=mix(g.crouch,1.f,kneel);g.lean+=.04f*kneel;g.hop-=.14f*kneel;g.foot[1]=mix(g.foot[1],V{.22f,.20f,-.34f},kneel);g.foot[0]=mix(g.foot[0],V{-.20f,.215f,.24f},kneel);if(kneel>0)g.ft[0]=g.ft[1]=true;
 {float r=rec(f,E1,.08f,.9f);g.lean-=.55f*r;g.nod-=.5f*r;D.eye=min(D.eye,1-.9f*pulse(E1,E1+.03f,E1+.5f,E1+.8f,f));if(f>E1)D.crack=1;float q=pulse(E1+.15f,E1+.35f,13.2f,13.45f,f);g.hand[0]=mix(g.hand[0],V{-.06f,1.56f,.44f},q);D.go=max(D.go,r);}
 h.hop+=.30f*pulse(E1-.2f,E1,E1+.06f,E1+.24f,f);strike(h,HF,0,f,E1,onHead(g,GF,0,.03f,.295f),{1,.35f,0},.07f);
 // ---- he knocks her down again
 {V p=shield(H2,.05f);if(f>H2-.65f&&f<H2+.5f){if(f>H2)p.x=min(p.x,-2.1f+.52f);big(0,H2,p,{-1,-.35f,0},.04f);}
  if(f>H2&&f<17.5f){float air=s(H2+.03f,H2+.2f,f)*(1-s(H2+.5f,H2+.75f,f)),sit=s(H2+.5f,H2+.85f,f)*(1-s(17.0f,17.5f,f));h.hop=.38f*sinf(pi*sat((f-H2)/.55f))-.22f*sit;h.lean=mix(h.lean,.35f,air);h.lean=mix(h.lean,-.10f,sit);h.crouch=mix(h.crouch,.9f,sit);V a0=h.foot[0],a1=h.foot[1];h.foot[0]=mix(mix(a0,V{-.17f,.34f,.42f},air),V{-.17f,.34f,.50f},sit);h.foot[1]=mix(mix(a1,V{.17f,.28f,.38f},air),V{.17f,.34f,.42f},sit);h.hand[0]=mix(h.hand[0],V{-.42f,.58f,.05f},sit);h.hand[1]=mix(h.hand[1],V{.30f,.75f,.42f},sit);h.mood=-.7f;h.brow=.5f;h.nod=-.22f*sit*s(15.0f,15.4f,f);}}
 // ---- the moth drops between them and catches the fist
 if(f<15.3f){m.at={-3.3f,0,-1.5f};m.turn=-pi/2+.12f;lying(m,1);m.hop=.24f;D.sp=1.01f;}else{D.mh=false;float q=sat((f-15.35f)/.49f);if(f<17)m.hop=1.75f*sinf(pi*q);if(f<15.9f)D.sp=.8f;
  if(f<17.2f){float let=s(16.9f,17.05f,f),w=(f<CA?stk(f,CA,.17f):1-let);V p{m.at.x+.60f,1.62f+.01f*sinf(RT*50),0};m.crouch=mix(m.crouch,.5f,s(CA,CA+.1f,f)*(1-let));if(f>CA-.7f){big(1,CA,p,{-1,-.02f,0},1.0f);if(f>16.9f){g.wp[1]=mix(g.wp[1],handAt(g,GF,1),let);}}
   float hw=s(CA-.25f,CA-.06f,f)*(1-let);for(int i:{0,1}){V q2=p+V{-.02f,i?.04f:-.04f,i?-.13f:.13f};m.wp[i]=mix(handAt(m,VF,i),q2-V{.155f,0,0},hw);m.wh[i]=true;}m.lean+=.14f*hw;}
  // he shoves the giant away, then hands her lights back
  {float q=s(17.25f,17.5f,f)*(1-s(18.45f,18.7f,f));m.turn=mix(pi/2-.12f,-pi/2+.12f,q);m.crouch=mix(m.crouch,.5f,q);if(q>.5f&&f<18.6f){float w=s(17.45f,17.65f,f)*(1-s(18.3f,18.45f,f));V wr{.5f*(h.at.x+m.at.x)-.05f,1.12f,0};h.hand[1]=mix(h.hand[1],V{.0f,1.12f,.45f},w);h.crouch=mix(h.crouch,.2f,w);V hp=handAt(h,HF,1);fistTo(m,VF,1,hp+V{.05f,.03f,.0f},w*.998f,{-1,0,0});}}}
 {float r=pulse(16.95f,17.1f,17.3f,17.6f,f);g.lean-=.35f*r;g.hand[0]=mix(g.hand[0],V{-.62f,1.3f,.2f},r);g.hand[1]=mix(g.hand[1],V{.62f,1.3f,.2f},r);}
 // ---- two against one
 if(f>18.6f){m.at.z=(-.50f-.55f*s(S2+.05f,S2+.5f,f))*(f<25.1f);if(f<25)h.at.z=.52f*(1-s(20.5f,20.9f,f));}
 if(f>18.5f&&f<M1-.2f){for(Act*a:{&m,&h}){a->ft[0]=a->ft[1]=false;a->walk=frac((f-18.5f)*2.5f);a->lean=.28f;}}else if(f>18.75f&&f<G5-.22f){h.ft[0]=h.ft[1]=false;h.walk=frac((f-18.5f)*2.5f);h.lean=.28f;}
 g.lean+=.16f*rec(f,M1,.06f,.3f)+.30f*rec(f,G5,.06f,.5f);g.crouch+=.2f*rec(f,M1)+.3f*rec(f,G5);
 strike(m,VF,0,f,M1,onChest(g,GF,-.14f,.22f,.238f),{1,0,0},.07f);strike(h,HF,1,f,G5,onChest(g,GF,.14f,.15f,.238f),{1,0,0},.07f);
 {float op=pulse(S2-.25f,S2-.05f,S2+.1f,S2+.3f,f);m.hand[0]=mix(m.hand[0],V{-.50f,.95f,.05f},op);m.hand[1]=mix(m.hand[1],V{.50f,.95f,.05f},op);V p=onChest(m,VF,0,.26f,.205f);if(f>S2)p.x=min(p.x,AX[xM1]+.34f);if(f>S2-.65f&&f<S2+.5f)big(0,S2,p,{-1,-.3f,0},.03f);float r=rec(f,S2,.08f,.6f);m.lean-=.28f*r;m.crouch+=.3f*r;if(f>S2&&f<S2+.6f)D.mh=true;}
 // ---- flying kick into the eye
 h.hop+=1.0f*pulse(K2-.42f,K2-.02f,K2+.06f,K2+.46f,f);
 if(f>K2-.4f&&f<K2+.45f){float w=stk(f,K2,.17f,.05f,.25f),q=s(K2-.34f,K2-.1f,f)*(1-s(K2+.15f,K2+.4f,f));h.lean-=.50f*q;h.crouch*=1-q;h.hand[0]=mix(h.hand[0],V{-.5f,1.0f,-.1f},q);h.hand[1]=mix(h.hand[1],V{.45f,.95f,.0f},q);h.foot[0]=mix(h.foot[0],V{-.14f,.42f,.05f},q);h.foot[1]=mix(h.foot[1],V{.13f,.62f,.34f},q*(1-w));footTo(h,HF,1,onHead(g,GF,0,.03f,.325f),w,{1,.15f,0});h.talk=w;}
 {float r=rec(f,K2,.08f,1.0f);g.lean-=.45f*r;g.nod-=.45f*r;g.hand[0]=mix(g.hand[0],V{-.66f,1.3f,.2f},r);g.hand[1]=mix(g.hand[1],V{.66f,1.3f,.2f},r);D.eye=min(D.eye,1-.9f*pulse(K2,K2+.03f,K2+.4f,K2+.8f,f));if(f>K2)D.crack=1.7f;D.go=max(D.go,r);}
 // ---- the last punch
 if(f>22.45f&&f<FN-.5f){h.ft[0]=h.ft[1]=false;h.walk=frac((f-22.45f)*2.6f);h.lean=.3f;}
 h.crouch+=.6f*pulse(FN-.66f,FN-.54f,FN-.48f,FN-.36f,f);h.hop+=1.12f*pulse(FN-.46f,FN,FN+.12f,FN+.62f,f);{float q=s(FN-.4f,FN-.2f,f)*(1-s(FN+.3f,FN+.55f,f));h.foot[0]=mix(h.foot[0],V{-.15f,.50f,-.12f},q);h.foot[1]=mix(h.foot[1],V{.15f,.34f,-.30f},q);}
 strike(h,HF,1,f,FN,onHead(g,GF,0,.045f,.30f),{1,.06f,0},.14f);
 // ---- friends
 if(f>25.1f){m.turn=-pi/2+.35f;h.turn=pi/2-.35f;h.mood=.7f;h.brow=.2f;h.crouch=m.crouch=.1f;h.lean=m.lean=0;h.foot[0]={-.17f,.12f,.05f};h.foot[1]={.17f,.12f,-.05f};m.foot[0]=h.foot[0];m.foot[1]=h.foot[1];h.hand[0]={-.27f,.74f,.17f};m.hand[0]={-.30f,.76f,.17f};h.hand[1]={.36f,.70f,.12f};m.hand[1]={.38f,.72f,.12f};
  float w=f<BU?stk(f,BU,.3f):1-s(BU+.25f,BU+.5f,f);V C_{.5f*(h.at.x+m.at.x)-.05f,1.22f,.18f};if(f>BU-.35f&&f<BU+.55f){fistTo(h,HF,1,C_,w,{1,.1f,.1f});fistTo(m,VF,1,C_,w,{-1,-.1f,.1f});}}
 D.n=f<17.8f?0:f<FN?3:0;D.glow=max(f>17.9f&&f<18.6f?1.f:0.f,max(pulse(G5-.5f,G5-.2f,G5+.1f,G5+.3f,f),max(pulse(K2-.5f,K2-.2f,K2+.1f,K2+.3f,f),pulse(22.0f,22.2f,FN+.1f,FN+.3f,f)*1.5f)));
 if(f>=SW&&f<SW+.5f)h.talk=.8f;
 return D;}
void solve(){static bool done=false;if(done)return;done=true;float T[]={G1,BL,KN,E1,H2,CA,M1,G5,K2,FN};float init[]={.4f,-.6f,-1.6f,-2.f,-.6f,-.8f,-.4f,.1f,0,.6f};for(int i=0;i<10;i++)AX[i]=init[i];for(int r=0;r<4;r++)for(int i=0;i<10;i++)for(int k=0;k<5;k++){SOLVE=&AX[i];pose(T[i]+.0004f);SOLVE=nullptr;}}
V contact(const char*n){if(!strcmp(n,"land"))return{1.4f,.05f,0};if(!strcmp(n,"fall"))return{-2.6f,.1f,0};LASTP={};pose(F_(n)+.0004f);return LASTP;}
void eyestone(Stage&d,V p,float op,float tk_){d.ell(MATTE,p,{.27f,.21f,.22f},rgb(0xbab4d2),rz(.2f),12,.2f);V e=p+V{0,.02f,.13f};if(op>.05f){d.ell(INK,e,{.165f,.13f*op+.01f,.11f},rgb(0x2a0b3a),{},24);d.ell(BRIGHT,e+Z*.016f,{.143f,.108f*op,.11f},rgb(0xff5a3c),{},24);d.ell(INK,e+V{.02f*sinf(RT*3),0,.118f},{.024f+.012f*tk_,.088f*op,.016f},rgb(0x1a0620),{},16);d.ell(BRIGHT,e+V{-.05f,.045f*op,.118f},gray(.016f),V{262,262,262},{},8);}else d.tube(INK,12,5,[&](float u){float x=u*2-1;return e+V{x*.12f,-.02f*(1-x*x),.10f-.03f*x*x};},rgb(0x4a4468),.008f);}
void film(Stage&d,float t){solve();RT=t>90?1:t;float f=toF(t),u;for(auto&c:CAPS)c.clear();capId=-1;
 if(t>90){setPlain(rgb(0x17b0a0));Trio D=pose(FN+.0004f);V c=LASTP;speed(d,c+V{0,0,-2.4f},2,rgb(0x6ff0dc),1.1f);D.g.at.x+=0;hero(d,D.h,3,1.3f,1.1f,1);golem(d,D.g,1,1,.9f,1.7f);cam({c.x-.9f,1.5f,5.6f},{c.x+.02f,1.92f,0},2.7f,.03f);star(d,c,.03f,YE,.9f);return;}
 Trio D=pose(f);int k=shot(f,{0,3.15f,4.6f,5.3f,6.85f,7.28f,8.62f,9.5f,11.05f,12.02f,13.45f,14.3f,15.05f,15.5f,16.98f,17.4f,18.6f,20.62f,21.72f,22.5f,FN+.02f,25.12f,27.5f},u);
 float L=f<1.2f?1:f<LA?mix(1.f,.35f,s(1.2f,LA,f)):f>FN+1?mix(.35f,1.f,s(FN+1,FN+2,f)):.35f;V eye{0,1.2f,6},to{0,1.2f,0};float w=3,roll=0;bool sH=true,sG=f<FN+.03f,sM=f<15.0f||f>15.34f;float mid=.5f*(D.h.at.x+D.g.at.x);
 switch(k){
 case 0:eye={0,.8f,7};to={.25f,mix(2.6f,1.45f,s(1.2f,LA+.1f,f)),0};w=4.5f;break;
 case 1:eye={-.9f,1.3f,3.8f};to={-1.15f,1.2f,0};w=1.5f;break;
 case 2:eye={-.9f,1.0f,6.4f};to={mid+.1f,1.35f,0};w=3.9f;break;
 case 3:eye={-1.5f,1.2f,5.8f};to={mid+.05f,1.4f,0};w=2.9f;break;
 case 4:eye={2.2f,1.3f,5.8f};to={mid-.05f,1.35f,0};w=3.2f;break;
 case 5:eye={-1.1f,1.0f,6.4f};to={D.h.at.x-.3f,1.05f,0};w=3.5f;break;
 case 6:eye={-1.2f,1.1f,5};to={-2.3f,1.0f,0};w=2.2f;break;
 case 7:eye={-1.2f,1.0f,6.3f};to={mix(-1.3f,-1.45f,s(0,1,u)),1.4f,0};w=3.6f;break;
 case 8:eye={-2.7f,.8f,5.8f};to={mid,1.1f,0};w=3.2f;break;
 case 9:eye={-2.3f,1.1f,5.8f};to={mid-.05f,1.4f,0};w=2.9f;roll=.04f;break;
 case 10:eye={-.2f,1.2f,6.2f};to={mid,1.35f,0};w=3.5f;break;
 case 11:eye={-2.0f,1.0f,6};to={-2.5f,1.1f,0};w=3.4f;break;
 case 12:eye={-3.0f,.45f,5.6f};to={D.g.at.x-.5f,1.5f,0};w=3.6f;roll=.06f;break;
 case 13:eye={-1.2f,1.0f,6.4f};to={-1.75f,1.55f,0};w=3.8f;break;
 case 14:eye={-.6f,1.1f,6.4f};to={-.8f,1.4f,0};w=4.1f;break;
 case 15:eye={-1.9f,1.3f,5.2f};to={-2.05f,1.25f,0};w=2.5f;break;
 case 16:eye={-1.3f,1.1f,6.4f};to={mix(-.6f,.15f,s(0,.6f,u)),1.4f,0};w=3.8f;break;
 case 17:eye={-.7f,.8f,6.2f};to={mid+.1f,1.75f,0};w=3.5f;roll=-.05f;break;
 case 18:eye={-.6f,1.2f,5};to={-1.1f,1.2f,0};w=1.9f;break;
 case 19:eye={-.6f,.8f,6.3f};to={mix(-.1f,.95f,s(0,.8f,u)),1.75f,0};w=3.6f;break;
 case 20:eye={.5f,1.0f,6.6f};to={.9f,1.35f,0};w=4.0f;break;
 case 21:eye={0,1.25f,6};to={.05f,1.25f,0};w=2.9f-.1f*min(1.f,u);break;
 case 22:eye={1.55f,.42f,3.2f};to={1.6f,.30f,.5f};w=1.25f-.10f*min(1.f,u);sH=sM=sG=false;break;}
 // ---- who is talking
 int ln=-1;float lu=0;for(auto&h:HT)if(h.n[0]=='#'){float z=since(h.n,t);if(z>=0&&z<h.h){ln=atoi(h.n+1);lu=z/h.h;}}
 float sH_=says("H",t),sV_=says("V",t),sG_=says("G",t);auto chat=[&](Act&a,float m){a.nod+=.07f*sinf(t*6.5f)*(.4f+m);a.tilt+=.05f*sinf(t*3.7f);};
 if(sH_){D.h.talk=talk("H",t);D.h.open=1;chat(D.h,D.h.talk);}if(sV_){D.mo=talk("V",t);chat(D.m,D.mo);}if(sG_){D.go=talk("G",t);chat(D.g,D.go);}
 bool hold=ln==4||ln==5||ln==7;
 if(ln==9){float q=sat(lu*1.15f);D.n=q<.25f?0:q<.5f?1:q<.75f?2:3;D.glow=q>.2f;}
 if(ln>=0&&ln<13){const char*wq=WHO[ln];Act&a=*wq=='H'?D.h:*wq=='V'?D.m:D.g;const Fig&fg=*wq=='H'?HF:*wq=='V'?VF:GF;bool side=abs(a.turn)>.9f;float sg=a.turn>0?1:-1;
  if(*wq=='H'&&(ln==1||ln==6||ln==10)){a.hand[0]=V{-.30f,.92f,.34f};a.hand[1]=ln==1?V{.30f,1.20f+.02f*sinf(t*5),.42f}:V{.32f,1.0f+.05f*sinf(t*6),.38f};}
  if(ln==2)a.nod+=.15f;
  if(ln!=9&&ln!=11&&ln!=12){if(side)a.yaw-=.62f*sg;Space hh=headOf(a,fg);to=hh.p-Y*(*wq=='H'?.17f:*wq=='V'?.24f:.32f);to.x+=side?.11f*sg:0;eye=to+V{side?1.5f*sg:.25f,-.10f,4.0f};w=(*wq=='H'?1.35f:*wq=='V'?1.8f:2.15f)*(1-.06f*lu);roll=.02f*sg;if(ln==0||ln==2)eye.y-=.5f;}
  else w*=1-.06f*lu;
  if(ln==0||ln==2)sH=ln==2;if(ln==8||ln==10)sM=false;}
 MOTHBROW=f>17.1f?(f>25?-.12f:.15f):.35f;
 for(auto&h:HT){if(h.n[0]=='#')continue;float q=since(h.n,t);if(q>=0&&q<.5f){float a=(!strcmp(h.n,"final")?.12f:!strcmp(h.n,"land")?.13f:!strcmp(h.n,"kick")||!strcmp(h.n,"swat")||!strcmp(h.n,"eye1")?.07f:!strcmp(h.n,"bump")?.0f:.045f)*expf(-q*7)*w/3;to+=V{a*sinf(q*75),a*.8f*cosf(q*91),0};}}
 cam(eye,to,w,roll);float fq=since("final",t);
 if(fq>=0&&fq<.52f){setPlain(rgb(0x1a0f5a));speed(d,LASTP=contact("final")+V{0,0,-2.5f},t,CY*.9f,1.1f);}else{city(d,L);if(k==0||k>=20)rick(d,{-3.2f,0,-1.6f},true);}
 if(f<LA){float q=sat((f-.9f)/(LA-.9f));if(f>.9f)for(int i=0;i<7;i++)d.ell(BRIGHT,V{1.4f+.3f*bipolar(i),D.g.hop+2.6f+.5f*i,-.2f},gray(.20f*(1-i/8.f)),i%2?YE:rgb(0xff7a3c),{},8);}
 // crater and debris from the landing
 if(f>LA&&f<9.5f){float q=f-LA;for(int i=0;i<14;i++){float a=tau*i/14;rock(d,V{1.4f+cosf(a)*(1.05f+.2f*rnd(i)),-.04f,sinf(a)*.7f-.1f},.35f+.35f*rnd(i*3),rgb(0x4a4878),i);if(q<1.2f){V v{cosf(a)*2.2f,3+2*rnd(i*5),sinf(a)*1.2f};V p=V{1.4f,.1f,0}+v*q-Y*(4.9f*q*q);if(p.y>0)d.ell(MATTE,p,gray(.07f+.05f*rnd(i)),rgb(0x6a6690),ry(q*9),8,.2f);}}}
 // the giant breaks apart
 if(f>=FN+.03f){float q=f-FN-.03f;for(int i=0;i<46;i++){V p0{1.45f+.5f*bipolar(i*3),.15f+2.4f*rnd(i*5),.35f*bipolar(i*7)};V v{1.6f*bipolar(i*9)+.9f,1.2f+2.8f*rnd(i*11),1.6f*bipolar(i*13)};float r=.07f+.17f*sq(rnd(i*15)),fl=(v.y+sqrtf(v.y*v.y+19.6f*p0.y))/9.8f,z=min(q,fl);V p=p0+v*z-Y*(4.9f*z*z);p.y=max(r*.6f,p.y);if(k==22&&p.z>.1f&&abs(p.x-1.6f)<.5f)p.z=-.5f;d.ell(MATTE,p,{r,r*.8f,r*.9f},rgb(0xbab4d2)*(.75f+.3f*rnd(i*17)),ry(i+z*6*bipolar(i*19)),9,.24f);if(q<.5f&&i%3==0)d.ell(BRIGHT,p0+v*(q*1.5f),gray(.05f*(1-q*2)),i%2?YE:CY,{},8);}
  if(k==22)eyestone(d,{1.6f,.19f,.5f},s(.35f,.65f,u),talk("M",t));}
 if(sH){capId=0;hero(d,D.h,D.n,D.glow,t);}if(sG){capId=1;golem(d,D.g,t,D.go,D.eye,D.crack);}if(sM){capId=2;vill(d,D.m,t,D.sp,D.mo,D.mh);}capId=-1;
 for(auto&h:HT){if(h.n[0]=='#')continue;float q=since(h.n,t);if(q<0||q>1)continue;V c=contact(h.n);bool gnd=!strcmp(h.n,"land")||!strcmp(h.n,"fall");bool bg=!strcmp(h.n,"final")||!strcmp(h.n,"kick")||!strcmp(h.n,"eye1")||!strcmp(h.n,"g5");if(gnd)dust(d,{c.x,0,.3f},q,!strcmp(h.n,"land")?3.f:1.4f);else star(d,c,q,bg?CY:YE,!strcmp(h.n,"bump")?.35f:bg?.78f:.55f);}
 if(ln==9&&lu>.12f){V a=D.m.wp[1],b=handAt(D.h,HF,1);for(int i=0;i<10;i++){float q=frac(t*1.4f+i*.1f);d.ell(BRIGHT,mix(D.m.at+V{-.1f,1.35f,.25f},b+Z*.1f,q)+V{.06f*sinf(i*4+t*6),.10f*sinf(q*pi),.1f},gray(.035f),i%3?YE:CY,{},8);}}
 if(fq>=0&&fq<.65f){V c=contact("final");sparks(d,c+Z*.1f,t,1.0f,10);bolt(d,c+V{0,2.6f,-1.3f},c+V{0,-2.0f,-1.3f},t,.045f,7);}
}
#ifdef CHECK
int check(){solve();printf("AX");for(float x:AX)printf(" %.2f",x);puts("");Stage d('c',54,96);look=NIGHT;const char*NM[]={"H","G","M"};
 auto worst=[&](const char*tag,float f0,float ms){for(int A=0;A<3;A++)for(int B=A+1;B<3;B++){float w=9;const char*p="",*q="";for(auto&a:CAPS[A])for(auto&b:CAPS[B]){float x=segd(a,b);if(x<w)w=x,p=a.n,q=b.n;}if(*tag=='H'?w<.30f:w<-.035f)printf("%s f%.2f %s%s %.3f %s/%s short %.3f\n",tag,f0,NM[A],NM[B],w,p,q,ms);}};
 for(auto&h:HT){if(h.n[0]=='#')continue;MISS=0;Trio D=pose(h.f+.0004f);float ms=MISS;d.verts.clear();d.faces.clear();for(auto&c:CAPS)c.clear();capId=0;hero(d,D.h,0,0,1);capId=1;golem(d,D.g,1,0,1,0);if(h.f>15){capId=2;vill(d,D.m,1,0,0);}printf("%s ",h.n);worst("HIT",h.f,ms);puts("");}
 for(float f=0;f<29;f+=.04f){RT=f;Trio D=pose(f);d.verts.clear();d.faces.clear();for(auto&c:CAPS)c.clear();capId=0;hero(d,D.h,0,0,1);if(f<FN){capId=1;golem(d,D.g,1,0,1,0);}if(f>15.35f){capId=2;vill(d,D.m,1,0,0);}worst("pen",f,0);}return 0;}
#endif
