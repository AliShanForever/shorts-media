#include "kit.hpp"
#include "cov.talk.hpp"
#include "cov.fight.hpp"
#include "fightkit.hpp"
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

void brute(Act&a,float t){guard(a,t);a.hand[0]={-.50f,.90f+.012f*sinf(t*3),.20f};a.hand[1]={.50f,.90f+.012f*sinf(t*3+1),.20f};a.crouch=.16f+.03f*sinf(t*3);a.lean=.06f;a.foot[0]={-.20f,.12f,.16f};a.foot[1]={.22f,.12f,-.16f};}
void crate(Stage&d,V p,float k,M B={}){V w=rgb(0xb9783f);d.box(WOOD,p,gray(.27f*k),w*.8f,B);for(int z:{-1,1})for(int i=-1;i<2;i++)d.box(WOOD,p+B*V{0,i*.18f,z*.275f}*k,V{.28f,.07f,.015f}*k,w*(1+.08f*i),B);for(int z:{-1,1})for(int x:{-1,1})d.box(WOOD,p+B*V{x*.245f,0,z*.29f}*k,V{.035f,.29f,.015f}*k,w*.7f,B);}
#include "cov.more.hpp"
// cut-outs for covers: each number is one piece, drawn on a flat grey given by KEY, so that film.py can cut it out exactly
Body reach_(Stage&d,float n,float gl){Act a;a.turn=-.10f;a.brow=1.3f;a.mood=-.9f;a.talk=1.f;a.tilt=-.13f;a.nod=.06f;a.yaw=.06f;a.lean=.20f;a.hand[0]=V{-.52f,.95f,.02f};a.wh[1]=true;a.wp[1]={.335f,1.36f,.50f};a.look={0,-.1f};
 return hero(d,a,int(n),gl,1.1f);}
void ice(Stage&d,V p,V q,float r){d.solid(GLAZE,p,q,r,rgb(0xbfeaff),.004f,9);}
void film(Stage&d,float t){const char*k=getenv("KEY");float g=k?atof(k):120;setPlain(V{g,g,g});W.sun={-.5f,.75f,.55f};RT=1.1f;int n=int(t+.01f)-100;capId=-1;if(more(d,n))return;
 if(n==0){reach_(d,2,0);cam({.12f,1.12f,1.75f},{.10f,1.27f,0},1.14f,-.08f);}
 if(n==1){Act a;a.nod=.10f;a.tilt=.06f;a.lean=.1f;a.wh[0]=a.wh[1]=true;a.wp[0]={-.62f,1.62f,.72f};a.wp[1]={.62f,1.62f,.72f};vill(d,a,1,1.f,1.f);cam({0,1.75f,4},{0,1.90f,0},2.35f);}
 if(n==2){Act a;brute(a,1);a.turn=0;a.lean=.30f;a.nod=.25f;a.wh[0]=true;a.wp[0]={-.62f,1.55f,.95f};a.hand[1]=V{.62f,1.70f,.35f};a.look={-.1f,-1.f};golem(d,a,1,1.2f,1.1f,0);cam({0,.75f,2.7f},{0,1.90f,0},1.95f);}
 if(n==3){Act a;guard(a,1);a.turn=pi-.5f;a.nod=-.35f;a.hand[1]=V{.50f,1.25f,.25f};hero(d,a,0,0,1.1f);cam({0,1.0f,5},{0,1.02f,0},2.2f);}
 if(n==4){Fig f=SHERU();f.shades=false;f.hat=CAP;f.hatC=rgb(0xe8323c);f.skin=rgb(0x8fc3e0);f.muz=rgb(0xdff2ff);Act a;a.at={0,0,0};a.brow=1.3f;a.talk=1;a.mood=-.3f;a.tilt=.07f;a.nod=-.05f;a.look={0,.45f};a.hand[0]=V{-.46f,1.20f,.34f};a.hand[1]=V{.46f,1.20f,.34f};Body b=person(d,f,a);Space h{b.head.p,b.head.B};float S=f.size;
  for(int i=0;i<15;i++){float q=pi*(.5f+(i+.5f)/15)*1.f+pi*.5f;q=pi+pi*(i+.5f)/15;V p=h(V{.50f*cosf(q),.10f+.34f*sinf(q),.06f}*S);ice(d,p,p-Y*((.16f+.16f*rnd(i*7))*S),.040f);}
  for(int i=0;i<5;i++){V p=h(V{-.14f+.07f*i,-.035f-.012f*abs(i-2),.36f}*S);if(i==2)ice(d,p,p-Y*(.10f*S),.022f);}for(int s_:{-1,1})for(int i=0;i<3;i++){V p=h(V{s_*(.07f+.045f*i),.165f,.325f-.02f*i}*S);ice(d,p,p-Y*(.05f*S),.014f);}
  for(int i=0;i<6;i++){V p=h(V{-.16f+.064f*i,-.245f-.02f*(i%2),.33f}*S);ice(d,p,p-Y*((.07f+.08f*rnd(i*3))*S),.020f);}
  // his glasses are flying off
  Space g{h(V{.34f,.60f,.34f}*S),rz(-.55f)*rx(-.3f)*ry(.2f)};for(int s_:{-1,1}){d.ell(GLAZE,g(V{s_*.125f,0,0}*S),V{.11f,.075f,.03f}*S,rgb(0x15131a),g.B,24);d.solid(BRIGHT,g(V{s_*.125f-.05f,-.02f,.03f}*S),g(V{s_*.125f-.01f,.04f,.03f}*S),.010f,V{235,240,255},-1,8);d.solid(METAL,g(V{s_*.23f,.01f,0}*S),g(V{s_*.24f,.02f,-.30f}*S),.013f,rgb(0x15131a),-1,8);}d.solid(METAL,g(V{-.03f,.01f,0}*S),g(V{.03f,.01f,0}*S),.015f,rgb(0x15131a),-1,8);
  cam({0,1.45f,2.2f},{0,1.56f,0},1.36f,.03f);}
 if(n==5){// a bucket, upside down, water pouring
  Space o{{0,1.75f,0},rz(2.55f)};turn(d,METAL,o,rgb(0xe23b3b),{{-.30f,.26f,.26f},{.0f,.33f,.33f},{.30f,.40f,.40f},{.32f,.43f,.43f},{.34f,.40f,.40f},{.30f,.37f,.37f},{-.24f,.24f,.24f},{-.24f,.01f,.01f}},40,20);d.ring(METAL,o(V{0,.05f,0}),o.B*rx(pi/2),.345f,.02f,rgb(0xffd23f),40,8);
  cam({0,1.75f,4},{0,1.75f,0},1.5f);}
 if(n==6){Fig f;f.kind=RABBIT;f.skin=rgb(0xf6f0e8);f.muz=rgb(0xffffff);f.topC=rgb(0x1f9a7a);Act a;a.turn=.35f;a.mood=1;a.talk=.9f;a.open=.1f;a.tilt=-.15f;a.hand[0]=V{-.05f,.95f,.36f};a.hand[1]=V{.12f,1.38f,.42f};person(d,f,a);cam({0,1.3f,4},{0,1.35f,0},1.7f);}
 if(n==7){Fig f;f.kind=MONKEY;f.skin=rgb(0x8a5a34);f.muz=rgb(0xf0c890);f.topC=rgb(0xf2a72e);Act a;a.turn=-.35f;a.mood=1;a.talk=1;a.open=.1f;a.tilt=.15f;gest(a,"point",1);a.hand[1]=V{.1f,1.0f,.4f};a.hand[0]=V{-.62f,1.28f,.45f};person(d,f,a);cam({0,1.3f,4},{0,1.35f,0},1.7f);}
 if(n==8){// mountain of coins
  for(int i=0;i<1500;i++){float h=powf(rnd(i*3),1.6f),a=tau*rnd(i*5),r=(1-h)*1.55f*(.72f+.28f*rnd(i*7));V p{cosf(a)*r,2.45f*h+.05f*bipolar(i*9),sinf(a)*r*.9f};if(p.z<-.35f&&h<.7f)continue;M B=rx(pi/2+.55f*bipolar(i*11))*ry(.55f*bipolar(i*13));V c=rgb(0xffbe2e)*(.86f+.24f*rnd(i*17));d.solid(GOLD,p-B.z*.022f,p+B.z*.022f,.15f,c,-1,22);d.ring(GOLD,p+B.z*.024f,B,.122f,.010f,c*.8f,20,5);}
  cam({0,.9f,7},{0,1.2f,0},3.3f);}
 if(n==9){M B=ry(-.35f)*rx(.10f);V c{0,1,0};V cu=rgb(0xe08a4a);d.solid(GOLD,c-B.z*.07f,c+B.z*.07f,.80f,cu,-1,72);d.ring(GOLD,c+B.z*.07f,B,.72f,.035f,cu*.82f,72,10);
  d.solid(GOLD,c+B*V{-.02f,-.36f,.075f},c+B*V{-.02f,.40f,.075f},.085f,cu*1.12f,-1,20);d.solid(GOLD,c+B*V{-.02f,.40f,.075f},c+B*V{-.22f,.24f,.075f},.085f,cu*1.12f,.07f,20);d.solid(GOLD,c+B*V{-.24f,-.38f,.075f},c+B*V{.20f,-.38f,.075f},.085f,cu*1.12f,-1,20);cam({0,1,5},{0,1,0},1.8f);}
 if(n==10)for(int i=0;i<1;i++)d.ell(MATTE,{0,1,0},{.5f,.42f,.45f},rgb(0xa79fc4),rz(.4f),10,.26f);
 if(n==11)d.ell(MATTE,{0,1,0},{.5f,.30f,.45f},rgb(0xa79fc4),rz(-.5f)*ry(1),9,.30f);
 if(n==12){crate(d,{0,1,0},1.5f,ry(.6f)*rx(.5f));}
 if(n==13){M B=rz(.5f)*rx(.4f);d.box(WOOD,{0,1,0},V{.6f,.05f,.13f},rgb(0xb9783f),B);}
 if(n==14){Fig f;f.kind=CAT;f.skin=rgb(0x3a3560);f.muz=rgb(0x4a4470);f.topC=rgb(0x3a3560);f.inC=f.topC;f.pants=f.topC;f.shoe=f.topC;Act a;a.mood=.9f;a.brow=-.6f;a.tilt=.1f;person(d,f,a);cam({0,1.5f,4},{0,1.62f,0},1.0f);return;}
 if(n==15){for(int s_:{-1,1})d.solid(GLAZE,V{0,1,0}-Z*.03f,V{0,1,0}+Z*.03f,.01f,rgb(0xffffff),-1,6);d.box(MATTE,{0,1,0},{.62f,.27f,.012f},rgb(0x3fae5a),ry(.45f)*rx(-.35f)*rz(.15f));M B=ry(.45f)*rx(-.35f)*rz(.15f);d.box(MATTE,V{0,1,0}+B.z*.013f,{.56f,.22f,.004f},rgb(0xa8e6a0),B);d.ell(MATTE,V{0,1,0}+B.z*.016f,{.15f,.15f,.006f},rgb(0x3fae5a),B,26);}
 if(n>=10)cam({0,1,4},{0,1,0},1.7f);
 if(n==16||n==17){bulb(d,{0,.6f,0},1.2f,n==16);}
 if(n==18){// bundles of notes, stacked like a wall
  for(int r=0;r<9;r++)for(int i=0;i<5-(r>6);i++)for(int z=0;z<2;z++){V p{(i-2)*.40f+(r%2?.10f:-.06f)+.03f*bipolar(r*7+i),.10f+.165f*r,-.26f*z+.03f*bipolar(r*5+i*3)};M B=ry(.12f*bipolar(r*11+i*5+z));d.box(MATTE,p,{.185f,.072f,.115f},rgb(0x58b56b)*(.88f+.2f*rnd(r*13+i)),B);for(int q=0;q<4;q++)d.box(MATTE,p+B*V{0,-.05f+.033f*q,.1165f},{.184f,.004f,.001f},rgb(0x2f8a48),B);d.box(MATTE,p+V{0,.0015f,0},{.055f,.0735f,.1175f},rgb(0xfff2d0),B);}
  cam({0,1.5f,6},{0,.85f,0},2.4f);}
}
