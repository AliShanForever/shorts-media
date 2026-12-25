from synth import *
import json
D=json.load(open('es3.json'));q=[s[1] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],40,220)*.5,1)
for k in q[1:]:tr.add(k-.2,whoosh(.3),.22)
tr.add(q[1]+1.5,pop(),.3);tr.add(q[3]+1,thud(),.4);tr.add(q[-1],slide(300,900,.4),.3)
finish('es3',tr,D,.35,.4)
