from synth import *
import json
D=json.load(open('jkb1.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],200,1400)*.05)
for k in np.arange(.6,D['total'],2.3):tr.add(k,slide(2400,3300,.12)*.04,1,((k*7)%2)-1)
def honk(a,f=420):
    for i,k in enumerate((0,.22,.44)):tr.add(a+k,np.tanh(2.5*slide(f*.7,f*1.5,.2))*.35,1,(i-1)*.4)
honk(e[0]-1.1);honk(e[4]+.15,380);honk(e[4]+.55,460)
[tr.add(q[3]+.1+i*.35,thud()*.25,1,-.3) for i in range(4)]
for i,k in enumerate((e[5]+.3,e[5]+.5,e[5]+.7,e[5]+.9)):tr.add(k,slide(2600+i*150,3500,.1)*.3)
[tr.add(q[1]+.1,np.tanh(2*slide(300,500,.25))*.0)]
for k in q[1:]:tr.add(k-.15,whoosh(.25),.25)
finish('jkb1',tr,D,.35,.4)
