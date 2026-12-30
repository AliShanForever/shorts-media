from synth import *
D=json.load(open('flex1.json'));tr=T(D['total']);b=60/92;t=0;i=0;s=D['sents']
while t<D['total']-1.2:
    tr.add(t,dha(62,.5),.95);tr.add(t+b*.5,tak(),.28,.2);tr.add(t+b*.75,dha(95,.25),.35)
    if i%2:tr.add(t,tak(520,.1),.4,-.2)
    r=[38,38,41,36][(i//2)%4];tr.add(t,bass(r),.45);tr.add(t+b*.5,bass(r+12,.2),.24)
    for q,mm in enumerate([[62,65],[69,68],[65,62],[60,57]][i%4]):tr.add(t+q*b*.5,pluck(mm,.5),.28,.3-.6*q)
    i+=1;t+=b
tr.add(s[1][1]-.1,whoosh(.5),.4);tr.add(s[1][1]+.15,thud(),.7);tr.add(s[2][1]-.05,pop(),.4)
tr.add(s[3][1],slide(300,900,.3),.2)
for q in range(20):tr.add(s[4][1]-.2+q*.09,pluck(86+[0,4,7,12][q%4],1.2),.14,rng.uniform(-.8,.8))
for mm in(50,62,66,69,74):tr.add(s[4][1]-.2,pad(mm,2.0),.5)
tr.add(s[4][2]-.1,dha(60,.6),1)
finish('flex1',tr,D,.62,.5)
