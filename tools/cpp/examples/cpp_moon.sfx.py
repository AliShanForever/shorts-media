from synth import *
import json
D=json.load(open('cpp_moon.json'));q=[s[1] for s in D['sents']];tr=T(D['total']);tr.add(0,nz(D['total'],150,700)*.04)
[tr.add(i*.5,slide(4200,4300,.05),.05,(-1)**i*.6) for i in range(int(D['total']*2))]
[tr.add(i*.46,thud(),.16,(-1)**i*.2) for i in range(int((q[2]-.2)/.46))]
for k in q[1:]:tr.add(k-.2,whoosh(.35),.3)
[tr.add(q[2]+.1+i*.09,slide(900+i*60,950+i*60,.07),.12) for i in range(22)]
finish('cpp_moon',tr,D,.35,.42)
