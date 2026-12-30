from synth import *
import json
D=json.load(open('toon_isle.json'));q=[s[1] for s in D['sents']];d=D['total'];tr=T(d);t=tt(d)
for p,ph in((-.5,0),(.5,2)):tr.add(0,nz(d,180,1500)[:len(t)]*(.55+.45*np.sin(2*np.pi*t/3.9+ph)),.09,p)
for k in(.8,2.1):[tr.add(k+i*.3,slide(1500,1050,.22),.06,.5) for i in range(2)]
on=q[2]+1.35;tr.add(on,tak(200,.2),.7);tr.add(on,thud(),.5);tr.add(on+.1,whoosh(1.2),.3)
for i in range(3):tr.add(q[4]+.5+i*.45,pluck([72,76,79][i]),.3,.3)
[tr.add(q[3]+i*1.1,slide(320,260,.25),.05,.4) for i in range(5)];[tr.add(q[5]+.3+i*.28,pluck([72,76,79,84][i],1.6),.28) for i in range(4)]
for k in q[1:]:tr.add(k-.2,whoosh(.3),.22)
finish('toon_isle',tr,D,.35,.42)
