src=open('examples/music_example.py').read();head=src[:src.index("b=60/76")]
def start(n):
    g={};exec(head.replace('stand_next_to',n),g);return g
def bed(g,bpm,P,a=0,b=None,dens=1,dr=None):
    tr,key,sub,pad2,tick,shk,boom=[g[k] for k in('tr','key','sub','pad2','tick','shk','boom')];E=g['E'];bt=60/bpm;t=a;i=0;b=b or E-1
    while t<b:
        c=P[(i//4)%4]
        if i%4==0:pad2(t,c,bt*5,.33);tr.add(t,sub(c[0]-12,bt*4.1),.42)
        tr.add(t,key(c[[0,2,3,1][i%4]]+12),.34,(-.25,.25)[i%2]);
        if dens>0:tr.add(t+bt/2,key(c[[3,1,2,3][i%4]]+12,2.4),.17,(.3,-.3)[i%2])
        if dr and dr[0]<t<dr[1]:
            tr.add(t,g['dha'](),.34) if i%2==0 else tr.add(t,g['tak'](),.16);tr.add(t+bt/2,shk(),.07,.3)
        t+=bt;i+=1
# RALLY: ball sounds on the real hits and bounces (same maths as rally.js)
g=start('rally');S=g['S'];E=g['E'];tr=g['tr'];np=g['np']
bed(g,96,[[50,57,62,66],[47,54,59,62],[43,50,59,62],[45,52,61,64]],dr=(S[6]-.1,E-2))
a=[S[2]+.1,S[3]+.25,S[4]+.25];H=list(a)
while H[0]>-1.2:H.insert(0,H[0]-.82)
H.append(a[2]+.72);hm=S[5]+1.05;H+=[hm-.7,hm]
q=S[6]-.05;st=.84;H2=[]
while q<E-.6:H2.append(q);q+=st;st=max(.5,st*.965)
def pock(f,v):
    t=g['tt'](.09);return v*(np.sin(2*np.pi*f*t)*np.exp(-60*t)+.35*g['nz'](.09,1500,6000)*np.exp(-120*t))
for A,last in((H,False),(H2,True)):
    for i,h in enumerate(A):
        if h>0:tr.add(h,pock(1050,1),.55,.0 if i%2 else .0)
        if i+1<len(A):
            x=h+.6*(A[i+1]-h)
            if x>0:tr.add(x,pock(1650,.8),.38)
tr.add(hm-.15,g['whoosh'](.5),.4);tr.add(hm,g['boom'](),.5);tr.add(hm+1.3,g['thud'](),.45)
for k,m in enumerate((62,66,69,74,78)):tr.add(S[9]+1.3+k*.06,g['key'](m,2.6),.24)
g['finish']('rally',tr,g['D'],.6,.5)
# LAST 5000
g=start('last5000');S=g['S'];E=g['E'];tr=g['tr']
bed(g,84,[[45,52,57,60],[41,48,57,60],[48,55,60,64],[43,50,59,62]],dr=(S[4]-.1,S[7]-.3))
t=S[1]
while t<S[4]-.3:tr.add(t,g['tick'](),.25,.2);t+=60/84
tr.add(S[2]-.1,g['boom'](),.7);tr.add(S[3]-.1,g['whoosh'](1.6),.28);v=S[3]+1.75
for k in(0,1):tr.add(v+.25+k*.42,g['whoosh'](.22),.3);tr.add(v+.75+k*.42,g['tak'](900,.08),.4)
for i in range(54):tr.add(S[4]+.5+i*.022,g['pluck'](88+(i*5)%12,.35),.07,-.5+(i%7)/7)
for i in range(7):tr.add(S[5]+.95+i*.17,g['key'](60+[0,2,4,5,7,9,11][i],1.6),.2)
for i in range(12):tr.add(S[6]+.3+i*.065,g['thud'](),.2)
tr.add(S[6]+.95,g['boom'](),.8);tr.add(S[7]+.2,g['boom'](),.5);tr.add(S[8]-.1,g['whoosh'](2.4),.35)
for k,m in enumerate((57,60,64,69,72,76)):tr.add(S[8]+1.6+k*.05,g['key'](m,3),.26)
g['finish']('last5000',tr,g['D'],.58,.5)
# CANDLE
g=start('candle');S=g['S'];E=g['E'];tr=g['tr']
bed(g,66,[[48,55,60,64],[45,52,57,64],[41,48,57,60],[43,50,55,62]],dens=1)
L=[S[2]+1.75,S[4]+.05,S[7]+.05,S[7]+.3,S[8]+.05,S[8]+.3,S[9]+.05,S[9]+.3,S[11]-.1,S[11]+.2]
for i,l in enumerate(L):
    tr.add(l-.04,g['nz'](.35,500,3500)*g['np'].exp(-9*g['tt'](.35)),.16)
    for k,o in enumerate((0,7,12)):tr.add(l+.03+k*.05,g['key']([72,76,79,81,84,86,88,91,93,96][i]-12+o,2.6),.17,-.4+i*.09)
g['pad2'](S[10],[48,55,60,64,72],E-S[10],.3)
for k,m in enumerate((60,64,67,72,76,79,84)):tr.add(S[11]+1.3+k*.07,g['key'](m,3),.2)
g['finish']('candle',tr,g['D'],.58,.45)
