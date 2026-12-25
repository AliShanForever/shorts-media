from synth import *
import json
D=json.load(open('jkb3.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],100,700)*.12)
for k in (.5,1.6,2.7,3.5,4.4,12.2,24):tr.add(k,np.tanh(2*slide(330,330,.3))*.18,1,((k*3)%2)-1)
for k in np.arange(.5,D['total'],3.2):tr.add(k,whoosh(.9),.18,((k*7)%2)-1)
tr.add(q[6]+.55,pop(),.5)
w=lambda d:slide(2900,3300,d)+.6*slide(3000,3200,d)
tr.add(e[6]+.1,w(.5)*.5);tr.add(q[7]-.6,w(.25)*.5);tr.add(q[7]-.3,w(.25)*.5)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
finish('jkb3',tr,D,.35,.4)
