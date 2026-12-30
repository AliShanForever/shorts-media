from synth import *
D=json.load(open('stand_next_to.json'));E=D['total'];tr=T(E);S=[s[1] for s in D['sents']]
def key(m,d=3.2,v=1):
    f=mf(m);t=tt(d);return v*sum(a*np.sin(2*np.pi*f*k*t*(1+.0002*k*k))*np.exp(-(1.1+.8*k)*t) for k,a in((1,1),(2,.42),(3,.2),(4,.1),(5,.05)))*np.minimum(1,t/.006)*.5
def sub(m,d):t=tt(d);return np.sin(2*np.pi*mf(m)*t)*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.6)*.5
def boom():t=tt(1.8);return np.sin(2*np.pi*(38*t+5*(1-np.exp(-14*t))))*np.exp(-2.6*t)
def tick():return nz(.03,3500,9000)*np.exp(-140*tt(.03))
def pad2(t,c,d,g):
    for m in c:tr.add(t,pad(m,d),g)
b=60/76
P=[[50,57,62,65],[46,53,58,62],[53,57,60,65],[48,55,60,64]]   # Dm Bb F C
t=0;i=0
while t<E-1:
    late=t>=S[12]-.3;c=P[(i//4)%4]
    if i%4==0:pad2(t,c,b*5,.32 if not late else .5);tr.add(t,sub(c[0]-12,b*4.1),.5)
    if t<S[10]-.4 or late:
        tr.add(t,key(c[[0,2,3,1][i%4]]+12),.4,(-.25,.25)[i%2]);tr.add(t+b/2,key(c[[3,1,2,3][i%4]]+12,2.4),.2,(.3,-.3)[i%2])
        if late:tr.add(t+b/4,key(c[(i+1)%4]+24,1.8),.12,.4);tr.add(t+.75*b,key(c[(i+2)%4]+24,1.8),.12,-.4)
    if S[4]-.3<t<S[8]-.4 or S[13]-.2<t<E-2.4:
        tr.add(t,boom()[:int(.5*sr)]*np.linspace(1,0,int(.5*sr)),.4);tr.add(t+b/2,shk(),.07,.3)
    if S[1]<t<S[3]-.2 or S[10]<t<S[12]-.6:tr.add(t,tick(),.3,.2);tr.add(t+b/2,tick(),.17,-.2)
    t+=b;i+=1
tr.add(S[3]-.15,whoosh(1.1),.22);tr.add(S[3]+1.0,key(86,2.5),.16);tr.add(S[3]+1.08,key(93,2.5),.1)
for q in(5,6,7):tr.add(S[q]-.12,boom(),.55);tr.add(S[q]-.12,whoosh(.25),.12)
tr.add(S[9]-.1,whoosh(1.4),.18)
tr.add(S[11]-.4,whoosh(1.7),.25);tr.add(S[11]+.4,boom(),.9)
tr.add(S[12]-.5,whoosh(.9),.14)
for q in range(11):tr.add(S[13]+.1+q*.085,key([62,65,69,72,74,77,81,84,86,89,93][q],1.6),.13,-.5+q*.1)
tr.add(S[13]+1.2,boom(),.6)
for q,m in enumerate((50,57,62,66,69,74)):tr.add(S[14]+1.35+q*.05,key(m,3),.3)
finish('stand_next_to',tr,D,.55,.5)
