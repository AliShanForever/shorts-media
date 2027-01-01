
from viral import *
K='#ff1f2d';Y='#ffe92e';O='#ff8a12'
def drops(c,P,z=.03):
    for(x,y,r) in P:
        L=Image.new('RGBA',(200,260));d=ImageDraw.Draw(L);d.polygon([(100,8),(36,150),(164,150)],fill='#fff');d.ellipse([30,90,170,240],fill='#fff');d.polygon([(100,34),(54,150),(146,150)],fill='#6fd6ff');d.ellipse([44,104,156,226],fill='#6fd6ff');d.ellipse([66,150,96,190],fill='#fff');c.put(L,x,y,z,rot=r)
# A ---------------------------------------------------------------- Bijli Rani 1
def A(l1='GAME OVER?',tg='2 LEFT!',n1='MOTH',n2='BIJLI',out='A.jpg'):
    c=Cover(1080,1920,'#3a0c70','#12062e');c.glow(.5,.36,1.1,'#ff2f7a',1.2,1);c.glow(.5,.30,.6,'#ffc04a',1.4,.8);c.rays(.5,.34,'#ff9ac0',11,.22);skyline(c,.56,'#1d0f45','#ffc861',3,.30,.16)
    c.put('cov.101.png',.5,.395,1.62,dark=.06,glow='#ff5a9a',gr=60,ga=.6,out='#1a0730',ow=8)
    c.glow(.5,1.0,1.0,'#07030f',1.0,.9,'mix');debris(c,['cov.112.png','cov.113.png','cov.113.png','cov.111.png'],13,.5,.50,4,.47,.66,(.06,.20));embers(c,70,'#ff9a3a',3)
    bolt(c,.05,.17,.10,.62,4,13);bolt(c,.96,.17,.93,.55,9,11)
    c.put('cov.100.png',.50,.775,1.06,out='#ffffff',ow=13,glow='#36e0ff',gr=55,shadow=.8,bright=1.08)
    drops(c,[(.10,.545,28),(.055,.60,40),(.70,.53,-30)],.05)
    bar(c,.05,.165,.40,1.,n1,'#35d96a');bar(c,.55,.165,.40,.12,n2,'#ff2a3a',False)
    ring(c,.868,.628,.152,K,.014,.62);tag(c,tg,.79,.425,.37,K,rot=5);arrow(c,.955,.462,.945,.572,-.16,.022)
    c.text(l1,.5,.812,.90,Y,grad=O,sw=.085,rot=-3);c.save(out,vig=.25)
# B ---------------------------------------------------------------- Bijli Rani 2
def B(l1='NO POWERS!',tg='HER',out='B.jpg'):
    c=Cover(1080,1920,'#0a1550','#4a1a6e');c.glow(.5,.32,1.15,'#ff5a1e',1.3,1);c.glow(.5,.26,.6,'#ffe08a',1.5,.9);c.rays(.5,.28,'#ffb070',12,.25);skyline(c,.70,'#1a1040','#ffb84a',8,.42,.22)
    c.put('cov.102.png',.5,.475,1.38,glow='#ff8a4a',gr=70,ga=.9,tint='#2a1a60',ta=.10,out='#1a0a2e',ow=9)
    c.glow(.47,.20,.40,'#ff2a12',1.6,.85);c.glow(.5,1.03,1.05,'#0a0626',.8,1,'mix')
    debris(c,['cov.110.png','cov.111.png'],15,.5,.40,7,.42,.66,(.05,.24),glow='#ff7a2a',gr=14,ga=.7);embers(c,110,'#ff7a1e',5)
    c.glow(.5,.70,.52,'#36e0ff',1.5,.95);c.put('cov.103.png',.5,.628,.37,out='#ffffff',ow=10,glow='#36e0ff',gr=45,bright=1.12)
    ring(c,.5,.628,.262,K,.016,1.);arrow(c,.10,.485,.250,.590,-.30,.030);tag(c,tg,.145,.450,.24,K,rot=-6)
    c.text(l1,.5,.813,.92,'#ffffff',sw=.085,rot=-2);c.save(out,vig=.25)
# C ---------------------------------------------------------------- Jungle Ka Boss
def snowtree(c,x,y,w,a='#1f7a5a'):
    L=Image.new('RGBA',(400,600));d=ImageDraw.Draw(L);d.rectangle([175,500,225,600],fill='#6a4228')
    for i,(t,b,r) in enumerate(((20,220,110),(130,360,150),(260,520,190))):d.polygon([(200,t),(200-r,b),(200+r,b)],fill=a);d.polygon([(200,t),(200-r*.45,t+(b-t)*.45),(200-r*.15,t+(b-t)*.36),(200+r*.1,t+(b-t)*.5),(200+r*.42,t+(b-t)*.42)],fill='#ffffff')
    c.put(L,x,y,w)
def C(l1='SHERU',l2='JAM GAYA?!',tg='HAHAHA!',out='C.jpg'):
    c=Cover(1080,1920,'#1f9df2','#bfeaff');c.glow(.5,.36,1.0,'#ffffff',1.4,.85);c.rays(.5,.40,'#c9f2ff',13,.45)
    d=ImageDraw.Draw(c.im);d.polygon([(-10,900),(190,560),(330,690),(560,420),(760,700),(900,560),(1100,820),(1100,1300),(-10,1300)],fill='#9cc4ea');d.polygon([(560,420),(470,532),(540,560),(590,530),(650,562)],fill='#fff');d.polygon([(190,560),(130,662),(190,640),(240,605)],fill='#fff');d.rectangle([0,860,1080,1920],fill='#eef8ff')
    for x,y,w in((.07,.33,.26),(.93,.31,.30),(.75,.37,.18)):snowtree(c,x,y,w)
    c.put('cov.106.png',.20,.385,.52,rot=9,shadow=.45,out='#ffffff',ow=9);splash(c,3,.72,36,1.2)
    c.put('cov.104.png',.53,.610,1.06,out='#ffffff',ow=14,shadow=.5,glow='#7fe0ff',gr=45)
    for o,a,k in((.690,20,'#ffffff'),(.702,20,'#57c8ff'),(.765,16,'#2aa4f4'),(.86,14,'#0f6fd8')):
        L=Image.new('L',(c.w,c.h));ImageDraw.Draw(L).polygon([(x,c.h*o+a*math.sin(x/95+o*40)+a*.5*math.sin(x/41)) for x in range(0,c.w+20,12)]+[(c.w,c.h),(0,c.h)],fill=255);c.im.paste(H(k),(0,0),L)
    R=np.random.default_rng(4)
    for x,y,w in((.08,.715,.22),(.93,.725,.24),(.24,.90,.20),(.80,.905,.26)):
        W=int(w*c.w);X,Y_=int(x*c.w),int(y*c.h);d=ImageDraw.Draw(c.im);p=[(X-W//2,Y_),(X-W//4,Y_-W//5),(X+W//3,Y_-W//6),(X+W//2,Y_+6),(X+W//5,Y_+W//9),(X-W//3,Y_+W//10)];d.polygon([(a,b+W//6) for a,b in p],fill='#8fc9f0');d.polygon(p,fill='#ffffff')
    splash(c,9,.72,14,.42);embers(c,120,'#ffffff',8,0,.75,(3,11))
    arrow(c,.975,.655,.625,.592,.22,.027);tag(c,tg,.50,.155,.40,'#ff8a12',rot=-7)
    c.text(l1,.5,.711,.38,'#ffffff',sw=.10,rot=-3);c.text(l2,.5,.803,.88,Y,grad=O,sw=.085,rot=-3);c.save(out,vig=.15)
def splash(c,seed,y,n,k):
    R=np.random.default_rng(seed);L=Image.new('RGBA',(c.w*2,c.h*2));d=ImageDraw.Draw(L)
    for i in range(n):
        u=R.random()*2-1;u=np.sign(u)*(.28+.72*abs(u));h=(.10+.26*R.random())*k*(1.1-.45*abs(u));x0=.5+u*.42;x1=.5+u*(.55+.25*R.random());r=.012+.026*R.random();col=[(205,242,255,255),(120,212,255,255),(255,255,255,255)][i%3];P=[((x0+(x1-x0)*q)*c.w*2,(y-h*(1-(1-q)**2))*c.h*2,r*(1-q*.75)*c.w*2) for q in np.linspace(0,1,30)]
        for X,Y_,r_ in P:d.ellipse([X-r_,Y_-r_,X+r_,Y_+r_],fill=col)
        X,Y_,r_=P[-1];Y_-=c.h*(.02+.03*R.random())*2;q=r_*1.5;d.ellipse([X-q,Y_-q*1.3,X+q,Y_+q*1.3],fill=col)
    L=L.resize((c.w,c.h),Image.LANCZOS);c.im.paste(L.convert('RGB'),(0,0),L.getchannel('A'))
# D ---------------------------------------------------------------- Lantern Tales
def D(out='D.jpg'):
    c=Cover(1080,1920,'#ffd21f','#ff8a0f');c.glow(.5,.27,.9,'#ffffff',1.4,.8);c.rays(.5,.28,'#fff3a8',16,.6);g=c.grid();c._add(np.clip((g[1]-c.h*.475+(g[0]-540)*.10)/2,0,1).astype(np.float32),'#070a2c','mix');c.glow(.5,.66,.85,'#4a2cff',1.5,.9)
    R=np.random.default_rng(3);d=ImageDraw.Draw(c.im)
    for i in range(90):x,y=R.random()*1080,1000+R.random()*900;r=1+4*R.random()**3;d.ellipse([x-r,y-r,x+r,y+r],fill='#b9b4ff')
    for i in range(26):
        a=i*6.283/26+.1;r0,r1=500+30*(i%2),640+90*(i%3);X,Y_=540,1230;P=[(X+math.cos(a)*r0,Y_+math.sin(a)*r0*.62),(X+math.cos(a+.05)*(r0+r1)/2,Y_+math.sin(a+.05)*(r0+r1)/2*.62),(X+math.cos(a-.03)*r1,Y_+math.sin(a-.03)*r1*.62)]
        if P[0][1]>980:d.line(P,fill='#8f6bff',width=7,joint='curve')
    def lid(p,y,w):
        e=eye(1500,p,cols=((40,150,190),(90,220,210),(10,60,90)));b=Image.new('RGBA',(1700,1150));d=ImageDraw.Draw(b);m=Image.new('L',b.size);m.paste(e.getchannel('A'),(100,80));o=m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(14)).point(lambda v:255 if v>14 else int(v*18));b.paste((20,12,30),(0,0),o);b.paste(e,(100,80),e)
        for i in range(13):u=-.86+i*.1433;px=850+u*750;py=80+495-465*(max(0,1-abs(u)**2.2))**.9*.98;d.polygon([(px-24,py+10),(px+24,py+10),(px+u*130,py-130-40*(1-abs(u)))],fill=(20,12,30))
        c.put(b,.5,y,w,shadow=.4)
    lid(.17,.315,.90);lid(.88,.630,1.02)
    c.put('cov.116.png',.865,.190,.22,rot=180,glow='#fff6c0',gr=30,out='#ffffff',ow=6);c.put('cov.117.png',.895,.505,.20,rot=180,dark=.35,out='#ffffff',ow=5)
    tag(c,'LIGHT ON',.235,.168,.36,'#ff7a00',rot=-5)
    ring(c,.5,.633,.262,K,.016);tag(c,'LIGHT OFF',.205,.500,.36,'#3a22c8',rot=-5);arrow(c,.94,.765,.745,.695,.28,.027)
    c.text('WHY 30 MIN?!',.5,.815,.93,Y,grad=O,sw=.085,rot=-2);c.save(out,vig=.2)
# E ---------------------------------------------------------------- Second Look Daily
def E(out='E.jpg'):
    c=Cover(1080,1920,'#0aa85a','#04522e');c.glow(.5,.28,.95,'#d8ff9a',1.4,.8);c.rays(.5,.28,'#a8ffb0',14,.35);g=c.grid();c._add(np.clip((g[1]-c.h*.535+(g[0]-540)*.13)/2,0,1).astype(np.float32),'#b3121f','mix');c.glow(.34,.70,.62,'#ff9a3a',1.4,.95)
    for i,(x,y,w,r) in enumerate(((.08,.16,.20,20),(.93,.20,.22,-25),(.10,.42,.17,-35),(.95,.40,.18,40),(.80,.135,.14,10),(.25,.13,.13,-15))):c.put('cov.115.png',x,y,w,rot=r,shadow=.4,blur=2 if i<2 else 0)
    c.put('cov.118.png',.5,.370,.86,out='#ffffff',ow=12,shadow=.6,glow='#caffb0',gr=45)
    c.put('cov.109.png',.285,.665,.40,rot=8,out='#ffffff',ow=12,shadow=.8,glow='#ffd08a',gr=45);embers(c,60,'#ffd87a',6,.55,.9)
    c.text('$1,000,000',.5,.462,.92,'#ffffff',sw=.085,rot=-7.4);c.text('1¢?',.755,.668,.40,Y,grad=O,sw=.085,rot=-4)
    ring(c,.285,.665,.250,Y,.016)
    v=Image.new('RGBA',(300,300));d=ImageDraw.Draw(v);d.ellipse([6,6,294,294],fill='#fff');d.ellipse([22,22,278,278],fill='#111');f=ImageFont.truetype(F['anton'],150);d.text((150,142),'OR',font=f,fill='#fff',anchor='mm');c.put(v,.5,.538,.17,shadow=.6)
    c.text('PICK ONE!',.5,.807,.76,'#ffffff',sw=.085,rot=-2);c.save(out,vig=.18)
# F ---------------------------------------------------------------- Paper Age History, 16:9
def Fp(out='F.jpg'):
    c=Cover(1920,1080);c.im=Image.open('eng/out/thumbnail.jpg').convert('RGB');c.glow(.0,.6,.5,'#7a2a00',1.1,.45,'mix')
    c.put('wife.png',.125,.70,.38,out='#ffffff',ow=12,shadow=.7)
    tag(c,'REAL',.440,.135,.155,'#18a34a',rot=-7);tag(c,'FAKE',.835,.135,.155,K,rot=7)
    arrow(c,.945,.44,.750,.455,.25,.030);c.text('SHE',.365,.545,.17,'#ffffff',sw=.09,rot=-2);c.text('KNEW?',.375,.785,.26,Y,grad=O,sw=.085,rot=-2)
    c.im=c.im.resize((1280,720),Image.LANCZOS);c.w,c.h=1280,720;c.save(out,vig=.15)
if __name__=='__main__':
    A();B();C();D();E();Fp()
    A('KHEL KHATAM?','SIRF 2!','PARWANA','BIJLI','Aur.jpg');B('TAAQAT KHATAM!','BIJLI','Bur.jpg')
