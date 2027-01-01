from synth import *
import json,sys,soundfile as sf
N=sys.argv[1]
J=json.load(open(N+'.hits.json'));H=J['hits'];TT=J['total'];D=json.load(open(N+'.json'))
M=T(TT);S=T(TT)
def R(f):return f+sum(h[2] for h in J['H'] if h[1]<f-1e-6)
def sat_(x,k):return np.tanh(x*k)
def punch(w=1.):   # crack of the contact, then the weight of the body
    d=.5;t=tt(d);k=np.sin(2*np.pi*(48*t+7*(1-np.exp(-30*t))))*np.exp(-8*t);sl=nz(d,500,3800)*np.exp(-42*t);mid=nz(d,120,600)*np.exp(-20*t)
    return sat_(k*1.5+sl*1.1+mid*.9,1.5)*w
def zap(d=.55):
    t=tt(d);x=nz(d,900,9000)*(np.sign(np.sin(2*np.pi*(38+25*np.sin(t*40))*t))*.5+.5);return x*np.exp(-5*t)+.5*slide(1800,120,d)*np.exp(-4*t)
def boom(d=1.3):t=tt(d);return sat_(np.sin(2*np.pi*(34*t+5*(1-np.exp(-14*t))))*np.exp(-3*t)*1.5+nz(d,40,300)*np.exp(-7*t)*.7,1.3)
def wood():
    o=np.zeros(int(1.3*sr))
    for i in range(16):
        x=nz(.16,300+rng.random()*900,2500+rng.random()*2500)*np.exp(-30*tt(.16));j=int((i**1.4)*.016*sr+rng.random()*900);o[j:j+len(x)]+=x*(1-.045*i)
    return o
# ---- music: none while he lands, then dhol and bass; it stops dead before the last punch
def groove(a,b,step,lvl,root=33):
    t=a;i=0
    while t<b:
        r=root+[0,0,3,-2][(i//16)%4];M.add(t,bass(r,.2),.34*lvl)
        if i%8 in(0,3,6):M.add(t,dha(62,.4),.75*lvl)
        if i%8 in(2,5,7):M.add(t,tak(),.42*lvl,.2)
        if i%16==12:M.add(t,dha(90,.3),.5*lvl,-.2)
        M.add(t,shk(),.16*lvl,(-1)**i*.5)
        if i%4==0:M.add(t,pluck(r+36+[0,3,5,7,10,7,5,3][(i//4)%8],.5),.20*lvl,-.3)
        t+=step;i+=1
p0=R(2.6)+.6;M.add(0,pad(33,p0),.9);M.add(0,pad(40,p0),.4);p1=H['block']-R(2.6)+.3;M.add(R(2.6),pad(33,p1),.9);M.add(R(2.6),pad(45,p1),.4)
for i in range(int((H['block']-R(2.6))/.36)):M.add(R(2.6)+i*.36,dha(55,.5),.28+.016*i)
groove(H['block'],H['rick'],.15,1)
p2=H['catch']-H['rick'];M.add(H['rick']+.3,pad(33,p2),.9);M.add(H['rick']+.6,pad(36,p2-.4),.5)
[M.add(H['catch']-2.4+i*.22,dha(55,.4),.25+.06*i) for i in range(10)]
groove(H['catch'],H['crate'],.15,1,35)
M.add(R(18.2),pad(28,R(20.2)-R(18.2)),1.1);[M.add(R(19.7)+i*.09,dha(60+i*3,.25),.3+.04*i) for i in range(14)]
groove(H['clash'],R(23.0),.14,1.1,38)
M.add(R(23.0),pad(38,H['final']-R(23.0)),.7);M.add(R(23.3),slide(200,1600,H['final']-R(23.3)),.12)
for m in(50,57,62,66,69):M.add(R(25.3),pad(m,R(27.2)-R(25.3)+.4),.30)
[M.add(R(25.4)+i*.16,pluck([74,78,81,86][i%4],1.0),.2,(-1)**i*.4) for i in range(20)]
M.add(R(27.1),pad(26,TT-R(27.1)),1.2);M.add(R(27.1),pad(32,TT-R(27.1)),.6)
# ---- hits: on the exact frame of contact
S.add(R(.85),slide(1500,180,.75),.3);S.add(H['land'],boom(),1.3)
for i in range(3):S.add(R(3.0+.3*i),pluck(86+4*i,1.,1.2),.6);S.add(R(3.0+.3*i),zap(.25),.25)
P=dict(block=.8,gut1=.85,gut2=.95,chin=1.25,back=1.15,rick=.9,catch=.9,kick=1.1,face=1.45,jaw=1.1,gut3=1.1,final=1.6,ground=1.2)
for k,g in P.items():
    S.add(H[k],punch(),g,{'rick':-.3}.get(k,0))
    if k not in('rick','ground'):S.add(H[k]-.17,whoosh(.2),.55)
for k in('chin','face','final','ground','crate','clash'):S.add(H[k],boom(),.9)
S.add(H['rick'],nz(.5,1500,5000)*np.exp(-12*tt(.5))*.6+slide(900,700,.5)*.2,.6,-.3)
S.add(H['crate'],wood(),1.4,.2)
S.add(H['clash'],zap(1.4),1.0);[S.add(H['clash']+.2+i*.12,zap(.25),.5,(-1)**i*.4) for i in range(int((R(21.9)-H['clash'])/.12)-1)]
S.add(H['catch']+.1,nz(1.0,60,260)*np.sin(np.pi*np.linspace(0,1,sr)),.5)
S.add(R(18.9),nz(1.0,60,420)*np.sin(np.pi*np.linspace(0,1,sr))+.5*slide(150,90,1.0),.9)
for a,b in((5.2,6.2),(12.6,13.6),(19.7,20.9)):
    t=a
    while t<b:S.add(R(t),thud(),.35);t+=.2
S.add(R(11.6),zap(.6),.5);S.add(H['final'],zap(1.2),1.3);S.add(H['final']+.5,whoosh(.7),.7,.3);S.add(H['ground']+.15,nz(.7,200,1800)*np.exp(-4*tt(.7)),.35,.3)
S.add(R(28.3),boom(),1.5);S.add(R(29.3),boom(),.8)
M.a=M.a/np.abs(M.a).max()*.34;S.a=np.tanh(S.a/np.abs(S.a).max()*1.7)*.62;S.a+=M.a
g=np.ones(len(S.a))
for w,a,b,c in D['sents']:g[int((a-.06)*sr):int((b+.06)*sr)]=.5
k=int(.06*sr);S.a*=np.convolve(g,np.ones(k)/k,'same')[:,None]
finish(N,S,D,.86,.74)
