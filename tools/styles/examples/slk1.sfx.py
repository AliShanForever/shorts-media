from synth import *
import json
D=json.load(open('slk1.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],800,6000)*.012)
[tr.add(.35+i*.17,thud()*.1,1,.2) for i in range(6)]
for k in q[1:]:tr.add(k-.1,whoosh(.35),.3)
[tr.add(q[1]+.4+i*.5,tak(900,.05),.1,.3) for i in range(8)]
[tr.add(q[2]+i*.083,pop(),.05,(i%3-1)*.4) for i in range(0,60,3)]
tr.add(q[3]+.5,whoosh(.5),.3);tr.add(q[4]+1.0,whoosh(.4),.3);tr.add(q[5]-.2,thud()*.3);tr.add(q[5]+.3,whoosh(.6),.25)
finish('slk1',tr,D,.35,.4)
