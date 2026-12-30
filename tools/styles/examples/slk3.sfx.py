from synth import *
import json
D=json.load(open('slk3.json'));q=[s[1] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],80,500)*.05);tr.add(0,nz(D['total'],2000,7000)*.01)
for k in np.arange(1.5,D['total'],5.3):tr.add(k,slide(2200,2900,.14)*.03,1,((k*3)%2)-1)
for i in range(18):tr.add(.3+i*.28,tak(700,.04),.05)
tr.add(q[1]+.2,pop(),.5);tr.add(q[2]+.7,whoosh(.5),.3)
for i in range(6):tr.add(q[2]+1.7+i*.12,slide(200,500,.2)*.1)
tr.add(q[3]+.7,pop(),.4);tr.add(q[3]+4.0,pop(),.4);tr.add(q[3]+7.3,pop(),.4)
tr.add(q[4]+1.0,nz(2.4,1500,6000)*np.sin(np.pi*np.linspace(0,1,115200))**2*.2);tr.add(q[4]+3.5,pop(),.5)
tr.add(q[5]+.5,thud()*.3)
for k in q[1:]:tr.add(k-.1,whoosh(.3),.25)
finish('slk3',tr,D,.35,.4)
