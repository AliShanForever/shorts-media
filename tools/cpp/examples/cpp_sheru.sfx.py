from synth import *
import json
D=json.load(open('cpp_sheru.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total']);tr.add(0,nz(D['total'],200,1200)*.03)
[tr.add(.6+i*2.3,slide(2400,3100,.1),.06,(-1)**i*.5) for i in range(int(D['total']/2.3))]
for k in q[1:]:tr.add(k-.2,whoosh(.28),.3)
tr.add(e[2]+.02,slide(260,900,.6),.45);tr.add(e[2]+.75,thud(),1.2);tr.add(e[2]+.8,nz(.5,300,3000)*np.exp(-6*tt(.5)),.4);tr.add(q[3]-.1,slide(700,420,.35),.3);tr.add(e[4],pop(),.5)
finish('cpp_sheru',tr,D,.35,.42)
