from synth import *
import json
D=json.load(open('cpp_plant.json'));q=[s[1] for s in D['sents']];tr=T(D['total']);tr.add(0,nz(D['total'],150,600)*.03)
[tr.add(i*.5,tak(900,.05),.16,(-1)**i*.3) for i in range(int((q[2]-.2)*2))]
for k in q[1:]:tr.add(k-.2,whoosh(.3),.3)
[tr.add(q[2]+.2+i*.27,nz(.25,200,900)*np.sin(np.pi*np.linspace(0,1,int(.25*sr))),.22,(-1)**i*.4) for i in range(9)];tr.add(q[3],nz(1.4,1500,7000)*np.sin(np.pi*np.linspace(0,1,int(1.4*sr))),.2)
[tr.add(q[3]+1.6+i*.13,pluck(72+[0,2,4,7,9,12][i]),.35) for i in range(6)];tr.add(q[3]+2.5,pop(),.4)
finish('cpp_plant',tr,D,.35,.42)
