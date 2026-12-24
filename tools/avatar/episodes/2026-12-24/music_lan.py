from synth import *
# lan1: playful pizzicato, speeds up on the spin; cue on stop
D=json.load(open('lan1.json'));tr=T(D['total']);b=.34;t=0;i=0;A=[[60,64,67,64],[57,60,64,60],[53,57,60,57],[55,59,62,59]];s=D['sents']
while t<D['total']-1.0:
    c=A[(i//8)%4];fast=s[2][1]+.3<t<s[3][1]+.3
    tr.add(t,pluck(c[i%4]+(12 if fast else 0),.4,.3),.3,(-.3,.3)[i%2])
    if i%4==0:tr.add(t,pluck(c[0]-24,.7),.45)
    if i%2:tr.add(t,shk(),.14)
    if fast:tr.add(t,dha(80,.2),.35);tr.add(t+b/2,pluck(c[(i+2)%4]+24,.3),.16)
    i+=1;t+=b
st=s[2][1]+.3;tr.add(st,whoosh(.6),.35);en=s[3][1]+.25;tr.add(en,slide(1200,200,.5),.35);tr.add(en+.5,thud(),.5)
for q in range(7):tr.add(en+.6+q*.25,pop(),.14,(-.5,.5)[q%2])
tr.add(s[4][1]+1.6,slide(300,900,.5),.2)
for mm in(60,64,67,72):tr.add(D['total']-1.7,pluck(mm,1.2),.35)
finish('lan1',tr,D,.6,.42)
# lan2: warm marimba-like plucks, two layered sound paths
D=json.load(open('lan2.json'));tr=T(D['total']);b=.4;t=0;i=0;A=[[62,65,69,65],[58,62,65,62],[55,58,62,58],[57,60,64,60]];s=D['sents']
while t<D['total']-1.0:
    c=A[(i//8)%4];tr.add(t,pluck(c[i%4],.5,.35),.3,(-.3,.3)[i%2])
    if i%4==0:tr.add(t,pluck(c[0]-24,.8),.45);tr.add(t,pad(c[1]-12,b*4),.35)
    if i%2==0:tr.add(t,tak(520,.1),.18)
    i+=1;t+=b
for k in range(5):tr.add(s[2][1]+.2+k*.28,pop(),.14,.4)
for k in range(5):tr.add(s[2][1]+2.0+k*.25,thud(),.2)
tr.add(s[4][1]+.2,slide(700,200,.6),.25)
for mm in(62,65,69,74):tr.add(D['total']-1.7,pluck(mm,1.2),.35)
finish('lan2',tr,D,.6,.42)
# lan3: bouncy garden pizzicato; water drip cues
D=json.load(open('lan3.json'));tr=T(D['total']);b=.36;t=0;i=0;A=[[65,69,72,69],[62,65,69,65],[58,62,65,62],[60,64,67,64]];s=D['sents']
while t<D['total']-1.0:
    c=A[(i//8)%4];tr.add(t,pluck(c[i%4],.4,.3),.3,(-.3,.3)[i%2])
    if i%4==0:tr.add(t,pluck(c[0]-24,.7),.45)
    if i%2:tr.add(t,shk(),.12)
    if s[4][1]+.8<t<s[4][2]+.5:tr.add(t,dha(85,.2),.35);tr.add(t,pluck(c[(i+2)%4]+24,.3),.18)
    i+=1;t+=b
for q in range(6):tr.add(s[2][1]+.3+q*.3,pop(),.13,(-.4,.4)[q%2])
tr.add(s[3][1]+.1,thud(),.5);tr.add(s[3][1]+.15,slide(900,150,.5),.25)
tr.add(s[4][1]+.7,whoosh(.5),.4)
for mm in(65,69,72,77):tr.add(D['total']-1.7,pluck(mm,1.2),.35)
finish('lan3',tr,D,.6,.42)
