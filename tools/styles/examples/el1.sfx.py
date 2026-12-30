from synth import *
import json
D=json.load(open('el1.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
tr.add(q[0]+1.2,pop(),.6);tr.add(q[1]+1.0,thud()*.4,1,0);tr.add(q[2]+1.3,pop(),.5);tr.add(q[3]+.2,pop()*1.0,.7);tr.add(q[6]+1.1,pop(),.5)
for k in (q[5]+.5,q[5]+1.2):tr.add(k,slide(900,1500,.12)*.05,1,0)
finish('el1',tr,D,.35,.4)
