const fs=require('fs'),L=require('./parts.js');const {K,word}=L,Q=require('./roti.js').X;
const c=L.createCanvas(1080,1920),x=c.getContext('2d');x.save();x.translate(540,700);x.scale(1.25,1.25);x.translate(-540,-640);Q.klass(x,2,'rain');x.restore();x.fillStyle='rgba(14,20,40,.35)';x.fillRect(0,0,1080,1920);
L.at(x,500,700,1.72,()=>K.kid(x,'son',{...Q.BOY,turn:.15,gx:.35,gy:.45,sad:1,tear:.8,open:1,wide:1,lit:1,lb:1}));
Q.dabba(x,500,1270,1.15,'roti',{q:.62});K.hand(x,790,1160,1.5,-2.35,{sk:Q.SIR.skin,curl:.5,arm:1200,sleeve:Q.SIR.kurta,sy:240,mir:-1});
L.light(x,'#7287a0',[[900,420,1600,'#ffbe70',1.35],[500,1250,600,'#ffd28a',.5]]);L.finish(x,0,.7);
word(x,'मास्टरजी मेरा टिफ़िन',1560,128,'#ffffff');word(x,'क्यों खा जाते थे?',1712,142,'#ffd23e');
fs.writeFileSync('roti.cover.jpg',c.toBuffer('image/jpeg',92));
