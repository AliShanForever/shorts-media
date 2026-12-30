from synth import *
def sec(D,i):return D['sents'][i][1],D['sents'][i][2]
# jkb1: sunrise yoga. tanpura drone, flute, light tabla; boing on the tangles
D=json.load(open('jkb1.json'));tr=T(D['total']);b=60/84;t=0;i=0
while t<D['total']-1.2:
    for mm in(50,57):tr.add(t,pad(mm,b*2.1),.34)
    tr.add(t,pluck([62,64,66,64][i%4]+12*(i%8>=4),.9),.26,(-.3,.3)[i%2])
    if i%2==0:tr.add(t,dha(78,.4),.45);tr.add(t+b*.5,tak(520,.1),.16)
    else:tr.add(t+b*.25,tak(380,.12),.22);tr.add(t+b*.75,tak(560,.1),.16)
    i+=1;t+=b
for s,m,d in((0.1,74,.5),(.7,76,.4),(1.15,78,.8)):tr.add(s,flute(m,d),.3,.2)
x0=D['sents'][2][1]+.7;tr.add(x0,slide(300,900,.4),.35);tr.add(x0+.45,thud(),.5)
x1=D['sents'][4][1]+.9;tr.add(x1,slide(300,900,.4),.35);tr.add(x1+.45,thud(),.5)
r=D['sents'][5][1]+1.0;tr.add(r,slide(900,250,.5),.3);tr.add(r+.5,whoosh(.4),.25)
for q,mm in enumerate((74,78,81,86)):tr.add(D['total']-1.7+q*.08,pluck(mm,1.4),.3)
finish('jkb1',tr,D,.62,.5)
# jkb2: night museum. tiptoe pizzicato, low pad, creaks
D=json.load(open('jkb2.json'));tr=T(D['total']);b=.46;t=0;i=0;ch=[[45,48,52],[43,47,50],[41,45,48],[43,47,52]]
while t<D['total']-1.2:
    c=ch[(i//8)%4];tr.add(t,pluck(c[i%3]+12,.35,.3),.3,(-.4,.4)[i%2])
    if i%8==0:
        for mm in c:tr.add(t,pad(mm-12,b*8),.5)
    if i%4==0:tr.add(t,bass(c[0]-12),.38)
    if i%2:tr.add(t,shk(),.1)
    i+=1;t+=b
s=D['sents'];tr.add(s[1][1]-.1,pop(),.5);tr.add(s[1][1]+.1,slide(200,800,.5),.3)
tr.add(s[3][2]+.1,whoosh(.5),.3)
for q in range(5):tr.add(s[4][1]-.8+q*.2,pluck(80-q*3,.6),.2)
tr.add(s[5][1]+.2,pluck(84,.8),.3)
for q,mm in enumerate((67,72,76,79)):tr.add(D['total']-1.7+q*.08,pluck(mm,1.5),.3)
finish('jkb2',tr,D,.62,.5)
# jkb3: rainy bus stop. warm plucks, rain shaker, gust
D=json.load(open('jkb3.json'));tr=T(D['total']);b=.55;t=0;i=0;ch=[[57,60,64],[53,57,60],[55,59,62],[52,55,59]]
while t<D['total']-1.0:
    c=ch[(i//4)%4];tr.add(t,pluck(c[i%3]+12,.8,.4),.3,(-.3,.3)[i%2])
    if i%4==0:
        for mm in c:tr.add(t,pad(mm-12,b*4.2),.45)
        tr.add(t,bass(c[0]-24),.4)
    tr.add(t,shk(),.12);tr.add(t+b/2,shk(),.08)
    if i%2==0:tr.add(t,dha(90,.3),.25)
    i+=1;t+=b
g=s=D['sents'][3][1]+.2;tr.add(g,whoosh(1.0),.5);tr.add(g+.9,slide(900,200,.3),.3);tr.add(g+1.2,thud(),.4)
for q,mm in enumerate((72,76,79,84)):tr.add(D['sents'][7][1]-.2+q*.1,pluck(mm,1.3),.3)
finish('jkb3',tr,D,.6,.5)
