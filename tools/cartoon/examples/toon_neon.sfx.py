from synth import *
import json
D=json.load(open('toon_neon.json'));q=[s[1] for s in D['sents']];tr=T(D['total']);d=D['total'];t=tt(d)
tr.add(0,np.sign(np.sin(2*np.pi*100*t))*nz(d,150,900),.05)
def zap():return nz(.13,700,7500)*np.sign(np.sin(2*np.pi*120*tt(.13)))*np.exp(-22*tt(.13))
for k in(.12,.28,.44,.6,.9,q[2]+.1,q[2]+.25,q[3],q[3]+.12,q[4]+.35,q[4]+.65,q[4]+.95,q[4]+1.25,q[5]+.1,q[5]+1.4):tr.add(k,zap(),.5)
[tr.add(q[2]+.5+i*.09,pop(),.1,(-1)**i*.5) for i in range(18)]
for k in q[1:]:tr.add(k-.2,whoosh(.3),.3)
[tr.add(q[4]+1.72+i*.39,whoosh(.2),.22,(-1)**i*.3) for i in range(6)]
finish('toon_neon',tr,D,.35,.42)
