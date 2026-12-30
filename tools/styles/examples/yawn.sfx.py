from synth import *
import json
D=json.load(open('yawn.json'));q=[s[1] for s in D['sents']];tr=T(D['total'])
tr.add(0,nz(D['total'],150,900)*.05);[tr.add(k,slide(2600,3300,.09),.05,p) for k,p in((.9,.5),(3.1,-.5),(6.2,.6),(9.4,-.4))]
def yaw(f):x=slide(f,f*.6,1.2);return x*.5+nz(1.2,300,1800)*np.sin(np.pi*np.linspace(0,1,len(x)))*.25
tr.add(.2,yaw(230),.5);tr.add(q[1]+.6,yaw(330),.4,.4);[tr.add(q[2]+.3+i*.32,yaw(200+i*45),.22,-.6+i*.3) for i in range(5)];tr.add(q[3]+.4,yaw(170),.35,-.4);tr.add(q[3]+1.05,yaw(520),.3,.4);tr.add(q[4]+1.3,yaw(230),.5)
for k in q[1:]:tr.add(k-.2,whoosh(.3),.35)
finish('yawn',tr,D,.35,.42)
