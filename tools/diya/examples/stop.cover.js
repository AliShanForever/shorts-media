const fs=require('fs'),L=require('./parts.js');const {K,S,word}=L,Q=require('./stop.js').X;
const c=L.createCanvas(1080,1920),x=c.getContext('2d');S.sky(x,0,{});S.city(x,0);x.fillStyle='rgba(8,10,34,.55)';x.fillRect(0,0,1080,1920);const h=Q.busFront(x,540,1690,1.72,0,{hl:1,still:1,nodr:1});x.fillStyle='rgba(10,8,30,.35)';x.fillRect(0,0,1080,1920);
L.at(x,540,900,1.5,()=>K.kaka(x,{...Q.KHAKI,turn:.05,gx:.1,gy:-.5,sad:1,smile:.35,tear:1,open:1,wide:1,lit:1,lb:1}));
L.light(x,'#5563a0',[[540,900,1300,'#ffcf8a',1.1],...h.map(p=>[p[0],p[1],700,'#ffe2a0',1.2])]);for(const p of h)L.glow(x,p[0],p[1],460,'#fff0c0',.8);L.finish(x,0,.7);
word(x,'ख़ाली स्टॉप पर',1530,132,'#ffffff');word(x,'बस क्यों रुकती थी?',1690,142,'#ffd23e');
fs.writeFileSync('stop.cover.jpg',c.toBuffer('image/jpeg',92));
