from synth import *
import json
D=json.load(open('ej1.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],300,2600)*.05)
for k in np.arange(.5,D['total'],1.7):tr.add(k,nz(.12,2500,6000)*.05,1,((k*5)%2)-1)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
[tr.add(q[0]+.3+i*.34,thud()*.1,1,0) for i in range(8)]
tr.add(q[5]+.55,nz(.7,200,5000)*np.exp(-5*np.linspace(0,1,33600))*.9,1);tr.add(q[5]+.55,pop(),.6);tr.add(q[5]+.5,whoosh(.5),.5)
tr.add(e[6]+.4,pop(),.4)
finish('ej1',tr,D,.35,.4)
