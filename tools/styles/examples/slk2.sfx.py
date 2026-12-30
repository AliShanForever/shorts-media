from synth import *
import json
D=json.load(open('slk2.json'));q=[s[1] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],200,1800)*.035)
for k in np.arange(.5,D['total'],2.7):tr.add(k,slide(2300,3000,.12)*.035,1,((k*5)%2)-1)
[tr.add(q[0]+.4+i*.12,tak(500+i*30,.06),.12,(i%3-1)*.4) for i in range(26)]
tr.add(q[0]+3.7,pop(),.5);tr.add(q[1]+.6,pop(),.4)
[tr.add(q[2]+1+i*.5,slide(200,300,.4)*.06) for i in range(8)]
[tr.add(q[3]+.5+i*.2,pop(),.08) for i in range(25)];tr.add(q[3]+5.5,whoosh(.5),.4);tr.add(q[3]+6.2,pop(),.5)
[tr.add(q[4]+i*.2,tak(700,.05),.1,(i%3-1)*.4) for i in range(20)]
tr.add(q[5]+.2,nz(2.0,800,5000)*np.sin(np.pi*np.linspace(0,1,96000))*.12)
for k in q[1:]:tr.add(k-.1,whoosh(.3),.25)
finish('slk2',tr,D,.35,.4)
