// node engine.js cover maa.cover.js
const fs=require('fs'),L=require('./parts.js');const {K,S,word}=L;
const c=L.createCanvas(1080,1920),x=c.getContext('2d');x.save();x.translate(540,960);x.scale(2.1,2.1);x.translate(-520,-980);S.house(x,{tally:7});x.restore();x.fillStyle='rgba(12,8,34,.5)';x.fillRect(0,0,1080,1920);
L.glow(x,560,1250,1000,'#ff8a2c',.5);x.save();x.translate(540,720);x.scale(1.5,1.5);K.ma(x,{blind:1,sad:1,tear:1,smile:.15,grey:.95,lit:1,lb:1,turn:0,open:1,wide:1,gy:-.2});x.restore();
const h=(X,m,r)=>K.hand(x,X,1365,1.15,r,{curl:.75,mir:m,arm:800,sleeve:'#e9dcc4',sy:230,bangle:1,back:0});L.diya(x,500,1330,1.5,1,{fs:1.25});h(300,1,.3);h(880,-1,-.3);
L.light(x,'#4a5896',[[630,1230,1500,'#ffb868',1.6]]);L.glow(x,632,1230,520,'#ff9a3c',.6);L.finish(x,0,.7);
word(x,'अंधी माँ का',1530,128,'#ffffff');word(x,'दीया किसके लिए?',1690,142,'#ffd23e');
fs.writeFileSync('maa.cover.jpg',c.toBuffer('image/jpeg',92));
