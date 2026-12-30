from synth import *
import json
D=json.load(open('lan3.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],200,3000)*.06)
FL=[q[1]-.2,q[3]+.1]
n=int(2.8*48000);tt=np.linspace(0,1,n)
for i,f in enumerate(FL):
    tr.add(f,nz(.25,2000,12000)*np.exp(-12*np.linspace(0,1,12000))*.6)
    tr.add(f+4.8,(nz(2.8,30,260)*np.exp(-2.2*tt)+nz(2.8,300,1500)*np.exp(-6*tt)*.4)*1.4+thud()[:n].mean()*0 if False else (nz(2.8,30,260)*np.exp(-2.2*tt)+nz(2.8,300,1500)*np.exp(-6*tt)*.4)*1.4,.9)
    tr.add(f+.1,slide(900,200,2.0)*.05*(1 if i==0 else 0))
for k in range(5):tr.add(FL[1]+k+1,pop(),.2)
[tr.add(q[5]+.4+i*.35,thud()*.12,1,.3) for i in range(6)]
tr.add(q[5]+2.6,thud()*.3,1,.5)
for k in q[1:]:tr.add(k-.2,whoosh(.25),.25)
finish('lan3',tr,D,.35,.4)
