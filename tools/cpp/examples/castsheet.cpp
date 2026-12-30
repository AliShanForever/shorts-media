#include "kit.hpp"
// every head, hat, top and gesture: python3 film.py still castsheet day 0,1,2
void film(Stage&d,float t){setPlain(rgb(0xbfe3f2));d.sky=W.hor;int page=int(t+.01f);
 const char*G[]={"wave","point","hips","think","cheer","shrug","hold","talk","namaste","cross","pointup","phone"};
 for(int i=0;i<4;i++){int n=page*4+i;Fig f;Act a;a.at={(i%2?.62f:-.62f),(i/2?-2.35f:0),0};a.turn=i%2?-.2f:.2f;gest(a,G[n%12],1.2f);a.mood=n%3==2?-.7f:.7f;a.brow=n%4==1?.9f:n%4==3?-.8f:0;a.talk=n%2*.8f;
  if(n==0){f.hs=SPIKY;}if(n==1){f.hs=LONG;f.top=KURTA;f.topC=rgb(0xd8344f);f.pants=rgb(0xf6efe2);}if(n==2){f.hs=SHORT;f.beard=true;f.hat=TURBAN;f.top=VEST;f.topC=rgb(0x7a4a2a);}if(n==3){f.hs=BUN;f.glasses=true;f.hair=rgb(0xd9d9df);f.top=KURTA;f.topC=rgb(0x7f62c4);}
  if(n==4){f.kind=BEAR;f.skin=rgb(0x8a5a38);f.muz=rgb(0xe0bd92);f.hat=CHEF;f.top=VEST;f.topC=rgb(0x2f8a6a);f.body=1.2f;}if(n==5){f.kind=MONKEY;f.skin=rgb(0x7d4c30);f.muz=rgb(0xefc79a);f.hat=CAP;f.top=TEE;f.topC=rgb(0xf2a32c);}if(n==6){f.kind=FOX;f.skin=rgb(0xf0802e);f.muz=rgb(0xfff3e2);f.top=HOODIE;f.topC=rgb(0x3a9a72);}if(n==7){f.kind=ELEPHANT;f.skin=rgb(0x93a6b8);f.muz=rgb(0xe8b9c0);f.top=KURTA;f.topC=rgb(0x7a3f9a);f.body=1.25f;}
  if(n==8){f.kind=WOLF;f.skin=rgb(0x77808f);f.muz=rgb(0xdfe4ea);f.top=SUIT;f.topC=rgb(0x2c2f45);f.pants=rgb(0x2c2f45);}if(n==9){f.kind=CAT;f.skin=rgb(0xf3e2c4);f.muz=rgb(0xffffff);f.hat=SCARF;f.top=TEE;}if(n==10){f.kind=TIGER;f.skin=rgb(0xf39a35);f.muz=rgb(0xfff2dc);f.hat=COWBOY;f.hatC=rgb(0x8a5a34);f.top=VEST;f.topC=rgb(0x5a3a24);}if(n==11){f=SHERU();f.hat=CROWN;}
  person(d,f,a);}
 cam({0,-.2f,7.5f},{0,-.2f,0},2.75f);}
