from synth import *
# Sheru: slow dhol swagger, holds its breath for the chick
D=json.load(open('sheru.json'));tr=T(D['total']);b=1/1.75
i=0;t=0
while t<21.5:
    on=t<4.9 or t>15.9
    if on:
        tr.add(t,dha(),.9);tr.add(t+b*.5,tak(),.28,.2);tr.add(t+b*.75,dha(95,.25),.35)
        if i%2:tr.add(t,tak(520),.42,-.2);tr.add(t+b*.25,tak(620,.09),.18,.3)
        r=[38,38,41,36][(i//2)%4];tr.add(t,bass(r),.4);tr.add(t+b*.5,bass(r+12,.2),.22)
        for q,mm in enumerate([[62,65],[69,68],[65,62],[60,57]][i%4]):tr.add(t+q*b*.5,pluck(mm,.5),.3,.3-.6*q)
    i+=1;t+=b
for k in range(8):tr.add(4.9+k*.028,tak(500-k*25,.08),.18)
for t0 in (5.1,5.75,6.4,7.0):tr.add(t0,pluck(50,1),.22)
for q,mm in enumerate((74,77,81)):tr.add(9.45+q*.09,pluck(mm,.5),.2)
for t0,ms in((10.2,(38,50)),(11.8,(41,53)),(13.5,(43,55)),(14.7,(45,57))):
    for mm in ms:tr.add(t0,pad(mm,2.0),.7)
tr.add(16.0,whoosh(.5),.35)
for q in range(9):tr.add(16.3+q*.2,pop(),.12,.4-.09*q)
for q,mm in enumerate((74,78,81,86)):tr.add(19.75+q*.07,pluck(mm,1.4),.32)
tr.add(20.6,dha(60,.6),1);finish('sheru',tr,D,.62,.5)
# Lantern: pizzicato tiptoe, then the tickle breaks loose
D=json.load(open('lantern.json'));tr=T(D['total']);b=.3;t=0;i=0;A=[[60,64,67,64],[57,60,64,60],[53,57,60,57],[55,59,62,65]]
while t<14.0:
    if not 8.75<t<10.5:
        fast=t>=10.5;c=A[(i//8)%4];tr.add(t,pluck(c[i%4]+(12 if fast else 0),.4,.3),.32,(-.3,.3)[i%2])
        if i%4==0:tr.add(t,pluck(c[0]-24,.7),.5)
        if i%2:tr.add(t,shk(),.16)
        if fast:tr.add(t,dha(80,.2),.4*(i%2==0));tr.add(t+b/2,shk(),.12);tr.add(t+b/2,pluck(c[(i+2)%4]+24,.3),.18)
    i+=1;t+=b
tr.add(2.42,pop(),.5);tr.add(6.42,pop(),.5);tr.add(6.85,slide(900,220,.85),.22);tr.add(8.98,whoosh(.45),.4)
for q in range(4):tr.add(9.6+q*.22,pluck(48+q,.3),.4)
tr.add(10.5,slide(300,1500,.35),.26);tr.add(10.72,thud(),.6)
for q in range(12):tr.add(10.8+q*.21,pop(),.14,(-.5,.5)[q%2])
for mm in(60,64,67,72):tr.add(13.75,pluck(mm,1),.35)
finish('lantern',tr,D,.6,.42)
# Jugnu: A minor, strings, santoor and flute
D=json.load(open('jugnu.json'));B=D['bar'];tr=T(D['total']);ch=[[45,57,60,64],[41,53,57,60],[48,55,60,64],[43,55,59,62],[45,57,60,64],[45,57,60,64]]
for k,c in enumerate(ch):
    t0=k*B
    for mm in c:tr.add(t0,pad(mm,B*1.25),.62)
    tr.add(t0,pluck(c[0]-12,3),.5)
    for q in range(8):tr.add(t0+q*B/8,pluck([c[1],c[2],c[3],c[1]+12,c[3],c[2],c[1]+12,c[3]][q]+(12 if k>=4 else 0),1.6),.24,(-.4,.4)[q%2])
    if 1<=k<6:
        tr.add(t0,dha(62,.6),.42);tr.add(t0+B*.375,dha(88,.3),.2);tr.add(t0+B*.5,tak(300,.15),.13);tr.add(t0+B*.75,dha(75,.35),.24)
for s,m,d in((.15,76,.9),(1.0,74,.4),(1.35,72,.5),(1.8,71,.4),(2.15,69,1.1)):tr.add(s,flute(m,d),.36,.2)
for s,m,d in((4.92,76,.6),(5.12,79,.5),(5.28,81,1.0),(5.58,79,.4),(5.7,76,.9)):tr.add(s*B,flute(m,d),.36,.2)
for q in range(26):tr.add(3.95*B+q*.11,pluck(81+[0,3,7,10,12][q%5]+(q//10)*5-5,1.3),.07,rng.uniform(-.8,.8))
tr.add(3.3*B,whoosh(1.2),.1)
# a small hall for the song's music only
x=tr.a.copy();ir=rng.standard_normal((int(1.8*sr),2))*np.exp(-3.2*tt(1.8))[:,None];N=len(x)+len(ir)
for c in(0,1):w=np.fft.irfft(np.fft.rfft(x[:,c],N)*np.fft.rfft(ir[:,c],N),N)[:len(x)];tr.a[:,c]=x[:,c]+w*.018
finish('jugnu',tr,D,.45,.5)
