from synth import *
import json
D=json.load(open('toon_tower.json'));q=[s[1] for s in D['sents']];e=[s[2] for s in D['sents']];tr=T(D['total'])
drops=[.05+.35*i+.3 for i in range(6)];land=max(q[3]+1.5,e[3]+.1);wob=land+.2;rel=e[4]+.1   # same rules as NAME.js
tr.add(0,nz(D['total'],150,900),.03);[tr.add(k,slide(2600,3300,.09),.05,p) for k,p in((3.4,.5),(6.1,-.5),(8.8,.6))]
for i,k in enumerate(drops):tr.add(k,thud(),.8);tr.add(k,pluck(48+i*4,.6),.45);tr.add(k-.28,slide(900+120*i,300,.26),.12)
tr.add(land,pop(),.6);[tr.add(wob+i*.4,slide(320+60*(i%2),480-160*(i%2),.35),.14) for i in range(max(1,int((rel-wob)/.4)))]
tr.add(rel,slide(1500,180,1.0),.22);[tr.add(rel+k,thud(),g,p) for k,g,p in((.55,.9,0),(.8,.7,-.5),(1.05,.8,.5),(1.3,.6,-.3),(1.55,.6,.4),(1.95,.4,0),(2.3,.3,-.4))];[tr.add(rel+k,slide(170,420,.2),.16) for k in(.6,1.1,1.6)]
[tr.add(q[5]-.25+i*.12,slide(2600,3900,.08),.12) for i in range(2)];tr.add(e[6]+.2,pluck(67),.4);tr.add(e[6]+.4,pluck(72),.45)
finish('toon_tower',tr,D,.35,.42)
