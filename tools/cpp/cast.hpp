#pragma once
// People and animals. Faces +Z (towards the camera) at turn 0. hand[0] is on the left of the screen. 1.95 tall at size 1.
enum Kind{HUMAN,LION,BEAR,RABBIT,MONKEY,FOX,ELEPHANT,WOLF,CAT,TIGER};
enum Hat{NOHAT,CAP,TURBAN,CROWN,COWBOY,CHEF,SCARF};
enum Top{TEE,SUIT,KURTA,HOODIE,VEST};
enum HairS{SHORT,LONG,BUN,SPIKY,BALD,BRAID};
struct Fig{int kind=HUMAN;V skin=rgb(0xc98a5b),muz=rgb(0xf3d9ac),hair=rgb(0x2a1a14);int hs=SHORT,hat=NOHAT;V hatC=rgb(0xd9432f);int top=TEE;V topC=rgb(0x2f8fd8),inC=rgb(0xfff6e2),pants=rgb(0x34406a),shoe=rgb(0x2b2230);
 bool shades=false,chain=false,beard=false,glasses=false,anime=false,moth=false;V iris=rgb(0x19b8d8);float body=1,size=1;};
struct Act{V at{};float turn=0,talk=0,open=1,mood=.4f/* -1 sad .. 1 happy */,brow=0/* -1 angry .. 1 surprised */,yaw=0,nod=0,tilt=0,lean=0,crouch=0,hop=0,walk=-1;float twist=0,fall=0,froll=0,fp[2]={0,0};bool ft[2]={false,false},wh[2]={false,false};V foot[2],wp[2];V look{};V hand[2]={{-.40f,.66f,.12f},{.40f,.66f,.12f}};};
Fig SHERU(){Fig f;f.kind=LION;f.skin=rgb(0xf0a83c);f.muz=rgb(0xffe2ae);f.hair=rgb(0x8f3f14);f.top=SUIT;f.topC=rgb(0xfbf6ea);f.inC=rgb(0x1d1a22);f.pants=rgb(0xf3ecdc);f.shoe=rgb(0x1d1a22);f.shades=f.chain=true;f.body=1.16f;f.size=1.06f;return f;}
// ready gestures, all in motion: rest wave point pointup hips cross think cheer shrug hold phone namaste
void gest(Act&a,const char*g,float t){auto is=[&](const char*q){return !strcmp(g,q);};float b=.02f*sinf(t*2.4f);V&L=a.hand[0],&R=a.hand[1];
 L={-.40f,.66f+b,.12f};R={.40f,.66f+b,.12f};
 if(is("wave"))R={.56f+.09f*sinf(t*11),1.62f,.22f};if(is("point"))R={.74f,1.12f+b,.42f};if(is("pointup"))R={.42f,1.72f+b,.30f};
 if(is("hips")){L={-.27f,.74f,.17f};R={.27f,.74f,.17f};}if(is("cross")){L={.13f,.98f+b*.5f,.36f};R={-.13f,.92f+b*.5f,.38f};}
 if(is("think"))R={.12f,1.18f+b*.5f,.40f};if(is("cheer")){L={-.55f,1.78f+.07f*sinf(t*12),.1f};R={.55f,1.78f+.07f*sinf(t*12+.6f),.1f};}
 if(is("shrug")){L={-.60f,1.0f+b,.30f};R={.60f,1.0f+b,.30f};}if(is("hold")){L={-.17f,.92f+b,.44f};R={.17f,.92f+b,.44f};}
 if(is("phone"))R={.30f,1.36f,.16f};if(is("namaste")){L={-.035f,1.04f,.36f};R={.035f,1.04f,.36f};}
 if(is("talk")){L={-.40f,.86f+.09f*sinf(t*4.1f),.32f};R={.42f,.94f+.12f*sinf(t*5.3f+1),.34f};}}
float blink(float t,int seed=0){float p=fmodf(t+seed*1.37f,3.1f);return p<.16f?abs(p-.08f)/.08f:1;}
struct Cap{V a,b;float r;const char*n;};vector<Cap> CAPS[3];int capId=-1;void cap(V a,V b,float r,const char*n){if(capId>=0)CAPS[capId].push_back({a,b,r,n});}
struct Body{Space root,chest,head;V hand[2],arm[2];};   // returned, so that props can be attached: d.ell(GOLD,b.hand[1],...)
Body person(Stage&d,const Fig&f,const Act&a){
 float S=f.size,w=f.body;Space o{a.at+Y*a.hop,ry(a.turn)*rx(a.fall)*rz(a.froll)};auto G=[&](V q){return o(q*S);};float cr=a.crouch*.3f;
 float wk=a.walk>=0?sinf(a.walk*tau):0,bob=a.walk>=0?.035f*abs(cosf(a.walk*tau)):0;
 V hipC{0,.70f-cr+bob,0};M T=ry(a.twist)*rx(a.lean)*rz(a.walk>=0?.03f*wk:0);Space ch{G(hipC),o.B*T};auto P=[&](V q){return ch(q*S);};auto r=[&](float v){return v*S;};
 V dark=f.pants*V{.8f,.78f,.85f};
 for(int i:{0,1}){int g=i?1:-1;V hip=P({g*.125f*w,.0f,0});float fz=a.walk>=0?.27f*wk*g:0,fy=a.walk>=0?max(0.f,.13f*cosf(a.walk*tau)*g):0;V an=G({g*.15f*w,.12f+fy,fz});if(a.ft[i]){an=G(a.foot[i]);V q=an-hip;if(len(q)>r(.615f))an=hip+norm(q)*r(.615f);}
  V kn=knuckle(hip,an,r(.31f),r(.31f),o.B*V{g*.15f,0,1});
  d.ell(CLOTH,hip,{r(.135f*w),r(.13f),r(.14f)},f.pants,o.B,18);d.solid(CLOTH,hip,kn,r(.128f*w),f.pants,r(.108f),20);d.ell(CLOTH,kn,gray(r(.108f)),f.pants,{},16);d.solid(CLOTH,kn,an,r(.108f),f.pants,r(.102f),20);
  d.solid(CLOTH,an-Y*r(.02f),an+Y*r(.03f),r(.116f),dark,-1,20);
  M FB=o.B*rx(-a.fp[i]);V ft=an+FB*V{0,-r(.05f),r(.075f)};cap(hip,kn,r(.11f),"thigh");cap(kn,an,r(.09f),"shin");cap(an+FB*V{0,-r(.05f),0},an+FB*V{0,-r(.05f),r(.16f)},r(.07f),"foot");d.ell(GLAZE,ft,{r(.108f),r(.078f),r(.185f)},f.shoe,FB,20);d.ell(CLOTH,ft-FB.y*r(.045f),{r(.112f),r(.03f),r(.19f)},f.shoe*.6f+V{40,36,40},FB,18);}
 bool lng=f.top==KURTA;float hem=lng?-.27f:f.top==SUIT?-.13f:-.05f;Space tc{ch.p,{ch.B.x*S,ch.B.y*S,ch.B.z*S}};
 turn(d,CLOTH,tc,f.topC,{{hem,(lng?.335f:.268f)*w,(lng?(f.anime?.33f:.245f):.2f)*w},{.02f,(lng?.285f:.258f)*w,(lng?(f.anime?.25f:.215f):.195f)*w},{.2f,.225f*w,.18f*w},{.36f,.236f*w,.17f*w},{.46f,.215f*w,.15f*w},{.53f,.12f*w,.11f},{.56f,.08f,.08f}},30,20);
 auto front=[&](float x,float y,float off){float rw=(y<.04f?.25f:.226f)*w,rd=(y>.36f?mix(.17f,.135f,s(.36f,.5f,y)):mix(.2f,.184f,s(.0f,.12f,y)))*w;float q=sat(1-sq(x/rw));return tc({x,y,rd*sqrtf(q)+off});};
 if(f.top==SUIT||f.top==VEST){d.grid(CLOTH,8,14,[&](float u,float v){float y=.10f+.41f*v,x=(u*2-1)*(.012f+.10f*s(0,1,v));return Vertex{front(x,y,.022f),f.inC,V{x,y,0}};});
  for(int g:{-1,1})d.grid(CLOTH,4,12,[&](float u,float v){float y=.09f+.42f*v,x=g*(.012f+.10f*s(0,1,v)+u*.062f*sinf(pi*sat(v*1.02f)));return Vertex{front(x,y,.027f+.006f*u),f.topC*(f.top==VEST?.8f:.97f),V{x,y,0}};});
  for(int i:{0,1})d.ell(GOLD,front(0,.05f-.09f*i,.016f),gray(r(.016f)),rgb(0xc99a35),{},10);}
 if(f.top==KURTA){d.grid(CLOTH,3,10,[&](float u,float v){return Vertex{front((u-.5f)*.055f,.22f+.3f*v,.007f),f.inC,V{u,v,0}};});for(int i=0;i<3;i++)d.ell(GOLD,front(0,.27f+.08f*i,.014f),gray(r(.012f)),rgb(0xe0b040),{},8);}
 if(f.top==HOODIE){d.grid(CLOTH,10,6,[&](float u,float v){float x=(u*2-1)*(.13f-.03f*v);return Vertex{front(x,.04f+.13f*v,.014f),f.topC*.82f,V{x,v,0}};});d.ring(CLOTH,P({0,.52f,-.02f}),ch.B*rx(1.2f),r(.13f),r(.05f),f.topC*.88f,28,10);}
 if(f.top==TEE)d.grid(CLOTH,12,3,[&](float u,float v){float x=(u*2-1)*.2f*w;return Vertex{front(x,.2f+.07f*v,.006f),f.inC,V{x,v,0}};});
 if(f.chain){for(int i=0;i<19;i++){float u=i/18.f*2-1;d.ell(GOLD,front(u*.125f,.33f+.15f*sq(u),.042f),gray(r(.0195f)),rgb(0xffc52e),{},10);}d.solid(GOLD,front(0,.275f,.03f),front(0,.275f,.058f),r(.05f),rgb(0xffc52e),-1,20);}
 // arms
 Body B;B.root=o;B.chest=ch;
 for(int i:{0,1}){int g=i?1:-1;V sh=P({g*.235f*w,.43f,0}),wr=a.wh[i]?a.wp[i]:G(a.hand[i]+V{g*.02f*w,bob-cr,0});V dv=wr-sh;if(len(dv)>r(.60f))wr=sh+norm(dv)*r(.60f);
  V el=knuckle(sh,wr,r(.31f),r(.31f),o.B*V{g*.75f,-.7f,-.35f});V slv=f.top==VEST?f.inC:f.topC;bool bare=f.top==TEE;
  d.ell(CLOTH,sh,gray(r(.102f)),slv,{},18);d.solid(CLOTH,sh,mix(sh,el,bare?.75f:1.f),r(.1f),slv,r(bare?.1f:.084f),18);if(bare)d.solid(SKIN,mix(sh,el,.6f),el,r(.068f),f.skin,r(.062f),16);
  d.ell(bare?SKIN:CLOTH,el,gray(r(bare?.062f:.084f)),bare?f.skin:slv,{},14);d.solid(bare?SKIN:CLOTH,el,mix(el,wr,bare?1.f:.84f),r(bare?.062f:.084f),bare?f.skin:slv,r(bare?.055f:.078f),18);
  if(!bare)d.solid(CLOTH,mix(el,wr,.8f),mix(el,wr,.88f),r(.082f),f.top==SUIT?f.inC:slv*.85f,-1,18);
  M H=orient(wr-el,o.B.z);V pc=wr+H.z*r(.045f);d.ell(SKIN,pc,{r(.066f),r(.056f),r(.078f)},f.skin,H,18);
  for(int k=0;k<3;k++){V q=pc+H*V{r(.036f*(k-1)),0,r(.055f)};d.ell(SKIN,q,{r(.025f),r(.028f),r(.05f)},f.skin,H,12);}
  d.ell(SKIN,pc+H*V{-g*r(.058f),r(.012f),r(.012f)},{r(.022f),r(.024f),r(.044f)},f.skin,H*ry(-g*.6f),12);B.hand[i]=pc;cap(sh,el,r(.08f),"uparm");cap(el,wr,r(.07f),"forearm");cap(pc,pc+H.z*r(.045f),r(.06f),"fist");B.arm[i]=norm(wr-el);}
 // head
 V hc=P({0,f.anime?.80f:.86f,.02f});M HB=ch.B*ry(a.yaw)*rx(a.nod)*rz(a.tilt);Space h{hc,{HB.x*S,HB.y*S,HB.z*S}};B.head={hc,HB};cap(P({0,.05f,0}),P({0,.40f,0}),r(.17f*w),"torso");cap(hc,hc+Y*.001f,r(f.anime?.25f:.28f),"head");if(f.moth)return B;d.solid(SKIN,P({0,.5f,0}),P({0,.66f,.01f}),r(.075f),f.skin,-1,16);
 if(f.anime){S*=.84f;h={hc,{HB.x*S,HB.y*S,HB.z*S}};}
 bool an=f.kind!=HUMAN;V R{.335f,.32f,.30f};if(f.kind==ELEPHANT)R={.35f,.34f,.32f};
 turn(d,SKIN,h,f.skin,{{-.30f,.09f,.1f},{-.27f,.2f,.19f},{-.15f,.31f,.275f},{.03f,.335f,.30f},{.19f,.27f,.25f},{.29f,.13f,.12f},{.312f,.004f,.004f}},36,24);
 auto face=[&](float x,float y,float off=0){float k=y<.03f?mix(.335f,.25f,s(.03f,-.24f,y)):mix(.335f,.2f,s(.03f,.26f,y));return h({x,y,.9f*sqrtf(max(.0004f,k*k-x*x))+off});};
 V ink=rgb(0x1b1220);auto stroke=[&](int m,V c,float wd,int n,auto fn){d.loft(m,n,8,[&](float u){float q=wd*powf(max(.0002f,sinf(pi*u)),.55f)*S;return Vertex{fn(u),c,{q,q*.55f,0}};},HB.z);};
 // species
 float my=an?-.115f:-.14f,mz=0;
 if(f.kind==LION){for(int j=0;j<2;j++)for(int i=0;i<16;i++){float q=tau*(i+.5f*j)/16,l=(j?.50f:.57f)+.025f*sinf(d.frame*2.1f+i);V u{cosf(q),sinf(q),0};V b0=h(u*.20f+Z*(-.02f-.10f*j)),b1=h(u*l*V{1,.97f,1}+V{0,-.01f,-.12f-.08f*j});
    d.loft(HAIR,9,10,[&](float v){float z=.115f*powf(max(.0002f,1-v),.62f)*S;return Vertex{mix(b0,b1,v),j?f.hair*.78f:f.hair,{z,z*.7f,0}};},HB.z);}
   d.ell(HAIR,h(0,0,-.13f),{r(.42f),r(.41f),r(.24f)},f.hair*.85f,HB,28);}
 if(f.kind==LION||f.kind==BEAR||f.kind==MONKEY||f.kind==TIGER)for(int g:{-1,1}){V e=f.kind==MONKEY?h(g*.35f,.02f,-.02f):h(g*.255f,.275f,.0f);float z=f.kind==MONKEY?.12f:.098f;d.ell(SKIN,e,{r(z),r(z),r(.05f)},f.skin,HB,20);d.ell(SKIN,e+HB.z*r(.028f),{r(z*.62f),r(z*.62f),r(.036f)},f.muz,HB,16);}
 if(f.kind==FOX||f.kind==WOLF||f.kind==CAT)for(int g:{-1,1}){Space e=h.child({g*.2f,.2f,0},rz(-g*.32f));turn(d,SKIN,e,f.skin,{{0,.12f,.06f},{.12f,.085f,.045f},{.26f,.004f,.004f}},16,8);turn(d,SILK,e.child({0,.01f,.03f}),f.muz,{{0,.075f,.04f},{.1f,.05f,.03f},{.19f,.003f,.003f}},14,7);}
 if(f.kind==RABBIT)for(int g:{-1,1}){Space e=h.child({g*.12f,.24f,-.02f},rz(-g*(.14f+.05f*sinf(d.frame*3))));d.ell(SKIN,e(0,.25f,0),{r(.075f),r(.27f),r(.05f)},f.skin,e.B*(1/S>0?rx(0):rx(0)),20);d.ell(SILK,h.child({g*.12f,.24f,-.02f},rz(-g*(.14f+.05f*sinf(d.frame*3))))(0,.25f,.028f),{r(.043f),r(.2f),r(.034f)},rgb(0xffb3bd),HB*rz(-g*.14f),16);}
 if(f.kind==ELEPHANT){for(int g:{-1,1}){float fl=.12f*sinf(d.frame*2.6f);d.ell(SKIN,h(g*.50f,.03f,-.06f),{r(.27f),r(.31f),r(.05f)},f.skin,HB*ry(g*(.35f+fl)),26);d.ell(SILK,h(g*.49f,.02f,-.02f),{r(.19f),r(.23f),r(.045f)},f.muz,HB*ry(g*(.35f+fl)),22);}
   float sw=.05f*sinf(d.frame*2);d.loft(SKIN,16,16,[&](float u){float z=mix(.105f,.052f,u)*S;return Vertex{h(bez(V{0,-.04f,.24f},V{0,-.1f,.5f},V{sw,-.42f,.46f},V{sw*2,-.5f,.62f},u)),f.skin,{z,z,0}};},HB.x);my=-.215f;}
 else if(an){mz=.105f;for(int g:{-1,1})d.ell(SKIN,h(g*.072f,-.105f,.262f),{r(.102f),r(.083f),r(.092f)},f.muz,HB,22);d.ell(SKIN,h(0,-.185f,.235f),{r(.088f),r(.05f+.03f*a.talk),r(.075f)},f.muz*.96f,HB,18);d.ell(GLAZE,h(0,-.035f,.348f),{r(.056f),r(.037f),r(.034f)},f.kind==RABBIT?rgb(0xff8a9a):ink,HB,16);}
 else{d.ell(SKIN,face(0,-.055f,.012f),{r(f.anime?.016f:.036f),r(f.anime?.015f:.032f),r(f.anime?.022f:.038f)},f.skin*V{1,.93f,.9f},HB,14);for(int g:{-1,1})d.ell(SKIN,h(g*.325f,-.03f,-.01f),{r(.045f),r(.068f),r(.04f)},f.skin,HB,14);}
 if(f.kind==TIGER)for(int g:{-1,1})for(int i=0;i<3;i++)stroke(INK,ink,.018f,8,[&](float u){return face(g*(.30f-.1f*u),.1f-.09f*i,.004f);});
 // eyes
 float op=sat(a.open);float ey=.055f,ex=an?.118f:.115f,ew=an?.068f:.063f,eh=(an?.088f:.082f)*(1+.18f*max(0.f,a.brow));
 if(f.anime){ex=.135f;ey=.02f;ew=.088f;eh=.118f*(1+.14f*max(0.f,a.brow));}
 for(int g:{-1,1}){if(f.shades)continue;V e=face(g*ex,ey,-.012f);
  if(f.anime&&op>=.22f){M EB=HB*ry(g*.36f);d.ell(PAINT,e,{r(ew),r(eh*op),r(.034f)},V{255,253,248},EB,26);V pc=e+EB*V{r(a.look.x*.022f-g*.008f),r(a.look.y*.022f*op-.006f),r(.022f)};
   d.ell(INK,pc,{r(.060f),r(.088f*op),r(.017f)},f.iris*.35f,EB,24);d.ell(BRIGHT,pc+EB*V{0,r(-.014f),r(.006f)},{r(.050f),r(.068f*op),r(.015f)},f.iris,EB,24);d.ell(INK,pc+EB*V{0,r(.008f),r(.014f)},{r(.026f),r(.042f*op),r(.011f)},ink,EB,18);
   d.ell(BRIGHT,pc+EB*V{r(-.020f),r(.040f*op),r(.026f)},{r(.019f),r(.024f*op),r(.006f)},V{262,262,262},EB,12);d.ell(BRIGHT,pc+EB*V{r(.024f),r(-.040f*op),r(.022f)},gray(r(.0095f)),V{262,262,262},EB,8);
   stroke(INK,ink,.022f,14,[&](float u){float x=u*2-1;return e+EB*V{r(x*ew*1.12f),r(eh*op*sqrtf(max(0.f,1-x*x*.8f))+.006f+(x*g>0?.022f*x*x:0)),r(.022f)};});continue;}
  if(op<.22f){stroke(INK,ink,.013f,10,[&](float u){float x=(u*2-1);return face(g*ex+x*ew,ey-.02f*(1-x*x),.012f);});continue;}
  M EB=HB*ry(g*.33f);d.ell(PAINT,e,{r(ew),r(eh*op),r(.034f)},V{255,253,248},EB,20);V pc=e+EB*V{r(a.look.x*.02f),r(a.look.y*.022f*op),r(.022f)};
  d.ell(INK,pc,{r(.037f),r(min(.047f,eh*op*.85f)),r(.019f)},ink,EB,16);d.ell(BRIGHT,pc+EB*V{r(-.012f),r(.018f*op),r(.017f)},gray(r(.0105f)),V{262,262,262},EB,8);
  stroke(INK,ink,.012f,12,[&](float u){float x=u*2-1;return e+EB*V{r(x*ew*1.06f),r(eh*op*sqrtf(max(0.f,1-x*x*.85f))+.004f),r(.02f)};});}
 if(f.shades){for(int g:{-1,1}){V e=face(g*.125f,.055f,.02f);M EB=HB*ry(g*.24f);turn(d,GLAZE,{e,{EB.x*S,EB.z*S,EB.y*-S}},rgb(0x15131a),{{-.012f,.105f,.004f},{-.012f,.11f,.066f},{.018f,.108f,.064f},{.02f,.1f,.004f}},24,6,.72f);
   d.solid(BRIGHT,e+EB*V{r(-.055f),r(-.02f),r(.026f)},e+EB*V{r(-.015f),r(.038f),r(.026f)},r(.0085f),V{235,240,255},-1,8);d.solid(METAL,face(g*.225f,.06f,.01f),h(g*.33f,.06f,-.02f),r(.014f),rgb(0x15131a),-1,8);}
   d.solid(METAL,face(-.04f,.068f,.03f),face(.04f,.068f,.03f),r(.014f),rgb(0x15131a),-1,8);}
 if(f.glasses)for(int g:{-1,1}){d.ring(METAL,face(g*ex,ey,.03f),HB*ry(g*.28f),r(.092f),r(.009f),rgb(0x3a2a22),26,8);d.solid(METAL,face(-.03f,ey,.04f),face(.03f,ey,.04f),r(.008f),rgb(0x3a2a22),-1,8);}
 for(int g:{-1,1}){float by=(f.shades?.17f:f.anime?.185f:.165f)+.035f*a.brow;V bc=f.kind==HUMAN||f.kind==LION?f.hair:ink;stroke(INK,bc*.8f,.021f,10,[&](float u){float x=u*2-1;return face(g*(ex+x*.07f),by+(a.brow<0?.045f*-a.brow*x:.02f*(1-x*x)-.012f*(a.mood<0?x*-a.mood*2:0)),.012f);});}
 // mouth
 auto mo=[&](float x,float y,float off=0){return an&&f.kind!=ELEPHANT?h({x,y,.262f+.092f*sqrtf(max(0.f,1-sq((abs(x)-.0f)/.19f)))-.30f*max(0.f,-.13f-y)+off}):face(x,y,off+.036f);};
 float tk=sat(a.talk);my-=an?.045f:0;
 if(tk>.08f||a.mood>.8f){float ow=.072f+.026f*sat(a.mood),oh=.012f+.062f*max(tk,a.mood>.8f?.6f:0.f);
  d.grid(INK,18,8,[&](float u,float v){float q=u*tau,k=v;float x=ow*k*cosf(q),y=oh*k*sinf(q);if(f.anime&&a.mood<-.5f){if(y<0)y*=.42f;else y*=.95f;x*=y<0?1.12f:.86f;}else if(y>0)y*=.35f;return Vertex{mo(x,my+y,.018f),rgb(0x5a1020),{}};});
  d.grid(INK,12,4,[&](float u,float v){float q=u*tau;return Vertex{mo(ow*.55f*v*cosf(q),my-oh*.55f+oh*.36f*v*sinf(q),.022f),rgb(0xf0606a),{}};});
  d.grid(INK,10,2,[&](float u,float v){float x=(u*2-1)*ow*.72f;return Vertex{mo(x,my+oh*.26f*sqrtf(1-sq(u*2-1)*.8f)-v*oh*.3f,.022f),V{255,252,244},{}};});
 }else stroke(INK,ink,.013f,14,[&](float u){float x=u*2-1;return mo(x*(f.anime?.06f:.085f),my-.004f+.032f*a.mood*(x*x-.4f),.014f);});
 if(f.beard&&!an)for(int i=0;i<13;i++){float u=i/12.f*2-1;V b0=face(u*.235f,-.10f-.09f*(1-u*u),.0f),b1=b0+HB*V{r(u*.05f),r(-.14f-.09f*(1-u*u)),r(.04f)};d.loft(HAIR,6,8,[&](float v){float z=.062f*powf(max(.0002f,1-v),.6f)*S;return Vertex{mix(b0,b1,v),f.hair,{z,z*.7f,0}};},HB.z);}
 // hair and hats
 if(!an&&f.hs!=BALD){d.grid(HAIR,30,14,[&](float u,float v){float q=u*tau,fr=cosf(q);float lo=fr>0?mix(-.02f,.155f,s(.1f,.62f,fr)):-.17f;float y=mix(lo,.335f,v),k=sqrtf(max(0.f,1-sq((y-.0f)/.342f)));return Vertex{h({.362f*k*sinf(q),y,.335f*k*fr-.012f}),f.hair,V{u,v,0}};},true);
  if(f.hs==SPIKY)for(int i=0;i<11;i++){float q=tau*i/11;V b=h(.17f*sinf(q),.24f,.13f*cosf(q)),e=h(.36f*sinf(q),.42f+.04f*(i%3),.29f*cosf(q));d.loft(HAIR,6,8,[&](float v){float z=.09f*powf(max(.0002f,1-v),.7f)*S;return Vertex{mix(b,e,v),f.hair,{z,z*.8f,0}};});}
  if(f.hs==LONG||f.hs==BRAID)for(int i=0;i<9;i++){float q=pi*(.42f+1.16f*i/8);V b=h(.33f*sinf(q),.06f,.29f*cosf(q)),e=h(.34f*sinf(q),-.52f,.27f*cosf(q)-.04f);if(f.hs==BRAID&&i%8)e=h(0,-.3f,-.3f);d.loft(HAIR,9,9,[&](float v){float z=.115f*powf(max(.0002f,sinf(pi*(.12f+.88f*v))),.45f)*S;return Vertex{mix(b,e,v),f.hair,{z,z*.6f,0}};});}
  if(f.hs==BRAID)for(int i=0;i<6;i++)d.ell(HAIR,h(.24f+.02f*(i%2),-.16f-.1f*i,.12f),gray(r(.07f-.005f*i)),f.hair,{},14);
  if(f.hs==BUN)d.ell(HAIR,h(0,.36f,-.12f),gray(r(.14f)),f.hair,{},18);}
 if(f.anime&&!an){float sw=.012f*sinf(d.frame*3);for(int i=0;i<9;i++){float u=i/8.f*2-1;V b=h(.20f*u,.285f-.05f*u*u,.20f),e=h(.33f*u+.035f+sw,(i%2?.085f:.135f)-.14f*u*u*u*u,.315f-.13f*u*u);V m=h(.29f*u,.25f-.06f*u*u,.335f-.12f*u*u);d.loft(HAIR,10,8,[&](float v){float z=.072f*powf(max(.0002f,1-v),.6f)*S;return Vertex{bez(b,m,e,v),i==6?f.iris:f.hair,{z,z*.45f,0}};},HB.z);}
  for(int i=0;i<4;i++){V b=h(.05f-.06f*i,.27f,-.08f),e=h(.20f-.17f*i+sw*2,.46f-.03f*(i%2),-.20f);d.loft(HAIR,6,8,[&](float v){float z=.075f*powf(max(.0002f,1-v),.7f)*S;return Vertex{mix(b,e,v),f.hair,{z,z*.7f,0}};},HB.z);}}
 V hC=f.hatC;float hy=an?.235f:.20f,hr=an?.27f:.345f;
 if(f.hat==CAP){d.grid(CLOTH,28,10,[&](float u,float v){float q=u*tau,k=cosf(v*pi/2);return Vertex{h({hr*k*sinf(q),hy+.21f*sinf(v*pi/2),hr*.95f*k*cosf(q)}),hC,{u,v,0}};},true);d.ell(CLOTH,h(0,hy+.01f,hr*.95f+.08f),{r(.2f),r(.018f),r(.16f)},hC*.8f,HB*rx(.14f),20);}
 if(f.hat==TURBAN){for(int i=0;i<5;i++)d.ring(CLOTH,h(0,hy+.0f+.055f*i,-.01f),HB*rx(pi/2+.10f*(i%2?1:-1)),r(hr*(1-.13f*i)-.02f),r(.062f),hC*(i%2?.88f:1.f),34,12);d.ell(CLOTH,h(0,hy+.17f,-.01f),{r(hr*.72f),r(.14f),r(hr*.7f)},hC,HB,22);d.ell(GOLD,h(0,hy+.05f,hr+.045f),gray(r(.036f)),rgb(0xffc52e),{},14);}
 if(f.hat==CROWN){d.grid(GOLD,40,4,[&](float u,float v){float q=u*tau,z=.21f;return Vertex{h({z*sinf(q),hy+.04f+v*(.08f+.11f*abs(frac(u*8)-.5f)*2),z*cosf(q)}),rgb(0xffc52e),{u,v,0}};},true);}
 if(f.hat==COWBOY){turn(d,CLOTH,h.child({0,hy,0}),hC,{{0,.5f,.42f},{.02f,.5f,.42f},{.03f,.29f,.27f},{.17f,.25f,.23f},{.25f,.19f,.16f},{.24f,.01f,.01f}},32,14);d.ring(CLOTH,h(0,hy+.06f,0),HB*rx(pi/2),r(.275f),r(.025f),rgb(0x3a1d10),30,8);}
 if(f.hat==CHEF){d.solid(CLOTH,h(0,hy,0),h(0,hy+.17f,0),r(.24f),V{250,248,244},-1,26);for(int i=0;i<7;i++){float q=tau*i/6;d.ell(CLOTH,h(i<6?.17f*sinf(q):0,hy+.25f,i<6?.17f*cosf(q):0),gray(r(.13f)),V{252,250,246},{},16);}}
 if(f.hat==SCARF)d.ring(CLOTH,P({0,.56f,.02f}),ch.B*rx(pi/2),r(.16f),r(.066f),hC,30,12);
 return B;
}
