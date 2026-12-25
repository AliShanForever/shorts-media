from synth import *
import json
D=json.load(open('el2.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],200,1400)*.025)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
tr.add(q[1]+1.0,thud()*.4,1,0);tr.add(q[1]+1.0,nz(.4,300,4000)*np.exp(-6*np.linspace(0,1,19200))*.5,1)
for i in range(6):tr.add(q[2]+.5+i*.2,pop(),.25,((i*3)%5-2)/3)
tr.add(q[3]+1.3,pop(),.5)
for i in range(4):tr.add(q[5]+.2+i*.5,slide(2400,3000,.08)*.08,1,0)
tr.add(q[5]+1.5,pop(),.5)
finish('el2',tr,D,.35,.4)
