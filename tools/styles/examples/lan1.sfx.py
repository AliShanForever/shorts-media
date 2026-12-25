from synth import *
import json
D=json.load(open('lan1.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],300,2500)*.04)
tr.add(q[1]-.1,nz(e[1]-q[1]+.5,2500,9000)*.12)
tr.add(q[2],nz(e[2]-q[2],400,2000)*.07)
for i in range(6):tr.add(q[3]+i*.25,slide(500+i*90,900+i*90,.5)*.05,1,.3)
for i in range(10):tr.add(q[4]+.3+i*.12,pop(),.15,(i%3-1)*.4)
tr.add(q[5]+1.8,pop(),.3)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
finish('lan1',tr,D,.35,.4)
