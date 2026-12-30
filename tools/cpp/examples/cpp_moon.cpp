#include "kit.hpp"
#include "cpp_moon.talk.hpp"
// PATTERN 2, explainer: one person acts, one big visual idea, things labelled through cpp_moon.labels.json.
Fig girl(){Fig f;f.hs=BRAID;f.skin=rgb(0xb87a50);f.hair=rgb(0x1f1620);f.top=HOODIE;f.topC=rgb(0xf0a030);f.pants=rgb(0x3b3f78);f.shoe=rgb(0xe2553f);f.size=.92f;return f;}
void film(Stage&d,float t){float u;int k=shot(t,{0,Q[1]-.2f,Q[2]-.2f,Q[3]-.2f,Q[3]+2.2f},u);
 Act a;a.open=blink(t);a.mood=.4f;gest(a,"rest",t);
 if(k==2){setSpace(d,2);planet(d,{-.75f,.55f,0},.42f,rgb(0x2f7fd0),rgb(0x58b45a),t*.3f);V m{.85f,1.95f,-.3f};moon(d,m,.16f);float g=s(.3f,2.2f,u);for(int i=0;i<22;i++)if(i/22.f<g)d.ell(BRIGHT,mix(V{-.4f,.9f,0},V{.72f,1.8f,-.3f},i/21.f),gray(.017f),rgb(0xffe08a),{},8);cam({0,1.25f,6},{0,1.25f,0},2.7f-.06f*u);return;}
 float walk=k==1?u*1.15f:u*.5f;setVillage(d,EVENING,3);W.disc={.02f,.36f,-1};W.discR=.115f;
 for(int i=0;i<6;i++){float x=fmodf(i*2.2f-walk*1.5f+22,13.2f)-5;tree(d,{x,0,-1.7f},1.05f,i,rgb(0x2f6f6a));}
 a.walk=fmodf(walk*1.1f,1);a.turn=1.25f;a.hand[0]={-.36f,.72f,.25f*sinf(a.walk*tau)};a.hand[1]={.36f,.72f,-.25f*sinf(a.walk*tau)};
 if(k==0){a.nod=-.28f;a.yaw=-.9f;a.brow=.8f;a.turn=.9f;cam({.1f,1.05f,5.6f},{0,1.5f,0},2.7f-.07f*u);}
 if(k==1){cam({.1f,1.2f,6},{0,1.35f,0},3.2f);}
 if(k==3){a.turn=2.75f;a.nod=-.3f;a.walk=-1;gest(a,"pointup",t);cam({.05f,1.0f,5.2f},{0,1.75f,0},2.7f);}
 if(k==4){a.walk=-1;a.turn=.1f;gest(a,"shrug",t);a.mood=.9f;cam({0,1.45f,4.4f},{0,1.6f,0},1.75f);}
 person(d,girl(),a);}
