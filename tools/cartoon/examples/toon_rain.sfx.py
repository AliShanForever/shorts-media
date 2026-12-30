from synth import *
import json
D=json.load(open('toon_rain.json'));q=[s[1] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],900,7500)*.05,1,-.3);tr.add(0,nz(D['total'],150,700)*.05,1,.3)
for k in q[1:]:tr.add(k-.2,whoosh(.3),.3)
for k in(.5,1.0,q[5]+.3):tr.add(k,nz(.3,1200,5000)*np.sin(np.pi*np.linspace(0,1,int(.3*sr))),.25)
tr.add(q[3]+.62,pop(),.7);tr.add(q[3]+.65,thud(),.3);[tr.add(q[3]+.9+i*.17,pop(),.16,(-1)**i*.4) for i in range(7)];[tr.add(q[4]+i*.2,pop(),.2,(-1)**i*.5) for i in range(9)]
finish('toon_rain',tr,D,.35,.42)
