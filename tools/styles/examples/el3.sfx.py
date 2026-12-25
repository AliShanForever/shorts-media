from synth import *
import json
D=json.load(open('el3.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],200,3000)*.03)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
for i in range(8):tr.add(q[0]+.2+i*.3,pop(),.1,((i*3)%5-2)/3)
for k in (q[2]+1.0,q[2]+2.0,q[2]+3.0):tr.add(k,pop(),.4)
tr.add(q[3]+.8,slide(500,2400,.8)*.12,1,0);tr.add(q[5]+1.5,pop(),.5)
finish('el3',tr,D,.35,.4)
