#include "kit.hpp"
// every set and prop: python3 film.py still setsheet day 0,1,2,3,4,5,6,7,8,9,10,11
void film(Stage&d,float t){int k=int(t+.01f);cam({0,1.35f,6.4f},{0,1.15f,0},2.9f);
 switch(k){case 0:setVillage(d,NOON,1);break;case 1:setCity(d,EVENING,2);break;case 2:setLake(d,SUNSET,3);boat(d,{0,0,-.5f},rgb(0xf0593f),1.2f,.05f);break;case 3:setDesert(d,NOON,4);break;case 4:setSnow(d,NOON,5);break;case 5:setRoom(d,NOON,0);table(d,{0,0,0});cup(d,{-.3f,.7f,.05f},rgb(0xe0503f),1.1f);book(d,{.22f,.72f,.05f},rgb(0x2f7fc4),.92f);break;case 6:setStage(d,1);break;
 case 7:setSpace(d,1);planet(d,{0,1.2f,-1},.75f,rgb(0x2f7fd0),rgb(0x58b45a),t);planet(d,{-1,2.5f,-3},.45f,rgb(0xe0a060),rgb(0xc98048),0,true);moon(d,{.95f,2.1f,-1},.2f);break;
 case 8:setPlain(rgb(0xffd23f));bulb(d,{-.6f,1.5f,0},1,true);clock_(d,{.6f,1.9f,0},.42f,10.15f);hourglass(d,{-.6f,.2f,0},.4f);pot(d,{.6f,.2f,0});sprout(d,{.6f,.5f,0},1);break;
 case 9:setPlain(rgb(0x7fd0e8));coin(d,{-.6f,1.9f,0},.36f,.5f);coins(d,{.6f,1.4f,0},9);heart(d,{-.6f,.7f,0},.36f);door(d,{.55f,.0f,0},.6f);break;
 case 10:setVillage(d,EVENING,3);break;case 11:setJungle(d,SUNSET,8);break;}}
