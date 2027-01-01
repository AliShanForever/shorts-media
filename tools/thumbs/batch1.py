"""batch 1 (2027-01-02): eleven finished covers to copy from. fig() stands a whole figure with its head at `top`, so no flat cut shows."""
from layouts import *
import sys
P=lambda n:f'cov.{n}.png'
R_='#ff1f2d'
def crop(n,y1=1.,y0=0.):   # upper part of a figure
    a=Image.open(P(n)).convert('RGBA');a=a.crop(a.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox());return a.crop((0,int(a.height*y0),a.width,int(a.height*y1)))
def fig(c,n,x,top,w,**o):   # whole figure, top of its head at `top`: the legs run out of the picture, so no flat cut shows
    a=crop(n);c.put(a,x,top+w*c.w*a.height/a.width/2/c.h,w,**o)
def paper(title,name,marks,num,old=False,hide=False):
    L=Image.new('RGBA',(800,1040));d=ImageDraw.Draw(L);d.rounded_rectangle([4,4,796,1036],16,fill='#e9cf8e' if old else '#ffffff')
    for y in range(190,1030,62):d.line([20,y,780,y],fill='#d2b06a' if old else '#bcd8f5',width=4)
    f=lambda z:ImageFont.truetype(F['anton'],z);d.text((400,80),title,font=f(84),fill='#27364f',anchor='mm');d.text((60,140),name,font=f(54),fill='#3c5fc0')
    for i,t in enumerate(marks):d.text((80,228+i*84),t,font=f(58),fill='#3a4a66');X=650;Y_=268+i*84;d.line([X-26,Y_-26,X+26,Y_+26],fill=R_,width=13);d.line([X-26,Y_+26,X+26,Y_-26],fill=R_,width=13)
    d.ellipse([200,520,600,920],outline=R_,width=20);d.text((400,668),num,font=f(200),fill=R_,anchor='mm');d.line([280,785,520,785],fill=R_,width=12);d.text((400,848),'100',font=f(86),fill=R_,anchor='mm');return L
def ghost():
    L=Image.new('RGBA',(900,1200));d=ImageDraw.Draw(L);d.ellipse([60,40,840,820],fill='#fff');d.rectangle([60,430,840,1000],fill='#fff')
    for i in range(4):d.ellipse([60+i*195,900,255+i*195,1130],fill='#fff')
    for x in(290,610):d.ellipse([x-80,300,x+80,520],fill='#120a24');d.ellipse([x-24,420,x+24,470],fill='#ff2a3a')
    d.ellipse([340,590,560,890],fill='#120a24');return L
def night(c,y,seed=3):
    R=np.random.default_rng(seed);d=ImageDraw.Draw(c.im)
    for i in range(70):x,q=R.random()*c.w,R.random()*c.h*y;r=1+4*R.random()**3;d.ellipse([x-r,q-r,x+r,q+r],fill='#e8e4ff')
def half(c,y,sl,k):g=c.grid();c._add(np.clip((g[1]-c.h*y+(g[0]-540)*sl)/2,0,1).astype(np.float32),k,'mix')
def c1(o):
    c=Cover(1080,1920,'#8a0f4a','#3a0526');c.glow(.5,.33,1.05,'#ff9a2a',1.3,1);c.rays(.5,.33,'#ffd070',14,.35)
    d=ImageDraw.Draw(c.im)
    for i in range(9):
        for j in range(3+(i*5)%4):x=60+i*120;y=20+j*52;d.ellipse([x-24,y-24,x+24,y+24],fill=['#ff8a12','#ffc52e'][j%2])
    fig(c,130,.60,.035,1.02,out='#fff',ow=12,glow='#ffb04a',gr=55,shadow=.5);c.glow(.3,.95,.9,'#2a0218',1,.9,'mix')
    fig(c,131,.29,.385,.66,out='#fff',ow=13,shadow=.8,glow='#ffe9a0',gr=35);drops(c,[(.06,.60,25),(.50,.585,-25)],.055)
    tag(c,'HA HA HA!',.22,.235,.36,'#ff7a00',rot=-8);tag(c,'DULHA',.83,.600,.28,K,rot=5);arrow(c,.90,.645,.60,.600,-.30,.026)
    c.text('SHAADI RUKI?!',.5,.815,.93,Y,grad=O,sw=.085,rot=-3);embers(c,60,'#ffd070',3);c.save(o,vig=.25)
def c2(o):
    c=Cover(1080,1920,'#37b6ff','#0a5fd0');c.glow(.5,.30,1,'#ffffff',1.4,.7);c.rays(.5,.3,'#d8f3ff',14,.35);d=ImageDraw.Draw(c.im);d.rectangle([0,600,1080,1290],fill='#d9402c');d.rectangle([0,596,1080,640],fill='#fff0d8')
    for i in range(4):d.rounded_rectangle([40+i*265,700,250+i*265,930],20,fill='#bfeaff')
    d.rectangle([0,1290,1080,1920],fill='#c9b28a');c.glow(.5,1.02,1,'#1a0a10',1,.8,'mix')
    fig(c,132,.60,.045,1.04,out='#fff',ow=12,glow='#ffe08a',gr=40,shadow=.6)
    fig(c,133,.27,.450,.62,out='#fff',ow=13,shadow=.8);drops(c,[(.06,.615,25),(.42,.60,-25),(.10,.665,20)],.055)
    tag(c,'SIRF 5 MINUTE!',.27,.20,.46,'#1a3fb0',rot=-6)
    for i,(x,y,r) in enumerate(((.90,.60,20),(.72,.70,-18),(.93,.735,38))):c.put(P(115),x,y,.24,rot=r,shadow=.5,out='#fff',ow=5)
    arrow(c,.66,.455,.40,.535,.25,.026);c.text('5000 FINE?!',.5,.818,.92,Y,grad=O,sw=.085,rot=-3);c.save(o,vig=.2)
def c3(o):
    c=Cover(1080,1920,'#0c1450','#1a0a3a');c.glow(.55,.24,1.0,'#37e0b0',1.3,.9);c.rays(.55,.24,'#8affd8',12,.2);night(c,.5)
    c.put(ghost(),.60,.300,.72,rot=-6,glow='#7affe0',gr=70);c.glow(.3,1,1,'#0a0424',1,.9,'mix')
    fig(c,134,.46,.350,1.0,out='#fff',ow=13,shadow=.7,glow='#b0a0ff',gr=40);drops(c,[(.12,.47,30),(.80,.475,-30),(.07,.535,35)],.055)
    tag(c,'PEHELWAN',.22,.345,.36,K,rot=-7);arrow(c,.10,.385,.27,.475,-.28,.027);c.text('DAR GAYA?!',.5,.812,.90,Y,grad=O,sw=.085,rot=-3);embers(c,50,'#7affe0',4);c.save(o,vig=.3)
def c4(o):
    c=Cover(1080,1920,'#12206a','#2a0a3a');c.glow(.5,.36,.95,'#ffb02a',1.3,1);c.rays(.5,.36,'#ffd070',13,.3);night(c,.3,5);d=ImageDraw.Draw(c.im)
    for i in range(10):d.polygon([(i*108,0),(i*108+108,0),(i*108+108,170),(i*108+54,205),(i*108,170)],fill=['#e8302a','#ffffff'][i%2])
    a=crop(153);b=Image.new('RGBA',a.size,(14,8,30,255));b.putalpha(a.getchannel('A'));c.put(b,.5,.200+1.0*1080*b.height/b.width/2/1920,1.0,out='#ffcf5a',ow=12,glow='#ff8a1e',gr=60)
    for x in(.44,.56):
        X,Y_=x*1080,.335*1920;d=ImageDraw.Draw(c.im);d.ellipse([X-42,Y_-50,X+42,Y_+50],fill='#fff');d.ellipse([X-18,Y_-10,X+18,Y_+34],fill='#e01020')
    c.text('?',.5,.560,.20,'#ffffff',sw=.08)
    for x,y,w,r in((.15,.665,.25,0),(.86,.655,.28,40),(.36,.705,.20,80),(.64,.70,.22,120),(.08,.45,.13,20),(.93,.44,.15,60)):c.put(P(136),x,y,w,rot=r,shadow=.5,out='#fff',ow=7)
    tag(c,'LADDOO GAYAB!',.32,.170,.50,K,rot=-5);arrow(c,.95,.235,.70,.315,.28,.028);c.text('CHOR KAUN?!',.5,.815,.92,Y,grad=O,sw=.085,rot=-3);embers(c,50,'#ffd070',4);c.save(o,vig=.25)
def c5(o):
    c=Cover(1080,1920,'#a3122e','#3a0616');c.glow(.5,.45,1,'#ffb52a',1.3,1);c.rays(.5,.45,'#ffe08a',16,.35)
    fig(c,137,.5,.035,.98,out='#fff',ow=11,glow='#ff8a4a',gr=45,shadow=.5);c.glow(.5,1,1,'#22030c',1,.9,'mix')
    c.glow(.56,.60,.5,'#fff0a0',1.4,1);c.put(P(138),.58,.575,.58,rot=-8,out='#fff',ow=13,shadow=.8,glow='#ffe070',gr=50)
    fig(c,139,.17,.515,.46,out='#fff',ow=11,shadow=.8)
    ring(c,.59,.598,.325,K,.016);tag(c,'50 RUPAYE?',.22,.470,.38,'#18a34a',rot=-6);arrow(c,.97,.475,.80,.545,.25,.026);c.text('ANDAR KYA HAI?!',.5,.818,.94,Y,grad=O,sw=.085,rot=-3);embers(c,70,'#ffe08a',4);c.save(o,vig=.25)
def c6(o):
    c=Cover(1080,1920,'#1a6fe0','#0a1f6a');c.glow(.4,.3,1,'#8ae0ff',1.3,.8);c.rays(.4,.3,'#c8f0ff',14,.3);half(c,.50,.9,'#c23a12');c.glow(.85,.66,.6,'#ffb04a',1.3,.9)
    c.put(paper('MATHS TEST','Zain',['12 x 7 = 74','5 + 9 = 20','48 / 6 = 9'],'38'),.30,.295,.50,rot=7,out='#fff',ow=9,shadow=.7)
    c.put(paper('MATHS TEST','Abba',['? ? ? ? ?','? ? ? ? ?','? ? ? ? ?'],'??',True),.735,.345,.46,rot=-8,out='#fff',ow=9,shadow=.7)
    fig(c,140,.31,.475,.70,out='#fff',ow=13,shadow=.8);fig(c,141,.79,.505,.56,out='#fff',ow=12,shadow=.8)
    ring(c,.735,.390,.155,Y,.016);arrow(c,.55,.515,.655,.445,.22,.026);c.text('ABBA KE KITNE?!',.5,.818,.94,Y,grad=O,sw=.085,rot=-3);drops(c,[(.06,.54,25),(.56,.56,-25)],.05);c.save(o,vig=.2)
def c7(o):
    c=Cover(1080,1920,'#2a1a8a','#120638');c.glow(.5,.40,1,'#ffb52a',1.3,1);c.rays(.5,.38,'#ffe08a',15,.32);night(c,.25)
    for i in range(15):
        a=-1.57+(i-7)*.20;q=.30+.22*((i*7)%5)/4;c.put(P(109),.53+math.cos(a)*q*1.1,.36+math.sin(a)*q*.62,.10+.03*(i%3),rot=i*40,shadow=.4,out='#fff',ow=5)
    c.put(P(142),.56,.455,.80,out='#fff',ow=13,shadow=.7,glow='#ffcf5a',gr=55);c.glow(.4,1,1,'#0c0426',1,.9,'mix')
    fig(c,143,.28,.520,.66,out='#fff',ow=13,shadow=.8);tag(c,'CHOR AAYA!',.76,.615,.40,K,rot=6);arrow(c,.90,.145,.63,.250,.25,.028)
    c.text('PAISE BADH GAYE?!',.5,.818,.95,Y,grad=O,sw=.085,rot=-3);embers(c,60,'#ffe08a',4);c.save(o,vig=.25)
def c8(o):
    c=Cover(1080,1920,'#141a6a','#3a1250');c.glow(.68,.22,.75,'#fff0b0',1.2,1);night(c,.5,8);skyline(c,.62,'#1d1550','#ffc861',5,.28,.3)
    fig(c,144,.66,.030,.84,out='#fff',ow=12,glow='#ffd070',gr=45,shadow=.6);c.glow(.3,1,1,'#0a0424',1,.9,'mix')
    fig(c,145,.24,.510,.56,out='#fff',ow=13,shadow=.8,glow='#6ac0ff',gr=30);drops(c,[(.17,.685,0),(.32,.685,0),(.95,.19,-25)],.05)
    tag(c,'RAAT 10 BAJE',.22,.170,.42,'#3a22c8',rot=-6);ring(c,.66,.650,.25,K,.015,.72);arrow(c,.25,.400,.47,.575,.25,.026)
    c.text('JHOOTH KYUN?!',.5,.818,.92,Y,grad=O,sw=.085,rot=-3);c.save(o,vig=.25)
def c9(o):
    c=Cover(1080,1920,'#3a4a9a','#2a3580');c.glow(.5,.28,.9,'#8aa0ff',1.3,.7);half(c,.475,.12,'#ff5a8a');c.glow(.5,.68,.85,'#ffd23f',1.3,1);c.rays(.5,.68,'#fff0a0',16,.25,r=.9)
    half_=c.im.copy();c.put(crop(146,.68),.47,.300,.74,out='#fff',ow=12,shadow=.6)
    c.im.paste(half_.crop((0,960,1080,1920)),(0,960));fig(c,147,.46,.475,1.0,out='#fff',ow=12,shadow=.5)
    c.put(P(148),.72,.405,.16,rot=62,out='#fff',ow=8,shadow=.5);c.put(P(148),.80,.735,.18,rot=75,out='#fff',ow=8,shadow=.5)
    tag(c,'SELF',.16,.195,.25,'#3a22c8',rot=-6);tag(c,'FRIEND',.17,.515,.30,K,rot=-6);c.text('NOTHING?!',.5,.818,.86,Y,grad=O,sw=.085,rot=-3);c.save(o,vig=.2)
def c10(o):
    c=Cover(1080,1920,'#20c8e8','#0a5aa8');c.glow(.35,.35,1,'#ffffff',1.3,.8);c.rays(.35,.36,'#d0fbff',14,.35);half(c,.60,.8,'#ff9a12');c.glow(.85,.62,.5,'#ffe96a',1.3,.9)
    fig(c,149,.36,.150,.90,out='#fff',ow=13,shadow=.6);c.put(P(150),.75,.640,.50,out='#fff',ow=13,shadow=.8)
    v=Image.new('RGBA',(300,300));d=ImageDraw.Draw(v);d.ellipse([6,6,294,294],fill='#fff');d.ellipse([22,22,278,278],fill=K);d.text((150,142),'=?',font=ImageFont.truetype(F['anton'],150),fill='#fff',anchor='mm');c.put(v,.60,.53,.17,shadow=.6)
    tag(c,'YOUR FINGER',.70,.200,.42,K,rot=6);arrow(c,.86,.245,.50,.335,.25,.028);tag(c,'TYRE',.86,.505,.22,'#111111',rot=6);c.text('SAME TRICK?!',.5,.818,.92,Y,grad=O,sw=.085,rot=-3);c.save(o,vig=.18)
def c11(o):
    c=Cover(1080,1920,'#10b8a0','#064a50');c.glow(.5,.32,1,'#eaff8a',1.3,.9);c.rays(.5,.32,'#d8ffb0',15,.35)
    fig(c,151,.5,.050,1.16,out='#fff',ow=13,shadow=.6)
    X,Y_,r=540,1130,262;d=ImageDraw.Draw(c.im);d.ellipse([X-r,Y_-r,X+r,Y_+r],fill='#4a0a2a');c.glow(.5,Y_/1920,.28,'#ff5a7a',1.2,.9);c.put(P(152),.5,Y_/1920,.38,shadow=.5);ring(c,.5,Y_/1920,.25,K,.018)
    tag(c,'GRRRR!',.17,.185,.32,'#ff7a00',rot=-9);arrow(c,.96,.500,.755,.560,.25,.028);c.text("WHAT'S INSIDE?!",.5,.825,.94,Y,grad=O,sw=.085,rot=-3);c.save(o,vig=.2)
if __name__=='__main__':
    for k in (sys.argv[1].split(',') if len(sys.argv)>1 else '1 2 3 4 5 6 7 8 9 10 11'.split()):globals()['c'+k](f'n{k}.jpg')
