from synth import *
import json
D=json.load(open('jkb2.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],200,1200)*.05)
for k in np.arange(.8,D['total'],2.6):tr.add(k,slide(2300,3100,.12)*.04,1,((k*5)%2)-1)
[tr.add(e[0]-1.2+i*.12,thud()*.12,1,0) for i in range(8)]
j=e[5]+.05;[tr.add(j-.5+i*.1,thud()*.2,1,-.2) for i in range(5)];tr.add(j,whoosh(.6),.5);tr.add(j+.9,thud()*.4,1,.3)
tr.add(e[6]+.9,nz(.5,300,5000)*np.exp(-6*np.linspace(0,1,24000))*.8,1);tr.add(e[6]+.9,pop(),.5)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
finish('jkb2',tr,D,.35,.4)
