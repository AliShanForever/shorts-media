from synth import *
import json
D=json.load(open('ej3.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],200,1800)*.03)
for k in np.arange(.4,D['total'],1.6):tr.add(k,slide(2800,3600,.1)*.03,1,((k*5)%2)-1)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
for i in range(8):tr.add(q[2]+.2+i*.5,thud()*.1,1,0)
for i in range(9):tr.add(q[3]+i*.25,thud()*.07,1,0)
tr.add(q[5]-.15,pop(),.6);tr.add(q[6]+.4,pop(),.4)
finish('ej3',tr,D,.35,.4)
