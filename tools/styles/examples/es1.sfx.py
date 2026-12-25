from synth import *
import json
D=json.load(open('es1.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
for i in range(4):tr.add(q[0]+1.0+i*.45,nz(.08,2000,6000)*np.exp(-30*np.linspace(0,1,3840))*.8,1,0)
tr.add(q[0]+3.3,nz(.5,150,900)*np.sin(np.pi*np.linspace(0,1,24000))*.6,1)
for i in range(6):tr.add(q[1]+.4+i*.35,pop(),.18,((i*3)%5-2)/3)
tr.add(q[3]+1.8,pop(),.4);tr.add(q[5]+.2,pop(),.5)
finish('es1',tr,D,.35,.4)
