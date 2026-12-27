#pragma once
// Ali's shorts kit: one scene, ten looks. Engine adapted from cpp-3d-styles by Peter Gostev (MIT, see LICENSE-cpp-3d-styles.txt).
#include "atelier.hpp"
#include <unordered_map>
#include <string>
#include <cstring>
enum Look{NIGHT,DAY,CLAY,PIXEL,FELT,ORIGAMI,WOOD_,COMIC,VOXEL,NEON};
int look=DAY; int upscale=1; bool inkLook(){return look==NIGHT||look==DAY||look==WOOD_||look==COMIC;}
struct World{
 V zen=rgb(0x3f8fe0),mid=rgb(0x8cc8f5),hor=rgb(0xe9f6ff),ground=rgb(0x7fbf5a),ground2=rgb(0x5fa347),wall=rgb(0xf0d9b5),wall2=rgb(0xe4c79c),water=rgb(0x2f7fb8);
 int kind=0;               // 0 ground, 1 water, 2 flat colour (hor), 3 room (floor and back wall), 4 space
 float wallZ=-2.6f,clouds=.7f,stars=0; V sun{.45f,.8f,.5f},disc{0,0,0},discCol=rgb(0xfff3c0); float discR=0; bool mirror=false;
} W;
struct Hit{V c;};
V skyCol(V r,float t){
 if(W.kind==2){float g=.5f+.5f*r.y;return W.hor*(.94f+.1f*sat(g));}
 V c=mix(W.hor,W.mid,s(-.02f,.22f,r.y));c=mix(c,W.zen,s(.16f,.62f,r.y));
 if(W.discR>0){float l=len(r-norm(W.disc));c+=W.discCol*(.3f*bell(l*3)+.25f*bell(l*7));c=mix(c,W.discCol*1.12f,s(W.discR,W.discR*.97f,l));}
 float m=0;
 if(W.clouds>0&&W.kind!=4){float h=r.y+.01f*noise2(r.x*10+t*.07f,r.y*20);
   float p=noise2(r.x*3.2f+t*.05f,h*13)+.5f*noise2(r.x*9+t*.09f,h*31)+.22f*noise2(r.x*24,h*80);
   m=(look==CLAY||look==FELT?s(.1f,.6f,p):s(.3f,.36f,p))*s(.03f,.16f,r.y)*W.clouds;c=mix(c,mix(c,V{255,255,255},.55f)*V{1,.99f,.98f},m);}
 if(W.stars>0){float gx=r.x*34,gy=r.y*34;int ix=int(floorf(gx)),iy=int(floorf(gy)),k=abs(ix*7919+iy*104729)%900001;
   if(rnd(k)>.66f){float dx=gx-ix-.2f-.6f*rnd(k+1),dy=gy-iy-.2f-.6f*rnd(k+2),q=.05f+.08f*sq(rnd(k+3));
     c+=V{230,235,255}*(W.stars*s(q,q*.3f,sqrtf(dx*dx+dy*dy))*(1-m)*(W.kind==4?1.f:s(.05f,.2f,r.y))*(.7f+.3f*sinf(t*(2+3*rnd(k+4))+k%17)));}}
 return c;
}
V Stage::background(float x,float y){
 V r=norm(cam.axes*V{x-rw*.5f,rh*.5f-y,-cam.focal});float t=frame;
 if(W.kind==2||W.kind==4)return skyCol(r,t);
 float tf=r.y<-.0001f?-cam.eye.y/r.y:1e9f,tw=W.kind==3&&r.z<-.0001f?(W.wallZ-cam.eye.z)/r.z:1e9f;
 if(W.kind==3&&tw<tf){V p=cam.eye+r*tw;float st=look==PIXEL?float(frac(p.x*1.2f)<.5f):s(.46f,.5f,abs(frac(p.x*1.2f)-.5f)*2);V c=mix(W.wall,W.wall2,st*.6f);
   if(p.y<.22f)c=W.wall2*.62f;else if(p.y<.26f)c=W.wall2*.45f;c=c*(1.05f-.05f*p.y);float sh=shade(p,Z);
   if(look==NEON)c=c*.2f+V{22,8,40}+V{20,150,190}*(.8f*bell((p.x+1.7f)*1.4f))+V{190,20,130}*(.8f*bell((p.x-1.7f)*1.4f));return c*(.66f+.34f*sh);}
 if(tf>1e8f){V c=skyCol(r,t);return look==NEON?c*V{.45f,.4f,.7f}:c;}
 V p=cam.eye+r*tf;float z=len(p-cam.eye);
 if(look==VOXEL){p.x=floorf(p.x/.2f)*.2f+.1f;p.z=floorf(p.z/.2f)*.2f+.1f;}
 V c;
 if(W.kind==1||W.mirror){
   float w=noise2(p.x*1.6f,p.z*7+t*1.5f)*.4f+noise2(p.x*.7f-t*.2f,p.z*3+t*.8f),k=s(-.25f,.3f,w);
   c=mix(W.water*(.7f+.3f*k),W.hor,s(6.f,40.f,z)*.6f);c=mix(c,W.hor*1.05f,.35f*s(.5f,.62f,w));
   if(W.discR>0)c=mix(c,W.discCol,.6f*s(.14f,.03f,abs(r.x-norm(W.disc).x+w*.05f))*s(-.2f,.3f,w));
 }else{float g=noise2(p.x*1.3f,p.z*1.6f)+.5f*noise2(p.x*4,p.z*5);if(look==VOXEL)g=bipolar(int(p.x*50)*131+int(p.z*50)*977)*.8f;
   c=mix(W.ground,W.ground2,inkLook()||look==PIXEL?s(.08f,.12f,g):s(-.4f,.5f,g));
   if(W.kind==3){float b=frac(p.x*1.7f);c=mix(c,W.ground2*.8f,s(.04f,.02f,b));}
   c=mix(c,W.kind==3?c*.85f:W.hor,s(8.f,46.f,z)*.75f);}
 float sh=z<16?shade(p,Y):1;
 if(look==COMIC&&sh<.6f){float a=(x+y)*.7071f/(rw*.0075f),b=(x-y)*.7071f/(rw*.0075f);return sq(frac(a)-.5f)+sq(frac(b)-.5f)<.13f?c*.45f:c;}
 if(look==NEON)c=c*.16f+V{10,8,26}+V{0,60,80}*bell((p.x+1.3f)*.9f)+V{85,0,60}*bell((p.x-1.3f)*.9f);
 return c*(inkLook()||look==PIXEL?mix(V{.56f,.5f,.72f},V{1,1,1},s(.3f,.6f,sh)):mix(V{.5f,.48f,.6f},V{1,1,1},sh));
}
V Stage::material(int m,V p,V n,V eye,V c,V uv,int x,int y,float z){
 if(m==HATCH){float w=noise2(p.x*2,p.z*9+frame*1.5f);V b=background(x,y);return mix(b,c*.62f,(look==NEON?.4f:.5f)*s(-.7f,.2f,w)+.08f);}
 if(m==BRIGHT||m==LAMP)return look==NEON?c*1.25f:c;
 if(m==INK||m==SPECK)return c;
 if(m==PANE)return look==NEON?c*V{.2f,.16f,.36f}:look==ORIGAMI?c*(.95f+.05f*noise(p*30)):c;
 if(dot(n,eye)<0)n=-n;
 float l=dot(n,lamp),e=max(0.f,dot(n,eye)),sh=shade(p,n);bool bg=m==SET||m==DECOR;V R=reflect(-eye,n);float sp=max(0.f,dot(R,lamp));
 bool shiny=m==METAL||m==GOLD||m==GLAZE||m==EYE;
 switch(look){
 case CLAY:{float a=ao(x,y,n,z),w=noise(uv*7.f+V{3,1,7});float pr=sinf(170*(noise(uv*3.1f)*.13f+uv.x*.25f+uv.y*.6f)+w*4)*.024f+w*.035f;
   float d=sat((l+.32f)/1.32f)*(.35f+.65f*sh);V r=c*(V{.42f,.44f,.56f}*a+V{.78f,.72f,.62f}*d)*(1+pr);
   return r+V{255,245,225}*((shiny?.55f:.10f)*powf(sp,shiny?40.f:9.f)*sh)+c*(.22f*powf(1-e,3)*a);}
 case FELT:{float a=ao(x,y,n,z);float f=noise(uv*46)*.10f+noise(uv*17+V{4,4,1})*.09f;float d=sat((l+.45f)/1.45f)*(.4f+.6f*sh);
   V r=c*(V{.44f,.42f,.5f}*a+V{.72f,.64f,.52f}*d)*(1+(shiny?0:f));return r+c*(.4f*powf(1-e,2.4f))+V{255,240,210}*(shiny?.5f*powf(sp,30):0);}
 case ORIGAMI:{float a=ao(x,y,n,z);float d=max(0.f,l)*sh;return c*(V{.52f,.52f,.6f}*a+V{.6f,.56f,.5f}*d)*(1+.03f*noise(p*70))+V{255,250,240}*.05f;}
 case VOXEL:{float a=ao(x,y,n,z);float k=n.y>.5f?1.1f:abs(n.x)>.5f?.80f:.93f;float ed=max(abs(uv.x-.5f),abs(uv.y-.5f));
   return c*(k*(.52f*a+.52f*mix(.25f,1.f,sh)))*(1-.12f*s(.42f,.47f,ed));}
 case NEON:{c=c*V{.72f,.72f,.78f};V d=c*.13f+V{6,5,18};float a=sat(-n.x*.9f+.15f),b=sat(n.x*.9f+.15f),fr=powf(1-e,1.7f);
   d+=(c*.35f+V{0,95,115})*V{.4f,1,1}*(a*.5f)+(c*.35f+V{120,0,80})*V{1,.35f,.9f}*(b*.5f);
   d+=V{30,215,255}*(fr*a*1.3f)+V{255,40,180}*(fr*b*1.3f)+V{200,220,255}*((shiny?.8f:.22f)*powf(sat(R.y),14));d+=c*(.34f*sat(n.z));return d;}
 case PIXEL:{float k=l*(sh>.5f?1:-.2f);V r=k>.5f?mix(c,V{255,255,235},.12f):k>.02f?c:c*V{.62f,.52f,.7f};return shiny&&sp>.8f?mix(r,V{255,255,255},.7f):r;}
 case WOOD_:{float d=l*(sh>.5f?1:0);V r=c;float ln=frac((y+x*.18f)/(rh*.0085f));if(d<.12f)r=ln<.42f?c*V{.42f,.44f,.62f}:c*V{.86f,.86f,.9f};
   return r*(bg?1.f:1.02f);}
 case COMIC:{float d=l*(sh>.45f?1:0);if(d<.1f&&!bg){float a=(x+y)*.7071f/(rw*.0075f),b=(x-y)*.7071f/(rw*.0075f);if(sq(frac(a)-.5f)+sq(frac(b)-.5f)<.15f)return c*V{.5f,.42f,.55f};}
   if(shiny&&sp>.75f)return mix(c,V{255,255,255},.75f);return c;}
 }
 // anime, day and night
 V lowT=look==NIGHT?V{.5f,.47f,.76f}:V{.70f,.62f,.82f};
 float lit=s(-.07f,-.02f,l)*s(.28f,.54f,sh);if(m==PAINT)lit=max(lit,.55f);
 V r=mix(c*lowT,c,lit);if(look==NIGHT)r=r*V{.82f,.88f,1.05f};
 if(bg)return r;
 r+=(look==NIGHT?V{150,200,254}:V{255,225,170})*(.42f*s(.26f,.17f,e)*s(.0f,.3f,l)*sh);
 if(m==HAIR)r+=V{70,60,60}*(.6f*s(.12f,.03f,abs(n.y-.42f)));
 if(shiny)r+=V{200,190,170}*(.8f*s(.8f,.86f,sp)+.3f*s(.1f,.04f,abs(R.y-.2f)));
 return r;
}
// ---- geometry passes ----
void voxelise(Stage&d){
 struct Cell{V c;int m,pr;};unordered_map<uint64_t,Cell> A[2];float S[2]={.05f,.15f};vector<Face> keep;
 for(auto&f:d.faces){if(f.m==PANE||f.m==HATCH){keep.push_back(f);continue;}
  int g=f.m==SET||f.m==DECOR;float q=S[g];V a=d.verts[f.a].p,b=d.verts[f.b].p,c=d.verts[f.c].p,col=d.verts[f.a].col;
  int nn=max(1,min(60,int(max(len(b-a),max(len(c-a),len(c-b)))/(q*.7f))+1));int pr=f.m==INK?3:f.m==BRIGHT?4:f.m==PAINT?2:1;
  for(int i=0;i<=nn;i++)for(int j=0;j<=nn-i;j++){V p=a+(b-a)*(i/float(nn))+(c-a)*(j/float(nn));
    uint64_t X=uint64_t(int(floorf(p.x/q))+100000),Yy=uint64_t(int(floorf(p.y/q))+100000),Zz=uint64_t(int(floorf(p.z/q))+100000),k=X<<40|Yy<<20|Zz;
    auto it=A[g].find(k);if(it==A[g].end())A[g].emplace(k,Cell{col,f.m,pr});else if(pr>it->second.pr)it->second={col,f.m,pr};}}
 d.faces=keep;
 for(int g=0;g<2;g++)for(auto&[k,c]:A[g]){float q=S[g];int I[3]={int(k>>40),int((k>>20)&0xfffff),int(k&0xfffff)};V o{(I[0]-100000)*q,(I[1]-100000)*q,(I[2]-100000)*q};
  V col=c.c*(1+.05f*bipolar(uint32_t(k*2654435761u)));
  for(int ax=0;ax<3;ax++)for(int sg=0;sg<2;sg++){int J[3]={I[0],I[1],I[2]};J[ax]+=sg?1:-1;if(A[g].count(uint64_t(J[0])<<40|uint64_t(J[1])<<20|uint64_t(J[2])))continue;
   V n=(ax==0?X:ax==1?Y:Z)*(sg?1.f:-1.f),u=ax==0?Z:X,v=ax==1?Z:Y,b=o+(sg?(ax==0?X:ax==1?Y:Z)*q:V{});int B=d.verts.size();
   for(int i=0;i<4;i++)d.verts.push_back({b+u*(q*(i&1))+v*(q*(i>>1)),col,V{float(i&1),float(i>>1),0},n});
   int m=c.m==BRIGHT?BRIGHT:CLOTH;d.faces.push_back({B,B+1,B+2,m});d.faces.push_back({B+1,B+3,B+2,m});}}
}
void fibres(Stage&d){
 int n=d.faces.size();for(int k=0;k<n;k++){Face f=d.faces[k];if(f.m<=INK||f.m==PAINT||f.m==METAL||f.m==GOLD||f.m==EYE||f.m==GLAZE||f.m==HATCH||f.m==SPECK)continue;
  Vertex a=d.verts[f.a],b=d.verts[f.b],c=d.verts[f.c];float ar=.5f*len(cross(b.p-a.p,c.p-a.p))*6200;int q=int(ar)+(rnd(k*7+1)<frac(ar));
  for(int i=0;i<q;i++){uint32_t e=k*97+i*13;float u=rnd(e),v=rnd(e+1);if(u+v>1){u=1-u;v=1-v;}
   V p=a.p*(1-u-v)+b.p*u+c.p*v,N=norm(a.n*(1-u-v)+b.n*u+c.n*v),T=norm(V{bipolar(e+2),bipolar(e+3)-.25f,bipolar(e+4)}),w=norm(cross(N,T))*.0021f;
   V tip=p+N*(.007f+.019f*sq(rnd(e+5)))+T*.024f,col=a.col*(.86f+.34f*rnd(e+6));int B=d.verts.size();
   d.verts.push_back({p-w,col,p,N});d.verts.push_back({p+w,col,p,N});d.verts.push_back({tip,col*1.1f,p,N});d.faces.push_back({B,B+1,B+2,SPECK+100});}}
 for(auto&f:d.faces)if(f.m==SPECK+100)f.m=HAIR;
}
void mirrorAll(Stage&d){int nv=d.verts.size(),nf=d.faces.size();for(int i=0;i<nv;i++){auto v=d.verts[i];v.p.y=-v.p.y;v.n.y=-v.n.y;v.p.x+=min(.06f,.1f*abs(v.p.y))*sinf(v.p.y*30+d.frame*4);d.verts.push_back(v);}
 for(int i=0;i<nf;i++){auto a=d.faces[i];if(a.m!=PANE&&a.m!=SET)d.faces.push_back({a.a+nv,a.b+nv,a.c+nv,HATCH});}}
// ---- camera ----
struct Cam{V eye{0,1.3f,6},to{0,1.05f,0};float width=2.4f,roll=0;V focusAt{0,1,0};} C;
// width = how many metres fit across the 9:16 picture at the target (a person is 1.95 tall; 2.4 = full body, 1.1 = face, 4 = wide)
void cam(V eye,V to,float width,float roll=0){C.eye=eye;C.to=to;C.width=width;C.roll=roll;C.focusAt=to;}
void film(Stage&d,float t);                         // you write this
void sprint(Stage&d,int up){
 int w=d.w,h=d.h;vector<unsigned char> o(size_t(w)*h*3);
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=y*w+x;V c=d.image[i];
   if(look==WOOD_){float g=noise2(x*.012f*1080/w,y*.22f*1080/w)*.5f+noise2(x*.03f*1080/w,y*.7f*1080/w)*.5f;float L=.3f*c.x+.55f*c.y+.15f*c.z;c=mix(gray(L)*V{1.04f,.98f,.86f},c,.72f);c=c*V{.98f,.95f,.86f}*(1+.075f*g)+V{12,9,3};}
   if(look==COMIC)c=c*V{1,.985f,.93f}*(1+.02f*noise2(x*.4f,y*.4f));
   if(look==PIXEL){auto q=[](float v){return floorf(clamp(v,0.f,255.f)/21.25f+.5f)*21.25f;};c={q(c.x),q(c.y),q(c.z)};}
   float vg=look==PIXEL||look==COMIC?0:sq(x/float(w)-.5f)+sq(y/float(h)-.5f);c=c*(1-(look==NEON||look==NIGHT?.42f:.24f)*vg);
   float n=look==PIXEL||look==VOXEL?0:bipolar(i+uint32_t(d.frame*24)*HZ)*1.4f;
   auto cv=[&](float v){if(v>220)v=220+35*(1-expf(-(v-220)/35));return (unsigned char)clamp(v+n+.5f,0.f,255.f);};o[i*3]=cv(c.x);o[i*3+1]=cv(c.y);o[i*3+2]=cv(c.z);}
 if(up==1){fwrite(o.data(),1,o.size(),stdout);return;}
 vector<unsigned char> r(size_t(w)*up*3);for(int y=0;y<h;y++){for(int x=0;x<w*up;x++)memcpy(&r[x*3],&o[(y*w+x/up)*3],3);for(int k=0;k<up;k++)fwrite(r.data(),1,r.size(),stdout);}
}
void Stage::run(int fi){
 frame=fi/24.f;verts.clear();faces.clear();W=World{};C=Cam{};
 facetAll=look==ORIGAMI;penW=look==NIGHT||look==DAY?1.f:look==WOOD_?1.35f:look==COMIC?1.8f:look==PIXEL?.8f:0;
 film(*this,frame);
 bool soft=look==CLAY||look==FELT;view(C.eye,C.to,C.width,C.focusAt,soft?17:look==NEON?9:0,C.roll);keep=soft?.9f:1.2f;
 V at=C.to;at.y=min(at.y,1.2f);sun(W.sun,at,max(7.f,C.width*2.2f));softness=soft?.09f:.016f;
 if(look==VOXEL)voxelise(*this);if(look==FELT)fibres(*this);if(W.kind==1||W.mirror)mirrorAll(*this);
 raster<true>();raster<false>();resolve();
 if(look==NEON)glow(*this,170,.3f,.03f);else if(look==NIGHT)glow(*this,215,.16f,.03f);else if(look==CLAY||look==FELT)glow(*this,235,.08f,.02f);
 sprint(*this,upscale);
}
int main(int c,char**v){ // render LOOK WIDTH HEIGHT FIRST COUNT, or LOOK W H t:SECONDS
 if(c<5)return 2;const char*L[]={"night","day","clay","pixel","felt","origami","woodblock","comic","voxel","neon"};int k=-1;for(int i=0;i<10;i++)if(!strcmp(v[1],L[i]))k=i;if(k<0)return 3;look=k;
 int w=atoi(v[2]),h=atoi(v[3]);if(look==PIXEL){upscale=max(1,w/216);w/=upscale;h/=upscale;}
 Stage d('c',w,h);if(!strncmp(v[4],"t:",2)){d.run(int(atof(v[4]+2)*24+.5f));return 0;}
 for(int i=0,a=atoi(v[4]),n=atoi(v[5]);i<n;i++)d.run(a+i);
}
#include "cast.hpp"
#include "sets.hpp"
