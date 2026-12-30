from synth import *
import json
D=json.load(open('ej2.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],150,900)*.04)
for k in np.arange(.6,D['total'],2.2):tr.add(k,slide(700,500,.3)*.035,1,0)
[tr.add(q[0]+.2+i*.3,thud()*.08,1,0) for i in range(10)]
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
tr.add(q[3]+.7,pop(),.4);tr.add(q[5]-.4,whoosh(.5),.5)
for i in range(10):tr.add(q[5]+.15+i*.05,pop(),.35,((i*7)%5-2)/3)
finish('ej2',tr,D,.35,.4)
