from synth import *
import json
D=json.load(open('lan2.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],100,600)*.07);tr.add(0,nz(D['total'],1500,5000)*.012)
[tr.add(.4+i*.3,thud()*.1,1,0) for i in range(7)]
tr.add(q[1]+.3,slide(500,900,.4)*.12);tr.add(q[2]+.6,whoosh(.8),.3);tr.add(q[3]+.1,pop(),.4);tr.add(q[3]+1.2,thud()*.3)
tr.add(q[4]+.3,pop(),.3);tr.add(q[5]+1.4,pop(),.3)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
finish('lan2',tr,D,.35,.4)
