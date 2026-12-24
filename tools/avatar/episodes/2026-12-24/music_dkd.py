from synth import *
def hall(tr,g=.018):
    x=tr.a.copy();ir=rng.standard_normal((int(1.8*sr),2))*np.exp(-3.2*tt(1.8))[:,None];N=len(x)+len(ir)
    for c in(0,1):w=np.fft.irfft(np.fft.rfft(x[:,c],N)*np.fft.rfft(ir[:,c],N),N)[:len(x)];tr.a[:,c]=x[:,c]+w*g
# dkd1: B-flat lori, glockenspiel-like plucks, flute, soft pad
D=json.load(open('dkd1.json'));B=D['bar'];tr=T(D['total']);ch=[[46,58,62,65],[51,58,63,67],[53,60,65,69],[43,55,58,62],[46,58,62,65],[51,58,63,67],[46,58,62,65]]
for k,c in enumerate(ch):
    t0=k*B
    for mm in c:tr.add(t0,pad(mm,B*1.25),.6)
    tr.add(t0,pluck(c[0]-12,3),.45)
    for q in range(6):tr.add(t0+q*B/6,pluck([c[1],c[2],c[3],c[2]+12,c[3],c[2]][q]+12,1.6),.2,(-.4,.4)[q%2])
for s_,m,d in((.2,82,.9),(1.1,79,.5),(1.7,77,.9),(2.3,74,1.2)):tr.add(s_,flute(m,d),.3,.2)
for s_,m,d in((5.1,82,.8),(5.4,86,.7),(5.8,89,1.4)):tr.add(s_*B,flute(m,d),.3,.2)
for q in range(20):tr.add(5.0*B+q*.12,pluck(94+[0,2,5,7,9][q%5]-12*(q//10),1.0),.06,rng.uniform(-.8,.8))
hall(tr);finish('dkd1',tr,D,.45,.5)
# dkd2: E minor, guitar-like plucks, cello pad, sarangi-ish flute
D=json.load(open('dkd2.json'));B=D['bar'];tr=T(D['total']);ch=[[40,52,55,59],[36,48,52,55],[38,50,54,57],[40,52,55,59],[36,48,52,55],[38,50,54,57],[40,52,55,59]]
for k,c in enumerate(ch):
    t0=k*B
    for mm in c:tr.add(t0,pad(mm,B*1.3),.62)
    tr.add(t0,pluck(c[0]-12,3),.5)
    for q in range(8):tr.add(t0+q*B/8,pluck([c[1],c[2],c[3],c[2],c[1]+12,c[3],c[2],c[3]][q]+(12 if k>=4 else 0),1.4),.22,(-.4,.4)[q%2])
    if 3<=k<6:tr.add(t0,dha(60,.6),.3);tr.add(t0+B*.5,tak(300,.15),.12)
for s_,m,d in((.3,71,1.2),(1.9,67,.6),(2.6,64,1.4)):tr.add(s_,flute(m,d),.32,.2)
for s_,m,d in((3.0,71,.7),(3.4,74,.6),(3.8,76,1.5)):tr.add(s_*B,flute(m,d),.32,.2)
tr.add(4.0*B,whoosh(1.2),.1);hall(tr);finish('dkd2',tr,D,.45,.5)
# dkd3: C major, happy dholak, shaker, bright plucks and flute
D=json.load(open('dkd3.json'));B=D['bar'];tr=T(D['total']);ch=[[48,60,64,67],[53,60,65,69],[55,62,67,71],[45,57,60,64],[48,60,64,67],[53,60,65,69],[48,60,64,67]]
for k,c in enumerate(ch):
    t0=k*B
    for mm in c:tr.add(t0,pad(mm,B*1.1),.45)
    tr.add(t0,bass(c[0]-12),.4)
    for q in range(8):tr.add(t0+q*B/8,pluck([c[1],c[2],c[3],c[2]+12,c[3],c[2],c[1]+12,c[3]][q]+12,.8),.22,(-.4,.4)[q%2])
    if 1<=k<6:
        for q in range(4):tr.add(t0+q*B/4,dha(78 if q%2==0 else 95,.3),.38);tr.add(t0+q*B/4+B/8,tak(480,.1),.2)
        for q in range(8):tr.add(t0+q*B/8,shk(),.1)
for s_,m,d in((.2,79,.5),(.8,81,.4),(1.2,84,.9),(2.3,83,.4),(2.7,81,.6)):tr.add(s_,flute(m,d),.3,.2)
tr.add(2.8*B,whoosh(1.0),.15)
for q in range(14):tr.add(2.9*B+q*.1,pluck(88+[0,2,4,7,9][q%5],1.0),.08,rng.uniform(-.8,.8))
hall(tr,.015);finish('dkd3',tr,D,.45,.5)
