from synth import *
import json
D=json.load(open('es2.json'));q=[s[1] for s in D['sents']];tr=T(D['total'])
tr.add(q[0],whoosh(1.2),.3)
for k in q[1:]:tr.add(k-.15,whoosh(.25),.25)
for i in range(5):tr.add(q[1]+.8+i*.5,pop(),.14)
tr.add(q[3]+1.5,thud(),.5);tr.add(q[4]+2.6,slide(300,900,.4),.3);tr.add(q[5]+2.5,pop(),.4)
finish('es2',tr,D,.35,.4)
