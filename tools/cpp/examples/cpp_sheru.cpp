#include "kit.hpp"
#include "cpp_sheru.talk.hpp"
// PATTERN 1, characters: a new shot per line, talk() for lip-sync, gest() for hands, cam() per shot.
Fig khargosh(){Fig f;f.kind=RABBIT;f.skin=rgb(0xf6f0e8);f.muz=rgb(0xffffff);f.top=KURTA;f.topC=rgb(0xe2553f);f.inC=rgb(0xffe08a);f.pants=rgb(0xfff4e0);f.size=.72f;return f;}
const V KITE{.72f,2.3f,-.02f};
void kite(Stage&d,V p,float t){M B=rz(.25f+.06f*sinf(t*3));V q[4]={{0,.34f,0},{.25f,.04f,0},{0,-.34f,0},{-.25f,.04f,0}};V c[4]={rgb(0xffd23f),rgb(0xe8354a),rgb(0x2f9fd8),rgb(0x46b45a)};
 for(int i=0;i<4;i++)d.grid(SILK,4,4,[&](float u,float v){V e=mix(q[i],q[(i+1)%4],u)*v;return Vertex{p+B*(e+Z*.03f),c[i],e};});for(int i=0;i<5;i++)d.ell(SILK,p+V{.05f*sinf(t*4+i),-.42f-.11f*i,0},{.045f,.03f,.02f},c[i%4],{},8);}
void ladder(Stage&d,V p){for(int g:{-1,1})d.solid(WOOD,p+V{g*.2f,0,0},p+V{g*.15f,1.9f,-.35f},.032f,rgb(0xd9a05a),-1,8);for(int i=0;i<6;i++){float u=(i+.6f)/6.4f;d.solid(WOOD,p+V{-.19f,1.9f*u,-.35f*u},p+V{.19f,1.9f*u,-.35f*u},.024f,rgb(0xc08a48),-1,8);}}
void film(Stage&d,float t){float u;int k=shot(t,{0,Q[1]-.2f,Q[2]-.2f,QE[2]+.05f,Q[3]-.15f,Q[4]-.2f},u);
 setJungle(d,NOON,3);tree(d,{.95f,0,-1.25f},1.3f,5);kite(d,KITE,t);
 Act s_,b;s_.at={-.45f,0,.1f};b.at={.42f,0,.35f};s_.turn=.3f;b.turn=-.35f;s_.open=blink(t);b.open=blink(t,1);s_.talk=talk("S",t);b.talk=talk("K",t);s_.mood=.5f;b.mood=-.4f;b.brow=.7f;gest(s_,"rest",t);gest(b,"rest",t);bool show=true;
 switch(k){
 case 0:gest(b,"pointup",t);s_.nod=-.25f*s(1.2f,1.8f,u);s_.yaw=.3f*s(1.2f,1.8f,u);cam({.35f,1.35f-.05f*u,5.6f},{.15f,1.45f,0},2.75f-.05f*u);break;
 case 1:gest(s_,u<1.6f?"hips":"pointup",t);s_.mood=.7f;s_.tilt=.08f*sinf(t*5);cam({-.15f,1.5f,3.6f},{-.42f,1.5f,0},1.45f-.05f*u);break;
 case 2:{float j=s(.9f,1.5f,u);s_.crouch=.8f*pulse(0,.6f,1.7f,1.9f,u)+.12f*sinf(u*9);gest(s_,"rest",t);s_.hand[0]={-.42f,.55f,-.2f};s_.hand[1]={.42f,.55f,-.2f};s_.turn=.5f;gest(b,"cheer",t);b.mood=.9f;cam({-.2f,.85f,5},{-.1f,1.05f,0},2.3f-.12f*j);break;}
 case 3:{s_.at=V{-.45f,0,.1f}+V{1.25f,0,-.6f}*min(1.f,u*1.6f);s_.hop=max(0.f,1.75f*sinf(pi*min(1.f,u*1.25f)));s_.lean=.3f;gest(s_,"cheer",t);s_.brow=1;s_.talk=.9f;b.nod=-.35f;b.mood=.2f;dust(d,{-.45f,0,.1f},u);cam({.3f,.9f,5.8f},{.2f,1.6f,0},3.0f,.05f*sinf(u*20)*(1-min(1.f,u)));break;}
 case 4:ladder(d,{.85f,0,.0f});s_.at={-.45f,0,.0f};s_.crouch=1.f;s_.lean=-.1f;s_.mood=-.7f;s_.brow=.8f;gest(s_,"shrug",t);b.turn=-.1f;b.at.x=.35f;gest(b,"point",t);b.mood=.3f;b.brow=-.3f;for(int i=0;i<4;i++){float a=t*4+i*1.57f;d.ell(BRIGHT,s_.at+V{.42f*cosf(a),1.95f,.35f*sinf(a)},gray(.05f),rgb(0xffe05a),{},6);}cam({.1f,1.15f,5},{.05f,1.05f,0},2.25f);break;
 default:gest(s_,"point",t);s_.hand[1]={.34f,1.42f,.32f};s_.mood=.8f;s_.turn=.05f;s_.at={0,0,.2f};b.at={.75f,0,-.3f};gest(b,"cheer",t);b.mood=.9f;cam({0,1.55f,3.4f},{.08f,1.5f,0},1.5f-.04f*u);}
 person(d,khargosh(),b);if(show)person(d,SHERU(),s_);}
